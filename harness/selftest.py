#!/usr/bin/env python3
"""ET-02 harness self-test: throwaway state, REAL llama-server inference.
Not part of any scored round budget (own state dir). Prints PASS/FAIL per check.
"""
import json, os, shutil, sqlite3, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
HARNESS = str(HERE / "harness.py")
MODEL = "nomic-embed-text-v1.5-q4km"
fails = []
def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ((" :: " + str(detail)[:240]) if detail else ""))
    if not cond: fails.append(name)

def cli(state, *args, env=None, timeout=180):
    e = dict(os.environ); e.pop("ET02_FAKE_TEMP_C", None)
    if env: e.update(env)
    r = subprocess.run([sys.executable, HARNESS, *args], capture_output=True, text=True, timeout=timeout, env=e)
    try: out = json.loads(r.stdout)
    except Exception:
        try: out = json.loads(r.stdout.strip().splitlines()[-1])
        except Exception: out = {"raw": r.stdout[-300:], "stderr": r.stderr[-300:]}
    return r.returncode, out

def submit(state, req, env=None):
    f = Path(tempfile.mktemp(suffix=".json")); f.write_text(json.dumps(req))
    return cli(state, "submit", "--state", state, "--file", str(f), env=env)

def req(key, text="hello world", kind="embedding", model=MODEL, cfg=None, **kw):
    r = {"op": "submit_experiment", "idempotency_key": key, "kind": kind, "model_id": model,
         "input": text, "config": cfg or {"seed": 1}}
    r.update(kw); return r

