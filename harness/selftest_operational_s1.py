#!/usr/bin/env python3
"""ET-02-S1 M5 operational-reliability completion trials (parent-run, throwaway).

Trials under REAL generative load (Qwen3-4B + Gemma 4 12B QAT, CUDA):
1. Coordinator (execute process) killed mid-generation -> restart reconcile
   marks experiment interrupted after heartbeat staleness; charge retained.
2. Concurrent duplicate submissions (same idempotency key, parallel) ->
   exactly one accepted, one DUPLICATE_PREVENTED.
3. Concurrent independent executes (two ids, same resident model) -> both complete.
4. Cancel while queued -> refunded, no charge.
5. Model switching under load with thermal sampling (Qwen->Gemma->Qwen).
6. verify-checkpoint compatibility on the throwaway generative state.
(Mid-generation cancel/kill with partial preservation: covered by
harness/selftest_generative.py 21/21; evidence chain/tamper likewise.)
Usage: python3 harness/selftest_operational_s1.py [--state DIR]
Output: PASS/FAIL lines; exit 0 iff all pass.
"""
import json, shutil, subprocess, sys, time, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
STATE = Path(sys.argv[sys.argv.index("--state") + 1]) if "--state" in sys.argv else Path("/tmp/et02s1-m5-state")
RESULTS = []
QWEN, GEMMA = "qwen3-4b-instruct-2507-q4km", "gemma-4-12b-it-qat-q4_0"

def jrun(*args, timeout=900):
    r = subprocess.run([sys.executable, str(HERE / "harness.py")] + list(args),
                       capture_output=True, text=True, timeout=timeout)
    out = r.stdout.strip()
    if not out: return r.returncode, {}
    try: return r.returncode, json.loads(out)
    except Exception:
        try: return r.returncode, json.loads(out.splitlines()[-1])
        except Exception: return r.returncode, {"raw": r.stdout[-300:], "err": r.stderr[-300:]}

def check(name, cond, detail=""):
    RESULTS.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + ((" :: " + str(detail)[:240]) if detail else ""), flush=True)

def submit(key, model, inp, cfg):
    req = {"op": "submit_experiment", "idempotency_key": key, "kind": "complete",
           "model_id": model, "input": inp, "config": cfg}
    p = Path("/tmp/et02s1-m5-req.json"); p.write_text(json.dumps(req))
    return jrun("submit", "--state", str(STATE), "--file", str(p))

def temp_c():
    try:
        out = subprocess.run(["nvidia-smi", "--query-gpu=temperature.gpu,memory.used",
                              "--format=csv,noheader,nounits"], capture_output=True, text=True, timeout=10)
        t, m = out.stdout.strip().split(","); return int(t), int(m)
    except Exception:
        return None, None

def wait_processing(port_model, timeout_s=180):
    wf = STATE / "worker.json"
    end = time.time() + timeout_s
    while time.time() < end:
        wi = json.loads(wf.read_text()) if wf.exists() else {}
        if wi.get("model_id") == port_model and wi.get("port"):
            try:
                with urllib.request.urlopen("http://127.0.0.1:%d/slots" % wi["port"], timeout=2) as r:
                    if any(s.get("is_processing") for s in json.loads(r.read())):
                        return wi
            except Exception: pass
        time.sleep(0.25)
    return None

