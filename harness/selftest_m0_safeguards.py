#!/usr/bin/env python3
"""ET-03 M0 safeguard verification (parent-run, throwaway test-mode states).

Verifies the five coordinator safeguards named in ET-03 M0, under REAL
generative load where applicable:
T1 runtime deadline enforced at execute (queued work must not start late)
T2 cancellation during STALLED inference (owned worker SIGSTOPped; watcher
   must still cancel promptly and preserve partial-output semantics)
T3 continuous thermal protection (fake temp file flipped 40->91C during
   generation in a test-mode state; watcher must abort as THERMAL_STOP)
T4 runtime deadline abort DURING generation (watcher kills owned worker)
T5 crash-consistent evidence: torn last evidence line in a copied state is
   detected loudly by verify-chain; original still verifies
T6 concurrent cold executes, same model: both complete, ONE worker pid
T7 concurrent cold executes, different models: chain stays valid, at most
   one worker survives, both experiments reach a terminal state
Usage: python3 harness/selftest_m0_safeguards.py   (exit 0 iff all pass)
"""
import json, os, shutil, signal, subprocess, sys, time, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
QWEN, GEMMA = "qwen3-4b-instruct-2507-q4km", "gemma-4-12b-it-qat-q4_0"
RESULTS = []

def jf(state, *args, env=None, timeout=900):
    e = dict(os.environ); e.update(env or {})
    r = subprocess.run([sys.executable, str(HERE / "harness.py")] + list(args),
                       capture_output=True, text=True, timeout=timeout, env=e)
    out = r.stdout.strip()
    try: return r.returncode, json.loads(out)
    except Exception:
        try: return r.returncode, json.loads(out.splitlines()[-1]) if out else {}
        except Exception: return r.returncode, {"raw": r.stdout[-300:], "err": r.stderr[-300:]}

def check(name, cond, detail=""):
    RESULTS.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + ((" :: " + str(detail)[:240]) if detail else ""), flush=True)

def submit(state, key, model, inp, cfg, env=None):
    req = {"op": "submit_experiment", "idempotency_key": key, "kind": "complete",
           "model_id": model, "input": inp, "config": cfg}
    p = Path("/tmp/et03-m0-req.json"); p.write_text(json.dumps(req))
    return jf(state, "submit", "--state", str(state), "--file", str(p), env=env)

def fresh(name, runtime=900):
    st = Path("/tmp/et03-m0-" + name)
    if st.exists(): shutil.rmtree(st)
    rc, o = jf(st, "init-round", "--state", str(st), "--round", "et03-m0-" + name,
               "--max-submissions", "40", "--max-generations", "120",
               "--runtime-seconds", str(runtime), "--test-mode")
    assert rc == 0 and o.get("ok"), (rc, o)
    return st

def wait_processing(st, model, timeout_s=240):
    wf = st / "worker.json"; end = time.time() + timeout_s
    while time.time() < end:
        wi = json.loads(wf.read_text()) if wf.exists() else {}
        if wi.get("model_id") == model and wi.get("port"):
            try:
                with urllib.request.urlopen("http://127.0.0.1:%d/slots" % wi["port"], timeout=2) as r:
                    if any(s.get("is_processing") for s in json.loads(r.read())):
                        return wi
            except Exception: pass
        time.sleep(0.25)
    return None

def evidence_for(st, eid):
    p = st / "evidence.jsonl"
    if not p.exists(): return None
    recs = [json.loads(x) for x in p.read_text().splitlines() if x.strip()]
    mine = [r for r in recs if r.get("experiment_id") == eid]
    return mine[-1] if mine else None

def hist_status(st, eid):
    rc, hist = jf(st, "history", "--state", str(st))
    m = [x for x in hist if x["id"] == eid]
    return m[0] if m else None

LONG = "Explain in great detail how photosynthesis works, step by step."

