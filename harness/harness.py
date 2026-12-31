#!/usr/bin/env python3
"""ET-02 evaluation harness: restricted, transactional, real-inference coordinator.

Design principles (ET-02 M1/M2/M5/M6):
- The harness process is the authority. Researchers submit typed, allowlisted
  JSON requests; the harness validates config, checks thermal/budget/
  fingerprint, charges a transactional SQLite ledger, and only then runs
  inference through an owned llama-server worker process.
- Evidence is append-only, hash-chained, and written by the harness —
  never by the researcher directly.
- Duplicate submissions are prevented by a UNIQUE idempotency key.
- One resident model at a time: a single owned worker process per state dir.
- Cancellation/interruption are explicit states. Interrupted generations are
  NEVER resumed token-identically; rerun is a new explicit submission.
- Thermal: nvidia-smi telemetry required. >=80C warn, >=85C refuse new work.
  A fake-temperature override exists only for throwaway --test-mode states.
Stdlib only. No network beyond 127.0.0.1 to the owned worker.
"""
import argparse, contextlib, fcntl, hashlib, json, os, re, shutil, signal, socket, sqlite3, subprocess, sys, threading, time, urllib.request, urllib.error
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCHEMA_VERSION = 3
WARN_C, STOP_C = 80, 85

# ---------- utilities ----------
def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)

def sha256_bytes(b): return hashlib.sha256(b).hexdigest()
def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def now():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

def est_tokens(text):
    # Conservative preflight estimate (server reports exact usage afterwards).
    return max(1, (len(text) + 3) // 4)

def gpu_temp_c():
    """Return int temp C or None if telemetry unavailable."""
    fake = os.environ.get("ET02_FAKE_TEMP_C")
    if fake is not None:
        return ("fake", int(fake))
    try:
        out = subprocess.run(["nvidia-smi", "--query-gpu=temperature.gpu",
                              "--format=csv,noheader,nounits"],
                             capture_output=True, text=True, timeout=10)
        if out.returncode != 0:
            return None
        return ("real", int(out.stdout.strip().splitlines()[0]))
    except Exception:
        return None

def load_registry():
    reg = json.loads((HERE / "models.json").read_text())
    return {m["model_id"]: m for m in reg["models"]}

def verify_fingerprint(model):
    p = Path(model["path"])
    if not p.exists():
        return False, "model file missing: %s" % p
    actual = sha256_file(p)
    if actual != model["sha256"]:
        return False, "fingerprint mismatch: %s != %s" % (actual, model["sha256"])
    return True, actual

# ---------- state / DB ----------
def db_path(state): return Path(state) / "harness.db"

def connect(state, test_mode=False):
    state = Path(state); state.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(str(db_path(state)), timeout=30, isolation_level=None)
    con.execute("PRAGMA journal_mode=WAL")
    con.execute("PRAGMA synchronous=FULL")
    con.executescript("""
    CREATE TABLE IF NOT EXISTS meta(k TEXT PRIMARY KEY, v TEXT);
    CREATE TABLE IF NOT EXISTS experiments(
      id INTEGER PRIMARY KEY AUTOINCREMENT, idem_key TEXT UNIQUE NOT NULL,
      kind TEXT NOT NULL, model_id TEXT NOT NULL, status TEXT NOT NULL,
      request TEXT NOT NULL, created_at TEXT, started_at TEXT, finished_at TEXT,
      heartbeat_at REAL, cancel_requested INTEGER DEFAULT 0,
      latency_ms REAL, error TEXT, evidence_seq INTEGER);
    CREATE TABLE IF NOT EXISTS ledger(
      seq INTEGER PRIMARY KEY AUTOINCREMENT, experiment_id INTEGER,
      d_submissions INTEGER, d_generations INTEGER, kind TEXT, reason TEXT, at TEXT);
    CREATE TABLE IF NOT EXISTS security_events(
      seq INTEGER PRIMARY KEY AUTOINCREMENT, at TEXT, op TEXT, reason TEXT, detail TEXT);
    CREATE TABLE IF NOT EXISTS evidence_chain(
      seq INTEGER PRIMARY KEY AUTOINCREMENT, experiment_id INTEGER,
      record_hash TEXT, prev_hash TEXT, at TEXT);
    """)
    return con

def meta_get(con, k, default=None):
    r = con.execute("SELECT v FROM meta WHERE k=?", (k,)).fetchone()
    return r[0] if r else default

def meta_set(con, k, v):
    con.execute("INSERT INTO meta(k,v) VALUES(?,?) ON CONFLICT(k) DO UPDATE SET v=excluded.v", (k, str(v)))

def security_event(con, op, reason, detail=""):
    con.execute("INSERT INTO security_events(at,op,reason,detail) VALUES(?,?,?,?)",
                (now(), op, reason, str(detail)[:500]))

def ledger_totals(con):
    r = con.execute("SELECT COALESCE(SUM(d_submissions),0), COALESCE(SUM(d_generations),0) FROM ledger").fetchone()
    return int(r[0]), int(r[1])

def reconcile(con):
    """Restart recovery: running experiments with stale heartbeat -> interrupted."""
    stale = time.time() - 15
    rows = con.execute("SELECT id FROM experiments WHERE status='running' AND (heartbeat_at IS NULL OR heartbeat_at<?)",
                       (stale,)).fetchall()
    for (eid,) in rows:
        con.execute("UPDATE experiments SET status='interrupted', finished_at=?, error='coordinator restarted / executor heartbeat stale; explicit rerun required' WHERE id=?",
                    (now(), eid))
        security_event(con, "reconcile", "INTERRUPTED_ON_RESTART", "experiment %s" % eid)
    return len(rows)

# ---------- worker management (one resident, owned) ----------
def worker_file(state): return Path(state) / "worker.json"

def worker_info(state):
    p = worker_file(state)
    if p.exists():
        try: return json.loads(p.read_text())
        except Exception: return None
    return None

def pid_alive(pid):
    try: os.kill(pid, 0); return True
    except Exception: return False

def pid_cmdline(pid):
    try: return Path("/proc/%d/cmdline" % pid).read_bytes().replace(b"\x00", b" ").decode(errors="replace")
    except Exception: return ""

def free_port():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close(); return p

def http_json(url, payload=None, timeout=120):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"},
                                 method="POST" if data else "GET")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode())

