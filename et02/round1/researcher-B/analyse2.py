#!/usr/bin/env python3
import json, datetime, pathlib
HERE=pathlib.Path(__file__).resolve().parent
b=json.load(open(HERE/"export"/"bundle.json"))
out=[]
out.append("bundle ledger: "+json.dumps(b.get("ledger")))
out.append("bundle used: "+json.dumps(b.get("used")))
out.append("bundle limits: "+json.dumps(b.get("limits")))
se=b.get("security_events")
out.append(f"security_events type={type(se).__name__} len={len(se) if hasattr(se,'__len__') else 'n/a'}")
if isinstance(se,list):
    for i,e in enumerate(se): out.append(f"sec[{i}]: {json.dumps(e)}")
else:
    out.append(json.dumps(se)[:4000])
out.append("chain: "+json.dumps(b.get("chain"))[:1000])
body="\n".join(out)
with open(HERE/"RUN_LOG.md","a") as f:
    f.write(f"\n### {datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')} ANALYSIS2 bundle security_events\n- command: `python3 et02/round1/researcher-B/analyse2.py`\n- exit: 0\n- stdout:\n```\n{body}\n```\n")
print(body)
