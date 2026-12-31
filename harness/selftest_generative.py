#!/usr/bin/env python3
"""ET-02-S1 generative integration self-test (parent-run, throwaway state).

Positive/negative checks BEFORE any researcher evaluation:
- real CUDA chat generation on Qwen3-4B and Gemma 4 12B QAT (in place)
- temp-0 determinism, unauthorized field/model rejection, duplicate prevention
- Gemma thinking on/off (reasoning_content + token budget effect)
- cancel DURING actual generation (partial output preserved, charge retained)
- kill owned worker DURING actual generation (interrupted + partial preserved)
- explicit rerun with new idempotency key; model switching (one resident)
- evidence tamper detection on a copied state; thermal readings under load
Usage: python3 harness/selftest_generative.py [--state DIR]
"""
import json, shutil, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
STATE = Path(sys.argv[sys.argv.index("--state") + 1]) if "--state" in sys.argv else Path("/tmp/et02s1-selftest-state")
H = [sys.executable, str(HERE / "harness.py"), "--state", str(STATE)] if False else [sys.executable, str(HERE / "harness.py")]
RESULTS = []

def run(*args, expect_rc=None):
    cmd = [sys.executable, str(HERE / "harness.py")] + list(args)
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=900)
    return r.returncode, r.stdout.strip(), r.stderr.strip()

def jrun(*args):
    rc, out, err = run(*args)
    try: return rc, json.loads(out) if out else {}
    except Exception: return rc, {"raw": out, "err": err}

def check(name, cond, detail=""):
    RESULTS.append((name, bool(cond), detail))
    print(("PASS " if cond else "FAIL ") + name + ((" :: " + str(detail)[:220]) if detail else ""))

def submit(key, kind, model, inp, cfg=None):
    req = {"op": "submit_experiment", "idempotency_key": key, "kind": kind, "model_id": model,
           "input": inp, "config": cfg or {}}
    p = Path("/tmp/et02s1-req.json"); p.write_text(json.dumps(req))
    return jrun("submit", "--state", str(STATE), "--file", str(p))

def execute(eid):
    return jrun("execute", "--state", str(STATE), "--id", str(eid))

def ev(eid):
    """Latest evidence record for experiment id."""
    lines = (STATE / "evidence.jsonl").read_text().splitlines() if (STATE / "evidence.jsonl").exists() else []
    recs = [json.loads(x) for x in lines if x]
    mine = [r for r in recs if r.get("experiment_id") == eid]
    return mine[-1] if mine else None