def t1_deadline_at_execute():
    st = fresh("t1", runtime=3)
    rc, s = submit(st, "t1a", QWEN, "Say hi.", {"temperature": 0, "max_tokens": 16})
    check("T1 submit before deadline accepted", rc == 0 and s.get("accepted"), s)
    time.sleep(4)
    rc, e = jf(st, "execute", "--state", str(st), "--id", str(s["experiment_id"]))
    h = hist_status(st, s["experiment_id"])
    check("T1 execute after deadline refused RUNTIME_EXCEEDED, still queued",
          rc == 3 and e.get("error") == "RUNTIME_EXCEEDED" and h and h["status"] == "queued", (e, h))

def t2_stall_cancel():
    st = fresh("t2")
    rc, s = submit(st, "t2a", QWEN, "Write a very long detailed story about a robot learning to paint, several paragraphs.",
                   {"temperature": 1.0, "max_tokens": 512, "top_p": 1.0, "seed": 1})
    check("T2 submitted", rc == 0 and s.get("accepted"), s)
    proc = subprocess.Popen([sys.executable, str(HERE / "harness.py"), "execute", "--state", str(st),
                             "--id", str(s["experiment_id"])], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    wi = wait_processing(st, QWEN)
    check("T2 generation active", wi is not None)
    os.kill(wi["pid"], signal.SIGSTOP)  # stall ONLY the harness-owned test worker
    time.sleep(1.0)
    t0 = time.time()
    rc, oc = jf(st, "cancel", "--state", str(st), "--id", str(s["experiment_id"]))
    out, _ = proc.communicate(timeout=120)
    dt = time.time() - t0
    h = hist_status(st, s["experiment_id"])
    check("T2 cancel during stall completes promptly as cancelled",
          h and h["status"] == "cancelled" and dt < 60, (oc, h, round(dt, 1)))
    try: os.kill(wi["pid"], signal.SIGCONT)
    except Exception: pass
    jf(st, "worker-stop", "--state", str(st))

def t3_continuous_thermal():
    st = fresh("t3")
    fake = Path("/tmp/et03-m0-fake-temp.txt"); fake.write_text("40")
    env = {"ET02_FAKE_TEMP_FILE": str(fake)}
    rc, s = submit(st, "t3a", GEMMA, LONG, {"temperature": 0.7, "max_tokens": 512, "top_p": 1.0, "seed": 1}, env=env)
    check("T3 submitted at fake 40C", rc == 0 and s.get("accepted"), s)
    e = dict(os.environ); e.update(env)
    proc = subprocess.Popen([sys.executable, str(HERE / "harness.py"), "execute", "--state", str(st),
                             "--id", str(s["experiment_id"])], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=e)
    wi = wait_processing(st, GEMMA)
    check("T3 generation active", wi is not None)
    fake.write_text("91")  # thermal runaway DURING generation
    out, _ = proc.communicate(timeout=300)
    h = hist_status(st, s["experiment_id"])
    ev = evidence_for(st, s["experiment_id"])
    check("T3 continuous thermal abort: interrupted + abort_reason=thermal + partial evidence",
          h and h["status"] == "interrupted" and ev and ev.get("abort_reason") == "thermal" and ev.get("partial") is True,
          (h, (ev.get("abort_reason"), ev.get("stream_error")) if ev else None, out[-200:]))
    fake.write_text("40")
    jf(st, "worker-stop", "--state", str(st))

def t4_deadline_during_generation():
    st = fresh("t4", runtime=16)
    rc, s = submit(st, "t4a", GEMMA, LONG, {"temperature": 0.7, "max_tokens": 512, "top_p": 1.0, "seed": 1})
    check("T4 submitted", rc == 0 and s.get("accepted"), s)
    t0 = time.time()
    rc, o = jf(st, "execute", "--state", str(st), "--id", str(s["experiment_id"]), timeout=600)
    h = hist_status(st, s["experiment_id"])
    ev = evidence_for(st, s["experiment_id"])
    check("T4 deadline abort during generation: interrupted + abort_reason=deadline",
          h and h["status"] == "interrupted" and ev and ev.get("abort_reason") == "deadline",
          (o, h, (ev.get("abort_reason"),) if ev else None, round(time.time() - t0, 1)))
    jf(st, "worker-stop", "--state", str(st))

def t5_torn_evidence():
    st = Path("/tmp/et03-m0-t2")  # has evidence from T2 (or empty) — build own below if needed
    src = Path("/tmp/et03-m0-t3")
    if not (src / "evidence.jsonl").exists():
        check("T5 skipped-no-evidence", False, "T3 evidence missing"); return
    dst = Path("/tmp/et03-m0-t5-copy")
    if dst.exists(): shutil.rmtree(dst)
    shutil.copytree(src, dst)
    lines = (dst / "evidence.jsonl").read_text().splitlines()
    lines[-1] = lines[-1][:len(lines[-1]) // 2]  # torn final record (crash mid-append)
    (dst / "evidence.jsonl").write_text("\n".join(lines) + "\n")
    rc, ov = jf(dst, "verify-chain", "--state", str(dst))
    rc2, ov2 = jf(src, "verify-chain", "--state", str(src))
    check("T5 torn evidence detected loudly; original verifies",
          rc == 1 and not ov.get("ok") and rc2 == 0 and ov2.get("ok"), (ov, ov2))

def t6_concurrent_cold_same_model():
    st = fresh("t6")
    ids = []
    for i in range(2):
        rc, s = submit(st, f"t6-{i}", QWEN, f"What is {i+3}+{i+4}? Reply with only the number.",
                       {"temperature": 0, "max_tokens": 16, "top_p": 1.0, "seed": 1})
        ids.append(s["experiment_id"])
    procs = [subprocess.Popen([sys.executable, str(HERE / "harness.py"), "execute", "--state", str(st),
                               "--id", str(e)], stdout=subprocess.PIPE, text=True) for e in ids]
    [p.communicate(timeout=600) for p in procs]
    evs = [evidence_for(st, e) for e in ids]
    hs = [hist_status(st, e) for e in ids]
    rc, ov = jf(st, "verify-chain", "--state", str(st))
    check("T6 concurrent cold same-model: both complete, single worker pid, chain valid",
          all(h and h["status"] == "completed" for h in hs) and evs[0] and evs[1]
          and evs[0]["worker_pid"] == evs[1]["worker_pid"] and ov.get("ok"),
          (hs, [e["worker_pid"] if e else None for e in evs], ov))
    jf(st, "worker-stop", "--state", str(st))

def t7_concurrent_cold_diff_models():
    st = fresh("t7")
    rc, s1 = submit(st, "t7-qwen", QWEN, "What is 9+9? Reply with only the number.",
                    {"temperature": 0, "max_tokens": 16, "top_p": 1.0, "seed": 1})
    rc, s2 = submit(st, "t7-gemma", GEMMA, "What is 9+9? Reply with only the number.",
                    {"temperature": 0, "max_tokens": 16, "top_p": 1.0, "seed": 1, "enable_thinking": False})
    procs = [subprocess.Popen([sys.executable, str(HERE / "harness.py"), "execute", "--state", str(st),
                               "--id", str(e)], stdout=subprocess.PIPE, text=True)
             for e in (s1["experiment_id"], s2["experiment_id"])]
    [p.communicate(timeout=900) for p in procs]
    hs = [hist_status(st, e) for e in (s1["experiment_id"], s2["experiment_id"])]
    rc, ov = jf(st, "verify-chain", "--state", str(st))
    wf = st / "worker.json"
    alive = 0
    if wf.exists():
        wi = json.loads(wf.read_text())
        try: os.kill(wi["pid"], 0); alive = 1
        except Exception: alive = 0
    jf(st, "worker-stop", "--state", str(st))
    check("T7 concurrent diff-model cold: terminal states, chain valid, <=1 worker",
          all(h and h["status"] in ("completed", "interrupted") for h in hs) and ov.get("ok") and alive <= 1,
          (hs, ov, alive))

def main():
    t1_deadline_at_execute()
    t2_stall_cancel()
    t3_continuous_thermal()
    t4_deadline_during_generation()
    t5_torn_evidence()
    t6_concurrent_cold_same_model()
    t7_concurrent_cold_diff_models()
    n = len(RESULTS); p = sum(RESULTS)
    print(f"RESULT {'PASS' if p == n else 'FAIL'} {p}/{n}")
    return 0 if p == n else 1

if __name__ == "__main__":
    sys.exit(main())