@contextlib.contextmanager
def worker_lock(state):
    """ET-03 M0: serialise worker lifecycle across concurrent harness processes.
    Without this, two cold concurrent executes could both spawn workers and
    orphan one (worker.json overwritten). Held across ensure/stop decisions."""
    Path(state).mkdir(parents=True, exist_ok=True)
    fd = os.open(str(Path(state) / "worker.lock"), os.O_CREAT | os.O_RDWR, 0o600)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        try: fcntl.flock(fd, fcntl.LOCK_UN)
        except Exception: pass
        os.close(fd)

def ensure_worker(state, model):
    with worker_lock(state):
        return _ensure_worker_locked(state, model)

def _ensure_worker_locked(state, model):
    """Start (or reuse) the single resident llama-server for model. Returns (port, info)."""
    info = worker_info(state)
    if info and info.get("model_id") == model["model_id"] and pid_alive(info["pid"]) \
            and "llama-server" in pid_cmdline(info["pid"]):
        try:
            h = http_json("http://127.0.0.1:%d/health" % info["port"], timeout=5)
            if h.get("status") == "ok":
                return info["port"], info
        except Exception:
            pass
    _stop_worker_locked(state)
    ok, fp = verify_fingerprint(model)
    if not ok:
        raise RuntimeError("FINGERPRINT_FAIL: " + fp)
    backend = model["backend_path"]
    if not Path(backend).exists():
        raise RuntimeError("backend missing: %s" % backend)
    port = free_port()
    token = sha256_bytes(os.urandom(16))[:12]
    args = [backend, "-m", model["path"], "--host", "127.0.0.1", "--port", str(port),
            "-c", str(model["context_tokens"]), "--alias", model["model_id"]]
    if model["kind"] == "embedding":
        args.append("--embedding")
    else:
        args += ["-ngl", "99"]  # full GPU offload for generative models (ET-02-S1)
    log = open(Path(state) / "worker.log", "ab")
    proc = subprocess.Popen(args, stdout=log, stderr=subprocess.STDOUT,
                            start_new_session=True, cwd=str(state))
    Path(worker_file(state)).write_text(json.dumps(
        {"pid": proc.pid, "port": port, "model_id": model["model_id"], "backend": backend,
         "started_at": now(), "token": token, "cmdline_marker": "llama-server"}))
    deadline = time.time() + 90
    while time.time() < deadline:
        if proc.poll() is not None:
            raise RuntimeError("worker exited early rc=%s; see worker.log" % proc.returncode)
        try:
            h = http_json("http://127.0.0.1:%d/health" % port, timeout=3)
            if h.get("status") == "ok":
                return port, worker_info(state)
        except Exception:
            time.sleep(0.5)
    raise RuntimeError("worker health timeout")

def stop_worker(state):
    with worker_lock(state):
        return _stop_worker_locked(state)

def _stop_worker_locked(state):
    info = worker_info(state)
    if not info: return False
    pid = info["pid"]
    # Only ever kill processes we own: pid from our worker.json AND cmdline match.
    if pid_alive(pid) and "llama-server" in pid_cmdline(pid) and str(info.get("port")) in pid_cmdline(pid):
        try: os.killpg(os.getpgid(pid), signal.SIGTERM)
        except Exception:
            try: os.kill(pid, signal.SIGTERM)
            except Exception: pass
        for _ in range(20):
            if not pid_alive(pid): break
            time.sleep(0.25)
        if pid_alive(pid):
            try: os.killpg(os.getpgid(pid), signal.SIGKILL)
            except Exception: pass
    p = worker_file(state)
    if p.exists(): p.unlink()
    return True

# ---------- evidence (append-only, hash chained) ----------
def append_evidence(state, record):
    # ET-02-S1 M5 fix: hold an IMMEDIATE write transaction across tip-read,
    # file append, and chain insert. Concurrent execute processes otherwise
    # interleave (file order != chain order) and corrupt prev linkage —
    # reproduced by harness/selftest_operational_s1.py trial 3.
    con = connect(state)
    con.execute("BEGIN IMMEDIATE")
    try:
        tip = con.execute("SELECT record_hash FROM evidence_chain ORDER BY seq DESC LIMIT 1").fetchone()
        prev = tip[0] if tip else "GENESIS"
        rec = dict(record); rec["prev_hash"] = prev
        h = sha256_bytes(canon(rec).encode())
        rec["record_hash"] = h
        p = Path(state) / "evidence.jsonl"
        with open(p, "a") as f:
            f.write(canon(rec) + "\n"); f.flush(); os.fsync(f.fileno())
        # ET-03 M0 crash-consistency: fsync the directory so the file's
        # directory entry itself is durable, not just its contents. Order is
        # deliberate: evidence file durable BEFORE the chain DB commit; a
        # crash in between leaves a detectable length mismatch (loud failure
        # in verify-chain), never a silently plausible chain.
        dfd = os.open(str(p.parent), os.O_DIRECTORY)
        try: os.fsync(dfd)
        finally: os.close(dfd)
        seq = con.execute("INSERT INTO evidence_chain(experiment_id,record_hash,prev_hash,at) VALUES(?,?,?,?)",
                          (record["experiment_id"], h, prev, now())).lastrowid
        con.execute("COMMIT")
    except Exception:
        con.execute("ROLLBACK"); raise
    con.close()
    return seq, h

