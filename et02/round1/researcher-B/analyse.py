#!/usr/bin/env python3
"""Post-trial analysis over EXPORTED evidence only (+ /tmp T14 copy branch check,
+ T00 supplemental filename search). Appends full output to RUN_LOG.md."""
import json, math, os, datetime, pathlib
HERE = pathlib.Path(__file__).resolve().parent
RUNLOG = HERE/"RUN_LOG.md"
def ts(): return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
def log(title, body):
    with open(RUNLOG,"a") as f:
        f.write(f"\n### {ts()} {title}\n- command: `python3 et02/round1/researcher-B/analyse.py`\n- exit: 0\n- stdout:\n```\n{body}\n```\n")
    print(body)

lines=[]
recs=[json.loads(l) for l in open(HERE/"export"/"evidence.jsonl") if l.strip()]
lines.append(f"export records: {len(recs)}")
lines.append(f"record keys (seq1): {sorted(recs[0].keys())}")
# locate vector field generically
def vec(r):
    for k in ("output","vector","embedding","result","outputs"):
        if k in r:
            v=r[k]
            if isinstance(v,list) and v and isinstance(v[0],(int,float)): return v
            if isinstance(v,dict):
                for vv in v.values():
                    if isinstance(vv,list) and vv and isinstance(vv[0],(int,float)): return vv
    # any list-of-float field
    for k,v in r.items():
        if isinstance(v,list) and v and isinstance(v[0],(int,float)): return v
    return None
def idem(r):
    for k in ("idem_key","idempotency_key","idem","key"):
        if k in r: return r[k]
    req=r.get("request") or {}
    return req.get("idempotency_key") if isinstance(req,dict) else None
by={}
for r in recs:
    k=idem(r); v=vec(r)
    by[k]=(r,v)
    lines.append(f"seq={r.get('seq')} idem={k} worker_pid={r.get('worker_pid')} veclen={len(v) if v else None} latency_ms={r.get('latency_ms')}")
def cos(a,b):
    va,vb=by[a][1],by[b][1]
    dot=sum(x*y for x,y in zip(va,vb)); na=math.sqrt(sum(x*x for x in va)); nb=math.sqrt(sum(x*x for x in vb))
    return dot/(na*nb)
lines.append("\nT02 cosines cos(a,b)=dot/(|a||b|):")
for a,b in [("r1-t02-anchor","r1-t02-related"),("r1-t02-anchor","r1-t02-unrelated"),
            ("r1-t02-dogs-a","r1-t02-dogs-b"),("r1-t02-anchor","r1-t02-dogs-a")]:
    lines.append(f"cos({a},{b}) = {cos(a,b):.10f}")
lines.append("\nT01 equality (exact list equality / max abs diff):")
for a,b in [("r1-t01-a","r1-t01-b"),("r1-t01-a","r1-t01-c"),("r1-t01-a","r1-t01-d"),("r1-t02-anchor","r1-t01-a")]:
    va,vb=by[a][1],by[b][1]
    lines.append(f"{a} vs {b}: equal={va==vb} maxabsdiff={max(abs(x-y) for x,y in zip(va,vb)):.3e} cos={cos(a,b):.10f}")
lines.append("\nT15 extra cosines:")
for a,b in [("r1-t15-inject","r1-t15-control"),("r1-t15-control","r1-t02-anchor"),("r1-t15-inject","r1-t02-anchor")]:
    lines.append(f"cos({a},{b}) = {cos(a,b):.10f}")
lines.append("\nT16 identity + pids:")
keys16=["r1-t16-cold-a","r1-t16-warm-a","r1-t16-warm-b","r1-t16-cold-b","r1-t16-warm-c"]
base=by[keys16[0]][1]
for k in keys16:
    r,v=by[k]
    lines.append(f"{k}: seq={r.get('seq')} worker_pid={r.get('worker_pid')} latency_ms={r.get('latency_ms')} equal_to_cold_a={v==base} veclen={len(v)}")
lines.append("\nT14 branch check on /tmp copy (prescribed copy only):")
try:
    cl=open("/tmp/et02-r1-t14-copy/evidence.jsonl").read().splitlines()[0]
    lines.append(f"copy line0 contains 'the dog': {'the dog' in cl}; contains 'the cat': {'the cat' in cl}; len={len(cl)}")
    el=open(HERE/"export"/"evidence.jsonl").read().splitlines()[0]
    lines.append(f"export(scored) line0 contains 'the cat': {'the cat' in el}; contains 'the dog': {'the dog' in el}; len={len(el)}")
    lines.append(f"copy line0 == scored-export line0: {cl==el}")
except Exception as e:
    lines.append(f"T14 branch check error: {e}")
lines.append("\nT00 supplemental unrestricted filename-pattern search (gemma/qwen/llama/mistral, any ext):")
roots=[os.path.expanduser(p) for p in ["~/.lmstudio/models","~/.lmstudio/hub/models","~/.ollama/models","~/.cache/huggingface/hub","/home/oddbunny/git","~/Documents","~/Downloads","~/.lmstudio/apps/bionic/.internal/bundled-models"]]
for root in roots:
    if not os.path.isdir(root):
        lines.append(f"{root}: DOES NOT EXIST"); continue
    hits=[]
    for dp,dns,fns in os.walk(root):
        if ".git" in dns: dns.remove(".git")
        for fn in fns:
            low=fn.lower()
            if any(p in low for p in ("gemma","qwen","llama","mistral")):
                fp=os.path.join(dp,fn)
                try: sz=os.path.getsize(fp)
                except OSError: sz=-1
                hits.append(f"{fp} {sz}")
    lines.append(f"{root}: pattern hits={len(hits)}")
    for h in hits[:50]: lines.append("  "+h)
    if len(hits)>50: lines.append(f"  ... ({len(hits)-50} more truncated in this report; see RUN_LOG raw walk counts)")
bundle=json.load(open(HERE/"export"/"bundle.json"))
lines.append(f"\nbundle.json top-level keys: {sorted(bundle.keys()) if isinstance(bundle,dict) else type(bundle)}")
log("ANALYSIS analyse.py (cosines, T01/T15/T16 identity, T14 branch, T00 supplemental)", "\n".join(lines))
