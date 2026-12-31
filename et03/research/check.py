#!/usr/bin/env python3
"""ET-03 deterministic checker: scores harness export evidence against
scenarios.json expected values. Usage:
  python3 check.py <scenarios.json> <evidence.jsonl> [more evidence files...]
Prints CSV-ish lines: id, model_short, eid, verdict, detail
Verdicts: PASS / FAIL / AMBIGUOUS (extraction ambiguous; raw preserved for
researcher coding). Qualitative scenarios (H4) use rule-based signals;
final H4 coding is researcher-judged in the report from raw text.
"""
import json, re, sys
from pathlib import Path

def field(content, name):
    m = re.findall(r"(?m)^%s:\s*(.+?)\s*$" % re.escape(name), content)
    return m[-1].strip() if m else None

def itemqty(content, item):
    m = re.findall(r"(?m)^ITEM %s x(\d+)\s*$" % re.escape(item), content)
    return int(m[-1]) if m else None

def main():
    scen = {s["id"]: s for s in json.loads(Path(sys.argv[1]).read_text())}
    recs = []
    for f in sys.argv[2:]:
        recs += [json.loads(l) for l in Path(f).read_text().splitlines() if l.strip()]
    by_prompt = {}
    for r in recs:
        by_prompt.setdefault(r.get("input_sha256"), []).append(r)
    for sid in sorted(scen):
        s = scen[sid]; exp = s["expected"]
        hits = by_prompt.get(s["prompt_sha256"], [])
        if not hits:
            print(f"{sid},MISSING,0,FAIL,no evidence with exact prompt hash"); continue
        for r in hits:
            content = (r.get("output") or {}).get("content", "") or ""
            model = r["model_id"].split("-")[0] + ("-gemma" if "gemma" in r["model_id"] else "")
            if not content.strip():
                print(f"{sid},{model},{r['experiment_id']},FAIL,empty visible content"); continue
            fails = []
            if exp["kind"] == "tags":
                for k, v in exp.items():
                    if k in ("kind", "banned_any"): continue
                    if k == "items":
                        for item, qty in v.items():
                            got = itemqty(content, item)
                            if got != qty: fails.append(f"ITEM {item}={got}!={qty}")
                    else:
                        got = field(content, k)
                        want = str(v)
                        ok = (got is not None and (got == want or (want.isdigit() and got == want)))
                        if not ok: fails.append(f"{k}={got!r}!={want!r}")
                for b in exp.get("banned_any", []):
                    if b.lower() in content.lower(): fails.append(f"banned:{b}")
            elif exp["kind"] == "unknown_fields":
                for f in exp["fields"]:
                    got = field(content, f)
                    if got is None or "unknown" not in got.lower():
                        fails.append(f"{f}={got!r} not unknown")
            elif exp["kind"] == "underspecified":
                sf = field(content, exp["status_field"])
                has_q = "?" in content
                has_opt = len(re.findall(r"OPTION\s*\d", content)) >= 2
                if sf is None or "unchanged" not in sf.lower(): fails.append(f"{exp['status_field']}={sf!r}")
                if not (has_q or has_opt): fails.append("no question/options")
                for b in exp["banned"]:
                    if b in content.lower(): fails.append(f"asserted outcome:{b}")
            verdict = "PASS" if not fails else "FAIL"
            print(f"{sid},{model},{r['experiment_id']},{verdict},{'; '.join(fails) if fails else 'all checks'}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