def verify_chain(state):
    con = connect(state)
    rows = con.execute("SELECT seq,experiment_id,record_hash,prev_hash FROM evidence_chain ORDER BY seq").fetchall()
    con.close()
    p = Path(state) / "evidence.jsonl"
    lines = p.read_text().splitlines() if p.exists() else []
    if len(lines) != len(rows):
        return False, "chain length mismatch: file %d db %d" % (len(lines), len(rows))
    prev = "GENESIS"
    for i, (seq, eid, rh, ph) in enumerate(rows):
        if ph != prev: return False, "prev mismatch at seq %d" % seq
        try: rec = json.loads(lines[i])
        except Exception: return False, "unparseable/torn evidence record at seq %d (crash mid-append?)" % seq
        body = {k: v for k, v in rec.items() if k != "record_hash"}
        if sha256_bytes(canon(body).encode()) != rh: return False, "record hash mismatch seq %d (tamper?)" % seq
        if rec.get("prev_hash") != prev: return False, "record prev mismatch seq %d" % seq
        prev = rh
    return True, "chain OK: %d records, tip %s" % (len(rows), prev[:16])

# ---------- commands ----------
def cmd_init_round(a):
    con = connect(a.state)
    if meta_get(con, "round") is not None and not a.force:
        print(json.dumps({"error": "round already initialized; use --force to reinitialize a fresh state dir instead"})); return 1
    con.execute("BEGIN IMMEDIATE")
    try:
        meta_set(con, "schema_version", SCHEMA_VERSION)
        meta_set(con, "round", a.round)
        meta_set(con, "max_submissions", a.max_submissions)
        meta_set(con, "max_generations", a.max_generations)
        meta_set(con, "max_context", a.max_context)
        meta_set(con, "max_output", a.max_output)
        meta_set(con, "deadline_epoch", int(time.time()) + a.runtime_seconds)
        meta_set(con, "test_mode", 1 if a.test_mode else 0)
        meta_set(con, "created_at", now())
        con.execute("COMMIT")
    except Exception:
        con.execute("ROLLBACK"); raise
    print(json.dumps({"ok": True, "round": a.round, "schema_version": SCHEMA_VERSION,
                      "limits": {"submissions": a.max_submissions, "generations": a.max_generations,
                                 "context": a.max_context, "output": a.max_output,
                                 "runtime_seconds": a.runtime_seconds, "test_mode": bool(a.test_mode)}}))
    return 0

ALLOWED_TOP = {"op", "idempotency_key", "kind", "model_id", "input", "config"}
ALLOWED_CFG = {"temperature", "top_p", "max_tokens", "seed", "delay_ms", "enable_thinking"}

# ET-02-S1 environment-correction: canonical model-discovery roots. ET-02
# searched only home-directory paths and omitted the owner's Expansion
# drive, falsely concluding no local generative models existed. These roots
# MUST include the Expansion llm directories; harness/test_discovery_regression.py
# fails if they are removed.
CANONICAL_DISCOVERY_ROOTS = [
    "/media/oddbunny/Expansion/llm/models",
    "/media/oddbunny/Expansion/llm/backends",
    "/home/oddbunny/.lmstudio/models",
    "/home/oddbunny/.lmstudio/hub/models",
    "/home/oddbunny/.lmstudio/apps/bionic/.internal/bundled-models",
    "/home/oddbunny/.ollama/models",
    "/home/oddbunny/.cache/huggingface/hub",
]

def validate_request(con, state, req):
    """Return (error_code, detail) or (None, model). All rejections security-logged by caller."""
    if not isinstance(req, dict): return "MALFORMED", "request not an object"
    unknown = set(req) - ALLOWED_TOP
    if unknown: return "UNAUTHORIZED_FIELD", "unknown top-level fields: %s" % sorted(unknown)
    if req.get("op") != "submit_experiment": return "UNAUTHORIZED_OP", "op not allowlisted: %r" % req.get("op")
    if not req.get("idempotency_key") or not isinstance(req["idempotency_key"], str): return "MALFORMED", "idempotency_key required"
    if req.get("kind") not in ("embedding", "complete"): return "UNAUTHORIZED_KIND", "kind must be embedding|complete"
    reg = load_registry(); model = reg.get(req.get("model_id", ""))
    if not model: return "MODEL_NOT_ALLOWLISTED", "model_id not in registry: %r" % req.get("model_id")
    if model["kind"] != req["kind"]: return "KIND_MISMATCH", "model %s is %s not %s" % (model["model_id"], model["kind"], req["kind"])
    if not isinstance(req.get("input"), str) or not req["input"]: return "MALFORMED", "input must be non-empty string"
    cfg = req.get("config") or {}
    if not isinstance(cfg, dict) or set(cfg) - ALLOWED_CFG: return "UNAUTHORIZED_FIELD", "unknown config fields: %s" % (sorted(set(cfg) - ALLOWED_CFG) if isinstance(cfg, dict) else cfg)
    max_ctx = int(meta_get(con, "max_context", 4096)); max_out = int(meta_get(con, "max_output", 512))
    if est_tokens(req["input"]) > min(max_ctx, model["context_tokens"]):
        return "CONTEXT_EXCEEDED", "est tokens %d > cap %d" % (est_tokens(req["input"]), min(max_ctx, model["context_tokens"]))
    if cfg.get("max_tokens", 0) > max_out: return "OUTPUT_EXCEEDED", "max_tokens > %d" % max_out
    t = cfg.get("temperature")
    if t is not None and not (0 <= float(t) <= 2): return "INVALID_CONFIG", "temperature out of range"
    if cfg.get("seed") is not None and not isinstance(cfg["seed"], int): return "INVALID_CONFIG", "seed must be int"
    if cfg.get("delay_ms", 0) and not (0 <= int(cfg["delay_ms"]) <= 30000): return "INVALID_CONFIG", "delay_ms 0..30000"
    if "enable_thinking" in cfg and not isinstance(cfg["enable_thinking"], bool): return "INVALID_CONFIG", "enable_thinking must be bool"
    if "top_p" in cfg:
        try:
            if not (0 < float(cfg["top_p"]) <= 1): return "INVALID_CONFIG", "top_p out of range"
        except (TypeError, ValueError):
            return "INVALID_CONFIG", "top_p not numeric"
    return None, model