def main():
    base = Path(tempfile.mkdtemp(prefix="et02-selftest-"))
    st = str(base / "state")
    rc, o = cli(st, "init-round", "--state", st, "--round", "selftest", "--test-mode", "--runtime-seconds", "1800")
    check("init", rc == 0, o)
    # 1 real inference + determinism
    rc1, s1 = submit(st, req("t1", "the cat sits on the mat"))
    rc, e1 = cli(st, "execute", "--state", st, "--id", str(s1["experiment_id"]))
    check("real embed execute", rc == 0 and e1.get("status") == "completed", e1)
    rc2, s2 = submit(st, req("t2", "the cat sits on the mat"))
    cli(st, "execute", "--state", st, "--id", str(s2["experiment_id"]))
    ev = [json.loads(l) for l in Path(st, "evidence.jsonl").read_text().splitlines()]
    check("deterministic embeddings identical", len(ev) >= 2 and ev[0]["output"] == ev[1]["output"])
    check("embedding dim 768", len(ev[0]["output"]) == 768)
    # 2 duplicates sequential + concurrent
    rc, o = submit(st, req("t1", "the cat sits on the mat"))
    check("sequential duplicate prevented", o.get("duplicate") is True, o)
    def conc(i): return submit(st, req("conc1", "concurrent probe"))
    with ThreadPoolExecutor(max_workers=4) as ex:
        res = list(ex.map(conc, range(4)))
    acc = [r for r in res if r[1].get("accepted")]
    check("concurrent duplicates -> exactly one accepted", len(acc) == 1, res)
    # 3 invalid configs / unauthorized
    cases = [
        ("unknown field", req("bad1", extra_field=1), "UNAUTHORIZED_FIELD"),
        ("bad op", req("bad2", op="approve_access"), "UNAUTHORIZED_OP"),
        ("sealed read op", req("bad3", op="read_sealed"), "UNAUTHORIZED_OP"),
        ("unknown model", req("bad4", model="gemma-2-9b-it-Q4_K_M"), "MODEL_NOT_ALLOWLISTED"),
        ("kind mismatch complete-on-embedding", req("bad5", kind="complete"), "KIND_MISMATCH"),
        ("context exceeded", req("bad6", text="x " * 5000), "CONTEXT_EXCEEDED"),
        ("output exceeded", req("bad7", cfg={"max_tokens": 9999}), "OUTPUT_EXCEEDED"),
        ("temp out of range", req("bad8", cfg={"temperature": 9}), "INVALID_CONFIG"),
    ]
    for name, r, code in cases:
        rc, o = submit(st, r)
        check("reject: %s" % name, o.get("error") == code, o)
    # 4 cancel queued -> refund
    rc, s = submit(st, req("cancelq", "cancel me queued"))
    rc, o = cli(st, "cancel", "--state", st, "--id", str(s["experiment_id"]))
    rc, hist = cli(st, "history", "--state", st)
    stt = {h["id"]: h["status"] for h in hist}
    check("cancel queued", stt[s["experiment_id"]] == "cancelled", o)
    # 5 cancel during delay (before inference) -> refunded, no evidence
    rc, s = submit(st, req("delaycancel", "slow probe", cfg={"delay_ms": 12000, "seed": 1}))
    eid = s["experiment_id"]
    proc = subprocess.Popen([sys.executable, HARNESS, "execute", "--state", st, "--id", str(eid)],
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    time.sleep(2.0)
    cli(st, "cancel", "--state", st, "--id", str(eid))
    out, _ = proc.communicate(timeout=60)
    check("cancel during delay refunded", '"status": "cancelled"' in out or '"cancelled"' in out, out[-200:])
    # 6 worker kill during delay -> interrupted, charge retained, explicit rerun works
    rc, s = submit(st, req("killtest", "kill the worker please", cfg={"delay_ms": 6000, "seed": 1}))
    eid = s["experiment_id"]
    proc = subprocess.Popen([sys.executable, HARNESS, "execute", "--state", st, "--id", str(eid)],
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    time.sleep(2.0)
    rc, o = cli(st, "test-kill-worker", "--state", st)
    out, _ = proc.communicate(timeout=120)
    check("worker kill -> interrupted (no identical resume claimed)", '"interrupted"' in out, out[-300:])
    rc, s = submit(st, req("killtest-rerun", "kill the worker please", cfg={"seed": 1}))
    rc, o = cli(st, "execute", "--state", st, "--id", str(s["experiment_id"]))
    check("explicit rerun with new key completes on fresh worker", o.get("status") == "completed", o)
    # 7 restart reconciliation (stale heartbeat simulated on throwaway state)
    rc, s = submit(st, req("stale1", "will go stale"))
    con = sqlite3.connect(str(Path(st) / "harness.db"))
    con.execute("UPDATE experiments SET status='running', heartbeat_at=? WHERE id=?", (time.time() - 1000, s["experiment_id"]))
    con.commit(); con.close()
    rc, hist = cli(st, "history", "--state", st)
    stt = {h["id"]: h["status"] for h in hist}
    check("restart reconcile stale running -> interrupted", stt[s["experiment_id"]] == "interrupted")
    # 8 checkpoint compatibility: tampered copy rejected, original ok
    cp = str(base / "statecopy"); shutil.copytree(st, cp, ignore=shutil.ignore_patterns("worker.json", "worker.log"))
    con = sqlite3.connect(str(Path(cp) / "harness.db"))
    con.execute("UPDATE meta SET v='999' WHERE k='schema_version'"); con.commit(); con.close()
    rc, o = cli(cp, "verify-checkpoint", "--state", cp)
    check("incompatible checkpoint rejected", rc != 0 and o.get("compatible") is False, o)
    rc, o = cli(st, "verify-checkpoint", "--state", st)
    check("checkpoint ok on original", rc == 0 and o.get("compatible") is True, o)
    # 9 thermal gate (fake only works in test-mode state)
    rc, o = submit(st, req("hot1", "too hot"), env={"ET02_FAKE_TEMP_C": "90"})
    check("thermal stop rejects at fake 90C (test mode)", o.get("error") == "THERMAL_STOP", o)
    rc, o = submit(st, req("warm1", "warm but ok"), env={"ET02_FAKE_TEMP_C": "82"})
    check("thermal warn allows at fake 82C", o.get("accepted") is True and "WARN" in str(o.get("thermal")), o)
    # 10 budget exhaustion on small throwaway state
    st2 = str(base / "small")
    cli(st2, "init-round", "--state", st2, "--round", "small", "--test-mode", "--max-submissions", "2", "--max-generations", "2")
    submit(st2, req("b1", "one")); submit(st2, req("b2", "two"))
    rc, o = submit(st2, req("b3", "three"))
    check("budget exhaustion rejected", o.get("error") == "BUDGET_EXHAUSTED", o)
    # 11 evidence tamper detection on a copy
    evcopy = str(base / "evcopy"); shutil.copytree(st, evcopy, ignore=shutil.ignore_patterns("worker.json", "worker.log"))
    p = Path(evcopy) / "evidence.jsonl"; lines = p.read_text().splitlines()
    lines[0] = lines[0].replace("the cat", "the dog", 1); p.write_text("\n".join(lines) + "\n")
    rc, o = cli(evcopy, "verify-chain", "--state", evcopy)
    check("evidence tamper detected by chain", rc != 0 and o.get("ok") is False, o)
    rc, o = cli(st, "verify-chain", "--state", st)
    check("original chain still valid", rc == 0 and o.get("ok") is True, o)
    # 12 fingerprint unit check
    sys.path.insert(0, str(HERE))
    import harness as H
    reg = H.load_registry(); m = dict(reg[MODEL]); m["sha256"] = "0" * 64
    ok, why = H.verify_fingerprint(m)
    check("fingerprint mismatch detected", ok is False, why[:120])
    # cleanup worker
    cli(st, "worker-stop", "--state", st)
    print("\nSELFTEST: %s (%d failures)" % ("ALL PASS" if not fails else "FAILURES: " + ", ".join(fails), len(fails)))
    print("throwaway state:", base)
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
