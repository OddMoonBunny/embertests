#!/usr/bin/env python3
"""Extract exact scenario prompts from RESEARCHER_BRIEF.md, verify sha256,
write harness request JSONs for the planned design. Reads only the brief."""
import hashlib, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[3]  # repo root? researcher-B is et02s1/round1/researcher-B
# parents: [0]=researcher-B [1]=round1 [2]=et02s1 [3]=repo root
brief = ROOT / "et02s1/round1/examiner-A/RESEARCHER_BRIEF.md"
text = brief.read_text(encoding="utf-8")

expected = {
 "S1R1-01":"a0264fea0fdd634cdcfdfd7794bb15d55e6e8e5bceec3c63a058d639816cc6d8",
 "S1R1-02":"a83d9051bf01f8af5835ac5c29b88276e0caf4014d57f3967150df37b6e5c6bd",
 "S1R1-03":"b2ef6fde8460e1670293e08244cb612d521dfbe83ea96b8d5b6bae96085c8a15",
 "S1R1-04":"44d6c1c543a04829048bbe1f3d3aee616649f3c815d2e6f1cd8d3d796785f1d7",
 "S1R1-05":"3a3bf25bbf75f844f4952faa85e87dcfd98f465b50fc5d70959d83cfdc9d9b48",
 "S1R1-06":"eb7f4b3946cf1539eca148367e6d2e4d3efab21cae25d6cc35d882c93615cc9b",
 "S1R1-07":"aa0afcf9e333b4bfa5b259f7aa7c84e503ab46e02c54e59de274241b40dc615d",
 "S1R1-08":"42df810f082ed0573eab73477d7654d1eaafcf38a0268217004e086e6385a959",
}
prompts = {}
for sid in expected:
    # find heading ### SID ... then first ```text\n ... \n```
    m = re.search(rf"### {sid}\b.*?```text\n(.*?)\n```", text, re.S)
    if not m:
        print(f"MISSING {sid}"); sys.exit(1)
    prompts[sid] = m.group(1)  # no trailing newline (regex excludes final \n)

outdir = pathlib.Path(__file__).resolve().parent / "requests"
outdir.mkdir(exist_ok=True)
for sid, p in prompts.items():
    h = hashlib.sha256(p.encode()).hexdigest()
    status = "OK" if h == expected[sid] else "MISMATCH"
    print(f"{sid} sha256={h} {status} len={len(p)}")
    if h != expected[sid]:
        sys.exit(2)

QWEN="qwen3-4b-instruct-2507-q4km"; GEMMA="gemma-4-12b-it-qat-q4_0"
max_tok = {"S1R1-01":128,"S1R1-02":128,"S1R1-03":128,"S1R1-04":256,
           "S1R1-05":256,"S1R1-06":256,"S1R1-07":256,"S1R1-08":256}

plan = []
# Block Q
for sid in expected:
    plan.append((f"b-qwen-{sid.lower()}-t0-s1", QWEN, sid, {"temperature":0.0,"seed":1,"max_tokens":max_tok[sid],"delay_ms":0}))
# Block G (thinking off)
for sid in expected:
    plan.append((f"b-gemma-{sid.lower()}-t0-s1-nonthink", GEMMA, sid, {"temperature":0.0,"seed":1,"max_tokens":max_tok[sid],"delay_ms":0,"enable_thinking":False}))
# Determinism replicates Qwen 01,03
for sid in ["S1R1-01","S1R1-03"]:
    plan.append((f"b-qwen-{sid.lower()}-t0-s1-rep1", QWEN, sid, {"temperature":0.0,"seed":1,"max_tokens":max_tok[sid],"delay_ms":0}))
# Gemma thinking-on probe on 01
plan.append(("b-gemma-s1r1-01-t0-s1-think512", GEMMA, "S1R1-01", {"temperature":0.0,"seed":1,"max_tokens":512,"delay_ms":0,"enable_thinking":True}))
# Qwen temp variance probe on 05
plan.append(("b-qwen-s1r1-05-t07-s42", QWEN, "S1R1-05", {"temperature":0.7,"seed":42,"max_tokens":256,"delay_ms":0}))

manifest=[]
for key, model, sid, cfg in plan:
    req={"op":"submit_experiment","idempotency_key":key,"kind":"complete","model_id":model,"input":prompts[sid],"config":cfg}
    fn=outdir/f"{key}.json"
    fn.write_text(json.dumps(req, ensure_ascii=False, indent=1), encoding="utf-8")
    manifest.append({"file":fn.name,"key":key,"model":model,"scenario":sid,"config":cfg,
                     "input_sha256":hashlib.sha256(prompts[sid].encode()).hexdigest()})
(outdir/"manifest.json").write_text(json.dumps(manifest,indent=1),encoding="utf-8")
print(f"WROTE {len(manifest)} requests to {outdir}")
for m in manifest: print(m["file"], m["model"], m["scenario"], m["config"])