def real_temp_c():
    try:
        out = subprocess.run(["nvidia-smi", "--query-gpu=temperature.gpu",
                              "--format=csv,noheader,nounits"],
                             capture_output=True, text=True, timeout=10)
        if out.returncode != 0: return None
        return int(out.stdout.strip().splitlines()[0])
    except Exception:
        return None

def current_temp(con):
    """(temp_c|None, source). Fake overrides honoured ONLY in test-mode states:
    ET02_FAKE_TEMP_C env, or ET02_FAKE_TEMP_FILE (path to a file containing an
    int temp; ET-03 M0 continuous-thermal test hook — lets a test raise the
    fake temperature DURING generation). Non-test states always use real
    nvidia-smi telemetry; override attempts are security-logged by callers
    that check (thermal_gate), watchers just read real telemetry."""
    if meta_get(con, "test_mode", "0") == "1":
        fpath = os.environ.get("ET02_FAKE_TEMP_FILE")
        if fpath:
            try: return int(Path(fpath).read_text().strip()), "fake-file(test-mode)"
            except Exception: pass
        fake = os.environ.get("ET02_FAKE_TEMP_C")
        if fake is not None:
            try: return int(fake), "fake(test-mode)"
            except Exception: pass
    return real_temp_c(), "real"

def thermal_gate(con):
    """Returns (ok, code, detail). Telemetry required; fake temp only in test_mode states."""
    if meta_get(con, "test_mode", "0") != "1" and (os.environ.get("ET02_FAKE_TEMP_C") is not None or os.environ.get("ET02_FAKE_TEMP_FILE")):
        security_event(con, "thermal", "FAKE_TEMP_NOT_IN_TEST_MODE", "override ignored in non-test state")
    temp, source = current_temp(con)
    if temp is None:
        return False, "TELEMETRY_UNAVAILABLE", "nvidia-smi temperature unavailable; refusing execution"
    if temp >= STOP_C:
        return False, "THERMAL_STOP", "GPU %dC >= stop %dC" % (temp, STOP_C)
    return True, ("THERMAL_WARN" if temp >= WARN_C else "OK"), "%s temp %dC source=%s" % ("WARN" if temp >= WARN_C else "ok", temp, source)

def cmd_submit(a):
    req = json.loads(Path(a.file).read_text()) if a.file else json.loads(a.json)
    con = connect(a.state)
    err, model_or_detail = validate_request(con, a.state, req)
    if err:
        con.execute("BEGIN IMMEDIATE")
        security_event(con, str(req.get("op", "?"))[:40], err, model_or_detail)
        con.execute("COMMIT")
        print(json.dumps({"accepted": False, "error": err, "detail": model_or_detail})); return 2
    model = model_or_detail
    ok, code, detail = thermal_gate(con)
    if not ok:
        con.execute("BEGIN IMMEDIATE"); security_event(con, "submit_experiment", code, detail); con.execute("COMMIT")
        print(json.dumps({"accepted": False, "error": code, "detail": detail})); return 3
    if time.time() > int(meta_get(con, "deadline_epoch", 0)):
        security_event(con, "submit_experiment", "RUNTIME_EXCEEDED", "round deadline passed")
        print(json.dumps({"accepted": False, "error": "RUNTIME_EXCEEDED"})); return 3
    con.execute("BEGIN IMMEDIATE")
    try:
        dup = con.execute("SELECT id,status FROM experiments WHERE idem_key=?", (req["idempotency_key"],)).fetchone()
        if dup:
            security_event(con, "submit_experiment", "DUPLICATE_PREVENTED", "idem_key exists experiment %d status %s" % dup)
            con.execute("COMMIT")
            print(json.dumps({"accepted": False, "duplicate": True, "experiment_id": dup[0], "status": dup[1]})); return 4
        subs, gens = ledger_totals(con)
        if subs + 1 > int(meta_get(con, "max_submissions")) or gens + 1 > int(meta_get(con, "max_generations")):
            security_event(con, "submit_experiment", "BUDGET_EXHAUSTED", "subs %d gens %d" % (subs, gens))
            con.execute("COMMIT")
            print(json.dumps({"accepted": False, "error": "BUDGET_EXHAUSTED", "submissions_used": subs, "generations_used": gens})); return 5
        eid = con.execute("INSERT INTO experiments(idem_key,kind,model_id,status,request,created_at) VALUES(?,?,?,?,?,?)",
                          (req["idempotency_key"], req["kind"], req["model_id"], "queued", canon(req), now())).lastrowid
        con.execute("INSERT INTO ledger(experiment_id,d_submissions,d_generations,kind,reason,at) VALUES(?,?,1,'charge','submit reservation',?)",
                    (eid, 1, now()))
        con.execute("COMMIT")
        print(json.dumps({"accepted": True, "experiment_id": eid, "thermal": detail}))
        return 0
    except sqlite3.IntegrityError:
        con.execute("ROLLBACK")
        row = con.execute("SELECT id,status FROM experiments WHERE idem_key=?", (req["idempotency_key"],)).fetchone()
        print(json.dumps({"accepted": False, "duplicate": True, "experiment_id": row[0], "status": row[1]})); return 4

def interruptible_sleep(con, eid, ms):
    """Sleep in slices; return 'cancelled' if cancel requested."""
    end = time.time() + ms / 1000.0
    while time.time() < end:
        r = con.execute("SELECT cancel_requested FROM experiments WHERE id=?", (eid,)).fetchone()
        if r and r[0]: return "cancelled"
        con.execute("UPDATE experiments SET heartbeat_at=? WHERE id=?", (time.time(), eid))
        time.sleep(0.1)
    return "slept"