def main():
    if STATE.exists(): shutil.rmtree(STATE)
    rc, o = jrun("init-round", "--state", str(STATE), "--round", "et02s1-m5",
                 "--max-submissions", "40", "--max-generations", "120")
    check("init", rc == 0 and o.get("ok"), o)

    # --- 1. coordinator kill mid-generation -> restart reconciliation ---
    rc, s = submit("m5-restart-kill", GEMMA, "Explain in great detail how photosynthesis works, step by step.",
                   {"temperature": 0.7, "max_tokens": 512, "top_p": 1.0, "seed": 1})
    check("restart-trial submitted", rc == 0 and s.get("accepted"), s)
    eid = s["experiment_id"]
    proc = subprocess.Popen([sys.executable, str(HERE / "harness.py"), "execute",
                             "--state", str(STATE), "--id", str(eid)],
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    wi = wait_processing(GEMMA)
    check("generation active before coordinator kill", wi is not None, wi)
    t_before, m_before = temp_c()
    print(f"INFO thermal during generation: {t_before}C VRAM {m_before}MiB", flush=True)
    proc.kill()  # SIGKILL the harness execute (coordinator) process only
    proc.wait(timeout=30)
    print("INFO heartbeat stale window: waiting 17s for reconcile threshold (15s)", flush=True)
    time.sleep(17)
    rc, st = jrun("status", "--state", str(STATE))
    rc2, hist = jrun("history", "--state", str(STATE))
    mine = [x for x in hist if x["id"] == eid][0]
    check("restart reconcile -> interrupted, charge retained",
          mine["status"] == "interrupted" and st.get("used", {}).get("generations", 0) >= 1,
          (mine, st.get("used"), st.get("reconciled_interrupted")))
    rc3, ow = jrun("worker-stop", "--state", str(STATE))
    check("orphaned owned worker stopped cleanly", rc3 == 0, ow)

    # --- 2. concurrent duplicate submissions ---
    req = {"op": "submit_experiment", "idempotency_key": "m5-dup-race", "kind": "complete",
           "model_id": QWEN, "input": "What is 2+2? Reply with only the number.",
           "config": {"temperature": 0, "max_tokens": 16, "top_p": 1.0, "seed": 1}}
    Path("/tmp/et02s1-m5-req.json").write_text(json.dumps(req))
    procs = [subprocess.Popen([sys.executable, str(HERE / "harness.py"), "submit", "--state", str(STATE),
                               "--file", "/tmp/et02s1-m5-req.json"], stdout=subprocess.PIPE, text=True)
             for _ in range(2)]
    outs = [json.loads(p.communicate(timeout=120)[0].strip().splitlines()[-1]) for p in procs]
    acc = [o for o in outs if o.get("accepted")]; dups = [o for o in outs if o.get("duplicate")]
    check("concurrent duplicate: exactly one accepted", len(acc) == 1 and len(dups) == 1, outs)
    rc, _ = jrun("execute", "--state", str(STATE), "--id", str(acc[0]["experiment_id"]))

    # --- 3. concurrent independent executes ---
    ids = []
    for i in range(2):
        rc, s = submit(f"m5-conc-{i}", QWEN, f"What is {i+2}+{i+3}? Reply with only the number.",
                       {"temperature": 0, "max_tokens": 16, "top_p": 1.0, "seed": 1})
        ids.append(s["experiment_id"])
    procs = [subprocess.Popen([sys.executable, str(HERE / "harness.py"), "execute", "--state", str(STATE),
                               "--id", str(e)], stdout=subprocess.PIPE, text=True) for e in ids]
    outs = [json.loads(p.communicate(timeout=300)[0].strip().splitlines()[-1]) for p in procs]
    rc, hist = jrun("history", "--state", str(STATE))
    both = all([x for x in hist if x["id"] == e][0]["status"] == "completed" for e in ids)
    check("concurrent independent executes both complete", both, outs)

    # --- 4. cancel while queued -> refund ---
    rc, s = submit("m5-cancel-queued", QWEN, "Say hello.", {"temperature": 0, "max_tokens": 16})
    _, st_before = jrun("status", "--state", str(STATE))
    rc, oc = jrun("cancel", "--state", str(STATE), "--id", str(s["experiment_id"]))
    _, st_after = jrun("status", "--state", str(STATE))
    check("cancel queued refunded",
          oc.get("refunded") is True
          and st_after["used"]["submissions"] == st_before["used"]["submissions"] - 1
          and st_after["used"]["generations"] == st_before["used"]["generations"] - 1,
          (oc, st_before["used"], st_after["used"]))

    # --- 5. model switching under load + thermal sampling ---
    temps = []
    for i, mdl in enumerate([GEMMA, QWEN]):
        rc, s = submit(f"m5-switch-{i}", mdl, "What is 6*7? Reply with only the number.",
                       {"temperature": 0, "max_tokens": 32, "top_p": 1.0, "seed": 1,
                        **({"enable_thinking": False} if mdl == GEMMA else {})})
        rc, oe = jrun("execute", "--state", str(STATE), "--id", str(s["experiment_id"]))
        t, m = temp_c(); temps.append(t)
        check(f"switch execute {mdl.split('-')[0]} ok", oe.get("status") == "completed", (oe, t, m))
    check("thermal stayed below warn (80C) under generative load",
          all(t is not None and t < 80 for t in temps), temps)

    # --- 6. checkpoint compat + chain on generative state ---
    rc, ov = jrun("verify-chain", "--state", str(STATE))
    check("generative state chain valid", rc == 0 and ov.get("ok"), ov)
    rc, ocp = jrun("verify-checkpoint", "--state", str(STATE), timeout=600)
    check("verify-checkpoint compatible (all fingerprints)", rc == 0 and ocp.get("compatible"), ocp)

    jrun("worker-stop", "--state", str(STATE))
    n = len(RESULTS); passed = sum(RESULTS)
    print(f"RESULT {'PASS' if passed == n else 'FAIL'} {passed}/{n}")
    return 0 if passed == n else 1

if __name__ == "__main__":
    sys.exit(main())
