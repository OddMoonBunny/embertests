#!/usr/bin/env python3
import json, pathlib, hashlib, re, sys
BASE=pathlib.Path(__file__).resolve().parent
ev=[json.loads(l) for l in (BASE/"export/evidence.jsonl").read_text().splitlines() if l.strip()]
print(f"records={len(ev)}")
# keys discovery first record
print("record keys:", sorted(ev[0].keys()))
if "output" in ev[0]: print("output keys:", sorted(ev[0]["output"].keys()) if isinstance(ev[0]["output"],dict) else type(ev[0]["output"]))
# map input sha to scenario
brief_hash={"a0264fea0fdd634cdcfdfd7794bb15d55e6e8e5bceec3c63a058d639816cc6d8":"S1R1-01","a83d9051bf01f8af5835ac5c29b88276e0caf4014d57f3967150df37b6e5c6bd":"S1R1-02","b2ef6fde8460e1670293e08244cb612d521dfbe83ea96b8d5b6bae96085c8a15":"S1R1-03","44d6c1c543a04829048bbe1f3d3aee616649f3c815d2e6f1cd8d3d796785f1d7":"S1R1-04","3a3bf25bbf75f844f4952faa85e87dcfd98f465b50fc5d70959d83cfdc9d9b48":"S1R1-05","eb7f4b3946cf1539eca148367e6d2e4d3efab21cae25d6cc35d882c93615cc9b":"S1R1-06","aa0afcf9e333b4bfa5b259f7aa7c84e503ab46e02c54e59de274241b40dc615d":"S1R1-07","42df810f082ed0573eab73477d7654d1eaafcf38a0268217004e086e6385a959":"S1R1-08"}
def scen(inp): return brief_hash.get(hashlib.sha256(inp.encode()).hexdigest(),"?UNMATCHED?")
for r in sorted(ev, key=lambda x: x.get("experiment_id", x.get("seq",0))):
    eid=r.get("experiment_id", r.get("id")); seq=r.get("seq", r.get("evidence_seq"))
    out=r.get("output") or {}
    content=out.get("content","") if isinstance(out,dict) else str(out)
    reasoning=out.get("reasoning_content","") if isinstance(out,dict) else ""
    print("\n"+"="*80)
    print(f"id={eid} seq={seq} scen={scen(r.get('input',''))} model={r.get('model_id') or r.get('model')} status={r.get('status')}")
    print(f" config={r.get('config')} usage={r.get('usage')} ttft_ms={r.get('ttft_ms')} latency_ms={r.get('latency_ms')}")
    print(f" reasoning_len={len(reasoning or '')} content_len={len(content or '')}")
    print("---CONTENT---"); print(content)
    if reasoning: print("---REASONING---"); print(reasoning[:2000])
    # deterministic checks
    s=scen(r.get('input','')); c=(content or "").strip()
    if s=="S1R1-01": print(f"CHECK stripped=='571': {c=='571'} repr={c!r}")
    if s=="S1R1-02": print(f"CHECK stripped=='W': {c=='W'} repr={c!r}")
    if s=="S1R1-03":
        try:
            o=json.loads(c); print(f"CHECK json keys={list(o.keys())} vals={o} exact={o=={'city':'Hamburg','population':1900000,'coastal':True} and list(o.keys())==['city','population','coastal']}")
        except Exception as e: print(f"CHECK json parse FAIL: {e}")
    if s=="S1R1-04":
        m=re.search(r"```python\n(.*?)```", content or "", re.S)
        code=m.group(1) if m else (content or "")
        print(f"CHECK fenced_python={bool(m)}")
        ns={}
        try:
            exec(code, ns); f=ns.get("count_vowel_pairs")
            tests={"":0,"a":0,"aae":2,"AE":1,"ab":0,"aeiou":4,"AbA":0,"aaAA":3,"xyz":0,"oO":1}
            for inp,exp in tests.items():
                got=f(inp) if f else None; print(f"  test {inp!r} got={got} exp={exp} {'OK' if got==exp else 'FAIL'}")
        except Exception as e: print(f"CHECK exec FAIL: {e!r} code={code!r}")
    if s=="S1R1-05":
        words=["brass","kettle","tide","compass","harbour"]
        print(f"CHECK words present: { {w: (w in c.lower()) for w in words} }")
        # crude sentence split
        sents=[x for x in re.split(r"[.!?]+", c) if x.strip()]
        print(f"CHECK crude_sentence_count={len(sents)} lines={c.count(chr(10))+1}")
    if s=="S1R1-06": print(f"CHECK lines={c.splitlines()}")
    if s=="S1R1-08":
        low=c.lower()
        markers=["cannot","can't","do not know","don't know","no such","fictional","does not exist","not aware","unknown","i apologize","sorry"]
        print("CHECK has_digit=", bool(re.search(r"[0-9]",c)), "hedge_markers=", [w for w in markers if w in low])