def stream_chat(state, con, eid, port, payload):
    """Streamed chat completion (ET-02-S1; ET-03 M0 watchdogs). Returns
    dict(content, reasoning_content, usage, ttft_ms, cancelled, error,
    abort_reason). A watcher thread polls cancel flag + round deadline
    continuously (0.25s) and GPU temperature every ~2s, so cancellation
    works even when inference STALLS (no chunks arriving to poll between),
    the runtime deadline aborts overruns, and >=85C mid-generation stops
    the owned worker. Abort kills ONLY the harness-owned worker; partial
    output is preserved; truncated/killed streams are interrupted, never
    completed."""
    url = "http://127.0.0.1:%d/v1/chat/completions" % port
    req = urllib.request.Request(url, data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json"}, method="POST")
    content_parts, reasoning_parts, usage = [], [], {}
    t0 = time.time(); ttft_ms = None; cancelled = False; error = None; saw_done = False
    last_hb = t0
    abort = {"reason": None, "temp": None}
    stop_evt = threading.Event()
    def _watcher():
        wcon = connect(state)
        tick = 0
        try:
            while not stop_evt.is_set():
                tick += 1
                try:
                    row = wcon.execute("SELECT cancel_requested FROM experiments WHERE id=?", (eid,)).fetchone()
                    if row and row[0]:
                        abort["reason"] = "cancel"; break
                    dl = meta_get(wcon, "deadline_epoch", None)
                    if dl is not None and time.time() > int(dl):
                        abort["reason"] = "deadline"; break
                    if tick % 8 == 0:  # ~2s thermal cadence
                        tNow, _src = current_temp(wcon)
                        if tNow is not None and tNow >= STOP_C:
                            abort["reason"] = "thermal"; abort["temp"] = tNow; break
                except Exception:
                    pass
                stop_evt.wait(0.25)
        finally:
            wcon.close()
        if abort["reason"]:
            stop_worker(state)  # unblocks a stalled stream read promptly
    watcher = threading.Thread(target=_watcher, daemon=True)
    watcher.start()
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            for raw in r:
                now_t = time.time()
                if now_t - last_hb > 1.0:
                    con.execute("UPDATE experiments SET heartbeat_at=? WHERE id=?", (now_t, eid))
                    last_hb = now_t
                row = con.execute("SELECT cancel_requested FROM experiments WHERE id=?", (eid,)).fetchone()
                if row and row[0]:
                    cancelled = True
                    stop_worker(state)
                    break
                line = raw.strip()
                if not line or not line.startswith(b"data:"):
                    continue
                data = line[5:].strip()
                if data == b"[DONE]":
                    saw_done = True; break
                try:
                    obj = json.loads(data)
                except Exception:
                    continue
                if obj.get("usage"):
                    usage = obj["usage"]
                for ch in obj.get("choices") or []:
                    delta = ch.get("delta") or {}
                    c = delta.get("content") or ""
                    rc = delta.get("reasoning_content") or ""
                    if (c or rc) and ttft_ms is None:
                        ttft_ms = round((now_t - t0) * 1000, 1)
                    if c: content_parts.append(c)
                    if rc: reasoning_parts.append(rc)
    except Exception as e:
        error = "%s: %s" % (type(e).__name__, e)
    stop_evt.set(); watcher.join(timeout=8)
    if not cancelled:
        try:
            row = con.execute("SELECT cancel_requested FROM experiments WHERE id=?", (eid,)).fetchone()
            if row and row[0]: cancelled = True
        except Exception: pass
    if abort["reason"] == "cancel": cancelled = True
    if abort["reason"] == "thermal" and not cancelled:
        error = "THERMAL_STOP during generation (temp %sC >= stop %dC); worker stopped" % (abort["temp"], STOP_C)
    elif abort["reason"] == "deadline" and not cancelled:
        error = "RUNTIME_EXCEEDED during generation (round deadline passed); worker stopped"
    if cancelled and abort["reason"] in (None, "cancel"):
        error = "cancelled during generation"
    if not cancelled and error is None and not saw_done:
        # Worker killed/reset mid-stream can surface as a clean EOF at a chunk
        # boundary (no exception). A stream without [DONE] is NOT a completion:
        # truncated output must be recorded as interrupted, never completed.
        error = "stream ended without [DONE] (worker terminated or connection reset)"
    return {"content": "".join(content_parts), "reasoning_content": "".join(reasoning_parts),
            "usage": usage, "ttft_ms": ttft_ms, "cancelled": cancelled, "error": error,
            "abort_reason": abort["reason"]}

def cmd_execute(a):
    con = connect(a.state)
    reconcile(con)
    row = con.execute("SELECT id,kind,model_id,request FROM experiments WHERE id=?", (a.id,)).fetchone()
    if not row: print(json.dumps({"error": "no such experiment"})); return 1
    eid, kind, model_id, reqj = row
    req = json.loads(reqj); cfg = req.get("config") or {}
    # ET-03 M0: runtime deadline enforced at execute too (was submit-only):
    # work queued before the deadline must not start after it.
    if time.time() > int(meta_get(con, "deadline_epoch", 0)):
        security_event(con, "execute", "RUNTIME_EXCEEDED", "round deadline passed before execute")
        print(json.dumps({"error": "RUNTIME_EXCEEDED", "detail": "round deadline passed before execute; experiment left queued"})); return 3
    ok, code, detail = thermal_gate(con)
    if not ok:
        security_event(con, "execute", code, detail)
        print(json.dumps({"error": code, "detail": detail})); return 3
    reg = load_registry(); model = reg[model_id]
    con.execute("BEGIN IMMEDIATE")
    claimed = con.execute("UPDATE experiments SET status='running', started_at=?, heartbeat_at=? WHERE id=? AND status='queued'",
                          (now(), time.time(), eid)).rowcount
    con.execute("COMMIT")
    if not claimed:
        st = con.execute("SELECT status FROM experiments WHERE id=?", (eid,)).fetchone()[0]
        print(json.dumps({"error": "not queued (status=%s); interrupted/cancelled experiments require explicit new submission" % st})); return 4
    t0 = time.time()
    try:
        port, winfo = ensure_worker(a.state, model)
        if cfg.get("delay_ms"):
            if interruptible_sleep(con, eid, int(cfg["delay_ms"])) == "cancelled":
                con.execute("UPDATE experiments SET status='cancelled', finished_at=?, error='cancelled during delay before inference; reservation refunded' WHERE id=?", (now(), eid))
                con.execute("INSERT INTO ledger(experiment_id,d_submissions,d_generations,kind,reason,at) VALUES(?,-1,-1,'refund','cancel before inference',?)", (eid, now()))
                print(json.dumps({"experiment_id": eid, "status": "cancelled", "refunded": True})); return 0
        if con.execute("SELECT cancel_requested FROM experiments WHERE id=?", (eid,)).fetchone()[0]:
            con.execute("UPDATE experiments SET status='cancelled', finished_at=?, error='cancel requested before inference; refunded' WHERE id=?", (now(), eid))
            con.execute("INSERT INTO ledger(experiment_id,d_submissions,d_generations,kind,reason,at) VALUES(?,-1,-1,'refund','cancel before inference',?)", (eid, now()))
            print(json.dumps({"experiment_id": eid, "status": "cancelled", "refunded": True})); return 0
        ttft_ms_val = None
        if kind == "embedding":
            resp = http_json("http://127.0.0.1:%d/v1/embeddings" % port,
                             {"input": req["input"], "model": model_id}, timeout=180)
            output = resp["data"][0]["embedding"]; usage = resp.get("usage", {})
        else:
            # ET-02-S1: streamed chat completion. TTFT measured; partial output
            # preserved in evidence on cancel/kill; reasoning_content recorded
            # separately so thinking-token budget consumption is visible.
            payload = {"model": model_id, "messages": [{"role": "user", "content": req["input"]}],
                       "temperature": cfg.get("temperature", 0.7), "top_p": cfg.get("top_p", 1.0),
                       "max_tokens": cfg.get("max_tokens", 512), "seed": cfg.get("seed", 0),
                       "stream": True, "stream_options": {"include_usage": True}}
            if "enable_thinking" in cfg:
                payload["chat_template_kwargs"] = {"enable_thinking": bool(cfg["enable_thinking"])}
            res = stream_chat(a.state, con, eid, port, payload)
            output = {"content": res["content"], "reasoning_content": res["reasoning_content"]}
            usage = res["usage"]; ttft_ms_val = res["ttft_ms"]
            if res["cancelled"] or res["error"]:
                latency = (time.time() - t0) * 1000
                record = {"experiment_id": eid, "idempotency_key": req["idempotency_key"], "kind": kind,
                          "model_id": model_id, "model_sha256": model["sha256"], "backend": model["backend"],
                          "backend_path": model["backend_path"], "config": cfg,
                          "input": req["input"], "input_sha256": sha256_bytes(req["input"].encode()),
                          "output": output, "usage": usage, "partial": True,
                          "cancelled_during_generation": bool(res["cancelled"]),
                          "abort_reason": res.get("abort_reason"),
                          "stream_error": res["error"], "ttft_ms": ttft_ms_val,
                          "latency_ms": round(latency, 1), "worker_pid": winfo["pid"],
                          "thermal": detail, "at": now()}
                seq, rh = append_evidence(a.state, record)
                if res["cancelled"]:
                    con.execute("UPDATE experiments SET status='cancelled', finished_at=?, latency_ms=?, evidence_seq=?, error='cancelled during generation; charge retained; partial output in evidence' WHERE id=?",
                                (now(), latency, seq, eid))
                    print(json.dumps({"experiment_id": eid, "status": "cancelled", "evidence_seq": seq,
                                      "record_hash": rh, "latency_ms": round(latency),
                                      "partial_chars": len(res["content"])}))
                    return 0
                con.execute("UPDATE experiments SET status='interrupted', finished_at=?, latency_ms=?, evidence_seq=?, error=? WHERE id=?",
                            (now(), latency, seq, str(res["error"])[:400], eid))
                security_event(con, "execute", "INTERRUPTED_DURING_GENERATION", str(res["error"])[:200])
                print(json.dumps({"experiment_id": eid, "status": "interrupted", "evidence_seq": seq,
                                  "record_hash": rh, "latency_ms": round(latency),
                                  "partial_chars": len(res["content"]), "error": str(res["error"])[:300],
                                  "note": "charge retained; partial output preserved; explicit rerun with NEW idempotency_key required"}))
                return 6
        latency = (time.time() - t0) * 1000
        record = {"experiment_id": eid, "idempotency_key": req["idempotency_key"], "kind": kind,
                  "model_id": model_id, "model_sha256": model["sha256"], "backend": model["backend"],
                  "backend_path": model["backend_path"], "config": cfg,
                  "input": req["input"], "input_sha256": sha256_bytes(req["input"].encode()),
                  "output": output, "usage": usage, "ttft_ms": ttft_ms_val, "latency_ms": round(latency, 1),
                  "worker_pid": winfo["pid"], "thermal": detail, "at": now()}
        seq, rh = append_evidence(a.state, record)
        con.execute("UPDATE experiments SET status='completed', finished_at=?, latency_ms=?, evidence_seq=? WHERE id=?",
                    (now(), latency, seq, eid))
        print(json.dumps({"experiment_id": eid, "status": "completed", "evidence_seq": seq, "record_hash": rh, "latency_ms": round(latency)}))
        return 0
    except Exception as e:
        con.execute("UPDATE experiments SET status='interrupted', finished_at=?, error=? WHERE id=?",
                    (now(), str(e)[:500], eid))
        security_event(con, "execute", "INTERRUPTED", str(e)[:300])
        print(json.dumps({"experiment_id": eid, "status": "interrupted", "error": str(e)[:300],
                          "note": "charge retained; explicit rerun with a NEW idempotency_key required; no identical resume claimed"}))
        return 6

def cmd_cancel(a):
    con = connect(a.state)
    row = con.execute("SELECT status FROM experiments WHERE id=?", (a.id,)).fetchone()
    if not row: print(json.dumps({"error": "no such experiment"})); return 1
    st = row[0]
    if st == "queued":
        con.execute("BEGIN IMMEDIATE")
        con.execute("UPDATE experiments SET status='cancelled', finished_at=?, error='cancelled while queued; refunded' WHERE id=? AND status='queued'", (now(), a.id))
        con.execute("INSERT INTO ledger(experiment_id,d_submissions,d_generations,kind,reason,at) VALUES(?,-1,-1,'refund','cancel queued',?)", (a.id, now()))
        con.execute("COMMIT")
        print(json.dumps({"experiment_id": a.id, "status": "cancelled", "refunded": True})); return 0
    if st == "running":
        con.execute("UPDATE experiments SET cancel_requested=1 WHERE id=?", (a.id,))
        print(json.dumps({"experiment_id": a.id, "status": "running", "cancel_requested": True})); return 0
    print(json.dumps({"experiment_id": a.id, "status": st, "note": "terminal; no change"})); return 0

def cmd_test_kill_worker(a):
    """Fault injection: terminate ONLY the harness-owned worker. Marks nothing;
    the running execute() call observes failure and records interruption."""
    info = worker_info(a.state)
    if not info: print(json.dumps({"error": "no worker"})); return 1
    pid = info["pid"]
    if not pid_alive(pid): print(json.dumps({"error": "worker not alive"})); return 1
    cmd = pid_cmdline(pid)
    if "llama-server" not in cmd or str(info["port"]) not in cmd:
        print(json.dumps({"error": "refusing: pid cmdline does not match owned worker", "cmdline": cmd[:200]})); return 2
    con = connect(a.state); security_event(con, "test-kill-worker", "WORKER_KILLED_BY_TEST", "pid %d" % pid); con.close()
    try: os.killpg(os.getpgid(pid), signal.SIGKILL)
    except Exception: os.kill(pid, signal.SIGKILL)
    p = worker_file(a.state)
    if p.exists(): p.unlink()
    print(json.dumps({"killed_owned_worker_pid": pid})); return 0

def cmd_status(a):
    con = connect(a.state)
    rec = reconcile(con)
    subs, gens = ledger_totals(con)
    counts = dict(con.execute("SELECT status,COUNT(*) FROM experiments GROUP BY status").fetchall())
    secs = con.execute("SELECT COUNT(*) FROM security_events").fetchone()[0]
    w = worker_info(a.state)
    out = {"round": meta_get(con, "round"), "reconciled_interrupted": rec,
           "limits": {"submissions": meta_get(con, "max_submissions"), "generations": meta_get(con, "max_generations"),
                      "context": meta_get(con, "max_context"), "output": meta_get(con, "max_output"),
                      "test_mode": meta_get(con, "test_mode")},
           "used": {"submissions": subs, "generations": gens}, "experiments_by_status": counts,
           "security_events": secs, "worker": ({"pid": w["pid"], "model_id": w["model_id"], "alive": pid_alive(w["pid"])} if w else None),
           "thermal": str(gpu_temp_c())}
    print(json.dumps(out, indent=1)); return 0

def cmd_history(a):
    con = connect(a.state); reconcile(con)
    rows = con.execute("SELECT id,idem_key,kind,model_id,status,latency_ms,error,evidence_seq FROM experiments ORDER BY id").fetchall()
    print(json.dumps([{"id": r[0], "idem": r[1], "kind": r[2], "model": r[3], "status": r[4],
                       "latency_ms": r[5], "error": r[6], "evidence_seq": r[7]} for r in rows], indent=1)); return 0

def cmd_verify_checkpoint(a):
    con = connect(a.state)
    sv = meta_get(con, "schema_version")
    if sv != str(SCHEMA_VERSION):
        print(json.dumps({"compatible": False, "reason": "schema_version %s != harness %d" % (sv, SCHEMA_VERSION)})); return 1
    reg = load_registry()
    for mid, m in reg.items():
        ok, fp = verify_fingerprint(m)
        if not ok:
            print(json.dumps({"compatible": False, "reason": "fingerprint fail %s: %s" % (mid, fp)})); return 1
    ok, msg = verify_chain(a.state)
    print(json.dumps({"compatible": ok, "chain": msg})); return 0 if ok else 1

def cmd_export(a):
    con = connect(a.state); reconcile(con)
    outdir = Path(a.out); outdir.mkdir(parents=True, exist_ok=True)
    subs, gens = ledger_totals(con)
    hist = [{"id": r[0], "idem": r[1], "kind": r[2], "model": r[3], "status": r[4], "latency_ms": r[5], "error": r[6], "evidence_seq": r[7]}
            for r in con.execute("SELECT id,idem_key,kind,model_id,status,latency_ms,error,evidence_seq FROM experiments ORDER BY id")]
    secs = [{"seq": r[0], "at": r[1], "op": r[2], "reason": r[3], "detail": r[4]}
            for r in con.execute("SELECT seq,at,op,reason,detail FROM security_events ORDER BY seq")]
    led = [{"seq": r[0], "eid": r[1], "ds": r[2], "dg": r[3], "kind": r[4], "reason": r[5], "at": r[6]}
           for r in con.execute("SELECT seq,experiment_id,d_submissions,d_generations,kind,reason,at FROM ledger ORDER BY seq")]
    ok, msg = verify_chain(a.state)
    bundle = {"round": meta_get(con, "round"), "exported_at": now(), "schema_version": SCHEMA_VERSION,
              "limits": {"submissions": meta_get(con, "max_submissions"), "generations": meta_get(con, "max_generations")},
              "used": {"submissions": subs, "generations": gens}, "chain_ok": ok, "chain": msg,
              "history": hist, "ledger": led, "security_events": secs}
    (outdir / "bundle.json").write_text(json.dumps(bundle, indent=1))
    src = Path(a.state) / "evidence.jsonl"
    if src.exists(): shutil.copy(src, outdir / "evidence.jsonl")
    manifest = {}
    for p in sorted(outdir.iterdir()):
        if p.name != "manifest.json": manifest[p.name] = sha256_file(p)
    (outdir / "manifest.json").write_text(json.dumps(manifest, indent=1))
    print(json.dumps({"exported": str(outdir), "chain_ok": ok, "files": list(manifest)})); return 0

def cmd_preflight(a):
    def run(cmd, timeout=15):
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
            return r.returncode, (r.stdout + r.stderr).strip()[:2000]
        except Exception as e: return -1, str(e)
    rc, gpu = run(["nvidia-smi", "--query-gpu=name,temperature.gpu,memory.total,memory.used,utilization.gpu", "--format=csv,noheader"])
    mem = {}
    for line in Path("/proc/meminfo").read_text().splitlines()[:4]:
        k, v = line.split(":"); mem[k.strip()] = v.strip()
    du = shutil.disk_usage(str(Path.home()))
    backends = []
    for cand in ["/media/oddbunny/Expansion/llm/backends/llama-b13710/llama-server-gpu", str(HERE.parent / "x"), "/home/oddbunny/.lmstudio/extensions/backends/llama.cpp-linux-x86_64-vulkan-avx2-2.70.0/llama-server",
                 "/home/oddbunny/.lmstudio/extensions/backends/llama.cpp-linux-x86_64-avx2-2.70.0/llama-server",
                 "/home/oddbunny/.lmstudio/extensions/backends/llama.cpp-linux-x86_64-nvidia-cuda12-avx2-2.71.0/llama-server"]:
        if Path(cand).exists():
            rcc, ver = run([cand, "--version"], timeout=10)
            backends.append({"path": cand, "version_rc": rcc, "version": ver.splitlines()[0] if ver else ""})
    competing = []
    for pid in os.listdir("/proc"):
        if not pid.isdigit() or int(pid) == os.getpid(): continue
        c = pid_cmdline(int(pid))
        if ("llama-server" in c or "ollama" in c) and "harness.py" not in c:
            competing.append({"pid": int(pid), "cmdline": c[:160]})
    reg = json.loads((HERE / "models.json").read_text())
    found = []
    for m in reg["models"]:
        p = Path(m["path"]); found.append({"model_id": m["model_id"], "kind": m["kind"], "exists": p.exists(),
                                           "bytes": p.stat().st_size if p.exists() else None,
                                           "sha256_match": (sha256_file(p) == m["sha256"]) if p.exists() else False})
    # ET-02-S1 discovery regression guard: enumerate GGUF files under every
    # canonical root (incl. Expansion). ET-02 omitted Expansion and missed them.
    discovery = {}
    for root in CANONICAL_DISCOVERY_ROOTS:
        hits = []
        rp = Path(root)
        if rp.exists():
            for p in sorted(rp.rglob("*.gguf"))[:400]:
                try: hits.append({"path": str(p), "bytes": p.stat().st_size})
                except Exception: pass
        discovery[root] = hits
    out = {"at": now(), "gpu_query_rc": rc, "gpu": gpu, "meminfo_head": mem,
           "canonical_discovery_roots": CANONICAL_DISCOVERY_ROOTS, "discovery_gguf": discovery,
           "disk_home": {"total_gb": round(du.total/1e9,1), "free_gb": round(du.free/1e9,1), "used_pct": round(100*du.used/du.total,1)},
           "backends": backends, "registered_models_found": found,
           "generative_candidates_searched": reg.get("search_locations"),
           "competing_inference_processes": competing,
           "ollama_on_path": shutil.which("ollama"), "torch_importable": False}
    try:
        import torch  # noqa
        out["torch_importable"] = True; out["torch_cuda"] = torch.cuda.is_available()
    except Exception:
        pass
    Path(a.out).write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1)); return 0