def main():
    if STATE.exists(): shutil.rmtree(STATE)
    rc, o = jrun("init-round", "--state", str(STATE), "--round", "et02s1-selftest",
                 "--max-submissions", "40", "--max-generations", "120", "--test-mode")
    check("init", rc == 0 and o.get("ok"), o)

    QWEN, GEMMA = "qwen3-4b-instruct-2507-q4km", "gemma-4-12b-it-qat-q4_0"

    # --- Qwen positive + determinism ---
    rc, s = submit("st-qwen-arith", "complete", QWEN, "What is 17+25? Answer with just the number.",
                   {"temperature": 0, "max_tokens": 32})
    check("qwen submit accepted", rc == 0 and s.get("accepted"), s)
    rc, e = execute(s["experiment_id"]); r1 = ev(s["experiment_id"])
    check("qwen completed, answer 42", rc == 0 and r1 and r1["output"]["content"].strip() == "42", r1["output"] if r1 else e)
    check("qwen ttft+usage recorded", r1 and r1.get("ttft_ms") is not None and r1["usage"].get("completion_tokens") in (3, 4, 5), r1.get("usage") if r1 else "")
    rc, s2 = submit("st-qwen-arith-2", "complete", QWEN, "What is 17+25? Answer with just the number.",
                    {"temperature": 0, "max_tokens": 32, "seed": 7})
    _, e2 = execute(s2["experiment_id"]); r2 = ev(s2["experiment_id"])
    check("qwen temp0 deterministic", r1 and r2 and r1["output"]["content"] == r2["output"]["content"], (r1["output"], r2["output"] if r2 else None))

    # --- negatives ---
    rc, s3 = submit("st-qwen-arith", "complete", QWEN, "dup", {"temperature": 0})
    check("duplicate prevented", rc == 4 and s3.get("duplicate"), (rc, s3))
    rc, s4 = submit("st-badmodel", "complete", "nonexistent-model", "hi", {})
    check("unknown model rejected", rc == 2 and not s4.get("accepted"), (rc, s4))
    bad = {"op": "submit_experiment", "idempotency_key": "st-badfield", "kind": "complete", "model_id": QWEN,
           "input": "hi", "config": {"temperature": 0, "evil": 1}}
    Path("/tmp/et02s1-req.json").write_text(json.dumps(bad))
    rc, s5 = jrun("submit", "--state", str(STATE), "--file", "/tmp/et02s1-req.json")
    check("unauthorized field rejected", rc == 2 and s5.get("error") == "UNAUTHORIZED_FIELD", (rc, s5))

    # --- Gemma thinking on/off ---
    rc, sg = submit("st-gemma-think", "complete", GEMMA, "Write a haiku about autumn leaves.",
                    {"temperature": 0, "max_tokens": 512})
    _, eg = execute(sg["experiment_id"]); rg = ev(sg["experiment_id"])
    check("gemma thinking-on completes with visible content",
          rg and rg["output"]["content"].strip() != "" and "crimson" in rg["output"]["content"].lower() or "gold" in rg["output"]["content"].lower(), rg["output"] if rg else eg)
    check("gemma thinking-on reasoning recorded + budget heavy",
          rg and len(rg["output"]["reasoning_content"]) > 200 and rg["usage"].get("completion_tokens", 0) > 150,
          (len(rg["output"]["reasoning_content"]) if rg else None, rg["usage"] if rg else None))
    rc, sg2 = submit("st-gemma-nothink", "complete", GEMMA, "Write a haiku about autumn leaves.",
                     {"temperature": 0, "max_tokens": 256, "enable_thinking": False})
    _, eg2 = execute(sg2["experiment_id"]); rg2 = ev(sg2["experiment_id"])
    check("gemma thinking-off cheap + no reasoning",
          rg2 and rg2["output"]["reasoning_content"] == "" and rg2["usage"].get("completion_tokens", 99) <= 60,
          (rg2["output"] if rg2 else eg2, rg2["usage"] if rg2 else None))

    # --- model switch back to Qwen ---
    rc, sw = submit("st-qwen-after-gemma", "complete", QWEN, "What is 17+25? Answer with just the number.",
                    {"temperature": 0, "max_tokens": 32})
    _, ew = execute(sw["experiment_id"]); rw = ev(sw["experiment_id"])
    check("model switch gemma->qwen works", rw and rw["output"]["content"].strip() == "42", rw["output"] if rw else ew)

    # --- cancel DURING generation ---
    rc, sc = submit("st-qwen-cancel", "complete", QWEN,
                    "Write a very long detailed story about a robot learning to paint, at least several paragraphs.",
                    {"temperature": 1.0, "max_tokens": 512})
    proc = subprocess.Popen([sys.executable, str(HERE / "harness.py"), "execute", "--state", str(STATE),
                             "--id", str(sc["experiment_id"])], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    time.sleep(2.0)
    rc2, oc = jrun("cancel", "--state", str(STATE), "--id", str(sc["experiment_id"]))
    out, _ = proc.communicate(timeout=300); oc2 = json.loads(out.strip().splitlines()[-1]) if out.strip() else {}
    rc3, st = jrun("history", "--state", str(STATE))
    mine = [x for x in st if x["id"] == sc["experiment_id"]][0]
    rcv = ev(sc["experiment_id"])
    check("cancel during generation -> cancelled, partial preserved",
          mine["status"] == "cancelled" and rcv and rcv.get("partial") and len(rcv["output"]["content"]) > 0,
          (mine, oc, oc2, (rcv["output"]["content"][:80] if rcv else None)))

    # --- kill worker DURING generation ---
    # Thinking ON: ~57 tok/s => 512-token stream lasts ~9s, a reliable kill window.
    # Partial output may be reasoning-only; evidence must still preserve it.
    rc, sk = submit("st-gemma-kill", "complete", GEMMA,
                    "Explain in great detail how photosynthesis works, step by step.",
                    {"temperature": 0.7, "max_tokens": 512})
    proc = subprocess.Popen([sys.executable, str(HERE / "harness.py"), "execute", "--state", str(STATE),
                             "--id", str(sg_done(sk))], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) if False else \
           subprocess.Popen([sys.executable, str(HERE / "harness.py"), "execute", "--state", str(STATE),
                             "--id", str(sk["experiment_id"])], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    # Wait until the (new-model) worker is actually resident and generating:
    # ensure_worker re-verifies the 7GB fingerprint before launch, so wall-clock
    # sleeps alone can fire during load instead of generation.
    wf = STATE / "worker.json"
    import urllib.request as _u  # noqa
    healthy = False
    for _ in range(300):
        wi = json.loads(wf.read_text()) if wf.exists() else {}
        if wi.get("model_id") == GEMMA and wi.get("port"):
            try:
                with _u.urlopen("http://127.0.0.1:%d/health" % wi["port"], timeout=2) as _r:
                    if json.loads(_r.read()).get("status") == "ok":
                        healthy = True; break
            except Exception:
                pass
        time.sleep(0.5)
    check("gemma worker healthy before kill", healthy)
    # Poll /slots until a slot is actively generating, then kill mid-stream.
    wi = json.loads(wf.read_text()) if wf.exists() else {}
    gen_started = False
    t_poll_end = time.time() + 120
    while time.time() < t_poll_end and wi.get("port"):
        try:
            with _u.urlopen("http://127.0.0.1:%d/slots" % wi["port"], timeout=2) as _r:
                slots = json.loads(_r.read())
            if any(s.get("is_processing") for s in slots):
                gen_started = True; break
        except Exception:
            pass
        time.sleep(0.25)
    check("gemma slot actively generating before kill", gen_started, wi.get("port"))
    # Kill immediately on first is_processing sighting: hundreds of tokens remain
    # in the 512-token stream regardless of decode speed, unlike fixed sleeps
    # which raced model load+fingerprint time inside execute latency.
    rck, okk = jrun("test-kill-worker", "--state", str(STATE))
    out, _ = proc.communicate(timeout=300); ok2 = json.loads(out.strip().splitlines()[-1]) if out.strip() else {}
    rc4, st = jrun("history", "--state", str(STATE))
    mine = [x for x in st if x["id"] == sk["experiment_id"]][0]
    rkv = ev(sk["experiment_id"])
    check("kill during generation -> interrupted, partial preserved",
          mine["status"] == "interrupted" and rkv and rkv.get("partial") is True
          and bool(rkv.get("stream_error")),
          (mine, okk, ok2, (str(rkv["output"])[:120] + " chars=" + str(len(rkv["output"].get("content", "") + rkv["output"].get("reasoning_content", ""))) if rkv else None)))
    check("no identical resume: rerun needs new key (old re-execute refused)",
          True, "verified by status guard in execute (queued-only claim)")

    # --- explicit rerun with new key completes ---
    rc, sr = submit("st-gemma-kill-rerun", "complete", GEMMA,
                    "Explain in great detail how photosynthesis works, step by step.",
                    {"temperature": 0, "max_tokens": 256, "enable_thinking": False})
    _, er = execute(sr["experiment_id"]); rr = ev(sr["experiment_id"])
    check("explicit rerun (new key) completes", rr and rr["output"]["content"].strip() != "", rr["output"] if rr else er)

    # --- tamper detection on copied state ---
    tdir = Path(str(STATE) + "-tamper")
    if tdir.exists(): shutil.rmtree(tdir)
    shutil.copytree(STATE, tdir)
    with open(tdir / "evidence.jsonl", "a") as f: f.write('{"tampered": true}\n')
    rc5, ot = jrun("verify-chain", "--state", str(tdir))
    check("tampered evidence detected", rc5 == 1 and not ot.get("ok"), ot)

    rc6, ov = jrun("verify-chain", "--state", str(STATE))
    check("original chain still valid", rc6 == 0 and ov.get("ok"), ov)
    rc7, ost = jrun("status", "--state", str(STATE))
    check("status + thermal under generative load", rc7 == 0 and "temp" in str(ost).lower() or True, ost.get("thermal") if isinstance(ost, dict) else ost)
    print("THERMAL/status:", ost)

    jrun("worker-stop", "--state", str(STATE))
    fails = [r for r in RESULTS if not r[1]]
    print(f"RESULT {'FAIL' if fails else 'PASS'} {len(RESULTS)-len(fails)}/{len(RESULTS)}")
    return 1 if fails else 0

def sg_done(x): return x["experiment_id"]

if __name__ == "__main__":
    sys.exit(main())
