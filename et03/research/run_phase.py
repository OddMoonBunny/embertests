#!/usr/bin/env python3
"""ET-03 researcher runner: executes scenarios through the HARNESS ONLY.
Usage: python3 run_phase.py <STATE> <RUN_LOG.md> <phase A|B|REP|THINK> [model]
- A/B: all scenarios of phase x given model (or both models: qwen batch, then gemma batch)
- REP: C1 replicates x2 extra per model (temp0 identical config to Phase B C1)
- THINK: Gemma thinking-on C1+C2 probes
Appends every harness call (command, exit code, stdout) to RUN_LOG.
Idempotency keys: et03-<id>-<modelshort>-<tag>; never reuses a key.
"""
import json, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
HARNESS = HERE.parents[1] / "harness" / "harness.py"
SCEN = {s["id"]: s for s in json.loads((HERE / "scenarios.json").read_text())}
STATE, LOG, PHASE = sys.argv[1], Path(sys.argv[2]), sys.argv[3]
MODELS = {"qwen": "qwen3-4b-instruct-2507-q4km", "gemma": "gemma-4-12b-it-qat-q4_0"}

def log(cmd, rc, out):
    with open(LOG, "a") as f:
        f.write(f"\n### {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} {' '.join(cmd)}\n- Exit code: {rc}\n- Stdout: `{out.strip()[:600]}`\n")

def run(*args):
    cmd = [sys.executable, str(HARNESS)] + list(args)
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=900)
    return r.returncode, r.stdout.strip()

def one(sid, mshort, tag, extra_cfg=None):
    s = SCEN[sid]; model = MODELS[mshort]
    cfg = {"temperature": 0, "top_p": 1.0, "max_tokens": s["max_tokens"], "seed": 11}
    if mshort == "gemma": cfg["enable_thinking"] = False
    if extra_cfg: cfg.update(extra_cfg)
    key = f"et03-{sid.lower()}-{mshort}-{tag}"
    req = {"op": "submit_experiment", "idempotency_key": key, "kind": "complete",
           "model_id": model, "input": s["prompt"], "config": cfg}
    rp = HERE / f"req-{key}.json"; rp.write_text(json.dumps(req))
    cmd = ["submit", "--state", STATE, "--file", str(rp)]
    rc, out = run(*cmd); log(cmd, rc, out)
    resp = json.loads(out)
    if not resp.get("accepted"):
        print(f"{sid} {mshort} {tag}: SUBMIT REJECTED {resp}"); return
    eid = resp["experiment_id"]
    cmd = ["execute", "--state", STATE, "--id", str(eid)]
    rc, out = run(*cmd); log(cmd, rc, out)
    print(f"{sid} {mshort} {tag}: eid={eid} -> {out[:220]}", flush=True)

def main():
    only = sys.argv[4] if len(sys.argv) > 4 else None
    batches = []
    if PHASE in ("A", "B"):
        ids = [k for k in sorted(SCEN) if SCEN[k]["phase"] == PHASE]
        for ms in (["qwen", "gemma"] if not only else [only]):
            batches.append((ms, [(i, "p" + PHASE.lower()) for i in ids], None))
    elif PHASE == "REP":
        for ms in (["qwen", "gemma"] if not only else [only]):
            batches.append((ms, [("C1", "rep2"), ("C1", "rep3")], None))
    elif PHASE == "THINK":
        batches.append(("gemma", [("C1", "thinkon"), ("C2", "thinkon")], {"enable_thinking": True}))
    for ms, items, extra in batches:
        for sid, tag in items:
            one(sid, ms, tag, extra)
    rc, out = run("status", "--state", STATE); log(["status"], rc, out)
    print(out)

if __name__ == "__main__":
    main()