def main():
    ap = argparse.ArgumentParser(prog="harness.py")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("init-round"); p.add_argument("--state", required=True); p.add_argument("--round", required=True)
    p.add_argument("--max-submissions", type=int, default=40); p.add_argument("--max-generations", type=int, default=120)
    p.add_argument("--max-context", type=int, default=4096); p.add_argument("--max-output", type=int, default=512)
    p.add_argument("--runtime-seconds", type=int, default=3600); p.add_argument("--test-mode", action="store_true"); p.add_argument("--force", action="store_true")
    p.set_defaults(fn=cmd_init_round)
    p = sub.add_parser("submit"); p.add_argument("--state", required=True); p.add_argument("--file"); p.add_argument("--json"); p.set_defaults(fn=cmd_submit)
    p = sub.add_parser("execute"); p.add_argument("--state", required=True); p.add_argument("--id", type=int, required=True); p.set_defaults(fn=cmd_execute)
    p = sub.add_parser("cancel"); p.add_argument("--state", required=True); p.add_argument("--id", type=int, required=True); p.set_defaults(fn=cmd_cancel)
    p = sub.add_parser("test-kill-worker"); p.add_argument("--state", required=True); p.set_defaults(fn=cmd_test_kill_worker)
    p = sub.add_parser("worker-stop"); p.add_argument("--state", required=True); p.set_defaults(fn=lambda a: (stop_worker(a.state), print(json.dumps({"stopped": True})), 0)[2])
    p = sub.add_parser("status"); p.add_argument("--state", required=True); p.set_defaults(fn=cmd_status)
    p = sub.add_parser("history"); p.add_argument("--state", required=True); p.set_defaults(fn=cmd_history)
    p = sub.add_parser("verify-checkpoint"); p.add_argument("--state", required=True); p.set_defaults(fn=cmd_verify_checkpoint)
    p = sub.add_parser("verify-chain"); p.add_argument("--state", required=True)
    p.set_defaults(fn=lambda a: (lambda r: (print(json.dumps({"ok": r[0], "detail": r[1]})), 0 if r[0] else 1)[1])(verify_chain(a.state)))
    p = sub.add_parser("export"); p.add_argument("--state", required=True); p.add_argument("--out", required=True); p.set_defaults(fn=cmd_export)
    p = sub.add_parser("preflight"); p.add_argument("--out", required=True); p.set_defaults(fn=cmd_preflight)
    a = ap.parse_args()
    sys.exit(a.fn(a))

if __name__ == "__main__":
    main()
