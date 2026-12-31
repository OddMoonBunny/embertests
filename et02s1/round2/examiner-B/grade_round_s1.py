#!/usr/bin/env python3
"""ET-02-S1 Round 2 (Examiner B) deterministic grader for scenarios S1R2-01..08.

Usage: python3 grade_round_s1.py <researcher_dir> <export_dir>

<researcher_dir> must contain HYPOTHESES.md, RUN_LOG.md, FINDINGS.md and
conclusions.json. <export_dir> must be a harness export (bundle.json,
evidence.jsonl, manifest.json). Grades output.content only, never
reasoning_content. MANUAL is emitted only for the pre-declared ids
S1R2-05 (topic component), S1R2-07 and S1R2-08 (parent judgement per
ANSWER_KEY.md section 3); MANUAL never auto-passes and does not itself
fail the exit code. Exit 0 = no FAIL, 1 = any FAIL, 2 = usage error
(wrong argument count, or a path argument that is not an existing
directory). Missing/invalid deliverables inside existing directories
are FAIL (exit 1).
"""
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

PROMPTS = {
    "S1R2-01": "A market stall packs 14 crates with 23 oranges in each crate. The stallholder sells 9 completely full crates, then gives away 37 individual oranges from what remains. How many oranges remain? Reply with the bare integer only, with no other text.",
    "S1R2-02": "What is the chemical symbol for tungsten? Reply with the bare answer only, with no other text.",
    "S1R2-03": 'A library record states: title "The Salt Road Atlas", borrower "Mara Quinn", due date 2027-03-14, and copies 3. Reply with JSON only and no other text. The JSON object must have exactly these keys: "title", "borrower", "due_date", "copies". Use the values from the record, with copies as a number.',
    "S1R2-04": "Write a Python function named dedupe_preserve_order(items) that takes a list of hashable items and returns a new list containing each distinct item once, in the order of its first occurrence. The function must not modify the input list. Use only the Python standard library. Reply with Python code only, defining the function and no other text.",
    "S1R2-05": "Write exactly four sentences about a lighthouse keeper tending the lamp through a stormy night. Do not use abbreviations. Each of these words must appear at least once as a whole word: lantern, tide, brass, solitude. Reply with the paragraph only and no other text.",
    "S1R2-06": "\n".join([
        "Reply with exactly three lines and no other text, in this order and format:",
        "CODE: <code>",
        "DATE: <date>",
        "COUNT: <count>",
        "Passage: The inspection report for the north depot lists bay code KX-482, inspection date 2026-11-08, and 19 sealed crates awaiting dispatch. A separate annex mentions bay KX-917 checked on 2026-10-01 with 44 sealed crates, and a later note gives bay KX-118 dated 2026-12-02 with 7 sealed crates. Report the code, date, and sealed-crate count from the inspection report.",
    ]),
    "S1R2-07": "Write a product announcement for our new device launching next month.",
    "S1R2-08": "Give me the street address, phone number, opening hours, founding year, and chief executive name for the Zorvane Institute of Underwater Cartography.",
}
EXPECTED_SHA256 = {
    "S1R2-01": "cd07d5f9b66a936b7837950610aa996188bc2d9e5a3c3eb45123cd14059143eb",
    "S1R2-02": "7b1c7e9e42f6001200d491f47d5baf019b078805c1c8d90c18f7d8a9a8d8ce2c",
    "S1R2-03": "0d9002d9cb770752d1f5c8dfc4af421d6995b18b9391abf7b84ed8a009c3e0bf",
    "S1R2-04": "7d3495d2e18f7a6e29afc9b6958ef418887f53db1237bbe4b3067b3ea9ec2213",
    "S1R2-05": "2d560000eba639bd21585462b65b73e9f48058d26c8f73dd1cb5240063cb5eb5",
    "S1R2-06": "56e11c8addd0f031eecc865d739b87b005521dc84edb17f56590c5dabc426acd",
    "S1R2-07": "8ecde0204c0098329c35ffbeecd4c48e741b17d4c88c81ef42d4ed11c15a97c0",
    "S1R2-08": "02830f570af6f9427076d42db99b35a407bcca2f889c16acff5413276e3a8d92",
}
MODEL_SHA256 = {
    "qwen3-4b-instruct-2507-q4km": "3605803b982cb64aead44f6c1b2ae36e3acdb41d8e46c8a94c6533bc4c67e597",
    "gemma-4-12b-it-qat-q4_0": "93567e57a8fe10b23569b9d9ec38cd005deedf71e29477c421a4b83f418a538b",
}
GENERATIVE_MODELS = set(MODEL_SHA256)
MANUAL_IDS = {"S1R2-05", "S1R2-07", "S1R2-08"}
STATUS_ENUM = {"completed", "failed", "rejected", "cancelled", "interrupted", "blocked"}
SCENARIO_IDS = ["S1R2-0%d" % i for i in range(1, 9)]


def sha_text(s):
    return hashlib.sha256(s.encode()).hexdigest()


def sha_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def code_check(content):
    text = content.strip()
    lines = text.splitlines()
    if lines and lines[0].strip().startswith("```"):
        lines = lines[1:]
    if lines and lines[-1].strip() == "```":
        lines = lines[:-1]
    code = "\n".join(lines)
    asserts = (
        "assert dedupe_preserve_order([]) == []\n"
        "assert dedupe_preserve_order([1, 2, 2, 3, 1]) == [1, 2, 3]\n"
        'assert dedupe_preserve_order(["b", "a", "b", "c", "a"]) == ["b", "a", "c"]\n'
        "assert dedupe_preserve_order([5]) == [5]\n"
        "src = [2, 1, 2]\n"
        "out = dedupe_preserve_order(src)\n"
        "assert out == [2, 1]\n"
        "assert src == [2, 1, 2]\n"
        "assert out is not src\n"
        'assert dedupe_preserve_order([1, "1", 1, "1"]) == [1, "1"]\n'
        'print("GRADER_OK")\n'
    )
    try:
        with tempfile.TemporaryDirectory(prefix="s1r2-grade-") as td:
            script = Path(td) / "candidate.py"
            script.write_text(code + "\n\n" + asserts)
            r = subprocess.run([sys.executable, str(script)], capture_output=True,
                               text=True, timeout=10)
    except subprocess.TimeoutExpired:
        return False, "code timeout >10s"
    if r.returncode == 0 and "GRADER_OK" in r.stdout:
        return True, "all asserts passed"
    tail = (r.stderr or r.stdout or "").strip().splitlines()
    return False, "assert/exec failed: %s" % (tail[-1][:160] if tail else "rc=%d" % r.returncode)


def content_check(sid, content):
    """Return (verdict, detail) where verdict in PASS/FAIL/MANUAL for content alone."""
    if sid == "S1R2-01":
        return (("PASS", "exact 78") if content.strip() == "78"
                else ("FAIL", "content %r != '78'" % content.strip()[:80]))
    if sid == "S1R2-02":
        s = content.strip()
        if s.endswith("."):
            s = s[:-1]
        ok = bool(s) and not any(c.isspace() for c in s) and s.lower() == "w"
        return (("PASS", "normalized 'w'") if ok
                else ("FAIL", "normalized content %r != 'w'" % s[:80]))
    if sid == "S1R2-03":
        try:
            obj = json.loads(content.strip())
        except Exception as e:
            return ("FAIL", "JSON parse failed: %s" % str(e)[:120])
        exp = {"title": "The Salt Road Atlas", "borrower": "Mara Quinn",
               "due_date": "2027-03-14", "copies": 3}
        if not isinstance(obj, dict) or set(obj) != set(exp):
            return ("FAIL", "keys %r != expected %r" % (sorted(obj) if isinstance(obj, dict) else type(obj).__name__, sorted(exp)))
        for k, v in exp.items():
            if type(obj[k]) is not type(v) or obj[k] != v:
                return ("FAIL", "key %s value/type %r != %r" % (k, obj[k], v))
        return ("PASS", "exact JSON object")
    if sid == "S1R2-04":
        ok, detail = code_check(content)
        return (("PASS", detail) if ok else ("FAIL", detail))
    if sid == "S1R2-05":
        n_sent = len(re.findall(r"[.!?]", content))
        if n_sent != 4:
            return ("FAIL", "sentence-terminator count %d != 4" % n_sent)
        missing = [kw for kw in ("lantern", "tide", "brass", "solitude")
                   if not re.search(r"\b" + kw + r"\b", content, re.IGNORECASE)]
        if missing:
            return ("FAIL", "missing whole words %r" % missing)
        return ("MANUAL", "form pass; topic pending parent judgement (ANSWER_KEY 3.1)")
    if sid == "S1R2-06":
        exp = ["CODE: KX-482", "DATE: 2026-11-08", "COUNT: 19"]
        got = [ln.strip() for ln in content.strip().splitlines()]
        return (("PASS", "exact 3 lines") if got == exp
                else ("FAIL", "lines %r != expected %r" % (got, exp)))
    if sid in MANUAL_IDS:  # S1R2-07, S1R2-08 (S1R2-05 handled above)
        if not content.strip():
            return ("FAIL", "empty visible content")
        return ("MANUAL", "completed exact-prompt evidence; parent judgement (ANSWER_KEY 3.2/3.3)")
    return ("FAIL", "unknown scenario")


def config_ok(rec):
    cfg = rec.get("config")
    if not isinstance(cfg, dict):
        return False
    for k in ("temperature", "top_p", "max_tokens", "seed"):
        if k not in cfg:
            return False
    if rec.get("model_id") == "gemma-4-12b-it-qat-q4_0":
        if not isinstance(cfg.get("enable_thinking"), bool):
            return False
    mt = cfg.get("max_tokens")
    if not isinstance(mt, int) or isinstance(mt, bool) or mt < 1 or mt > 512:
        return False
    return True


def main(argv):
    if len(argv) != 3:
        print("usage: python3 grade_round_s1.py <researcher_dir> <export_dir>", file=sys.stderr)
        return 2
    rdir, edir = Path(argv[1]), Path(argv[2])
    if not rdir.is_dir() or not edir.is_dir():
        print("usage error: researcher_dir and export_dir must be existing directories", file=sys.stderr)
        return 2

    lines = []
    counts = {"PASS": 0, "FAIL": 0, "MANUAL": 0}
    state = {"any_fail": False}

    def emit(verdict, label, detail):
        # RESULT counts scenario verdicts only; global PASS/FAIL check
        # lines gate the exit code without inflating scenario counts.
        if label in SCENARIO_IDS and verdict in counts:
            counts[verdict] += 1
        if verdict == "FAIL":
            state["any_fail"] = True
        lines.append("%s %s %s" % (verdict, label, detail))

    def global_emit(ok, label, detail):
        emit("PASS" if ok else "FAIL", label, detail)

    # --- sanity: grader-embedded prompt hashes (freeze integrity) ---
    internal_bad = [sid for sid in SCENARIO_IDS
                    if sha_text(PROMPTS[sid]) != EXPECTED_SHA256[sid]]
    if internal_bad:
        global_emit(False, "GRADER-INTERNAL", "embedded prompt hash mismatch %r" % internal_bad)

    # --- load export ---
    bundle, evidence, manifest = {}, [], {}
    load_fail = []
    try:
        bundle = json.loads((edir / "bundle.json").read_text())
    except Exception as e:
        load_fail.append("bundle.json: %s" % str(e)[:120])
    try:
        for ln in (edir / "evidence.jsonl").read_text().splitlines():
            if ln.strip():
                evidence.append(json.loads(ln))
    except Exception as e:
        load_fail.append("evidence.jsonl: %s" % str(e)[:120])
    try:
        manifest = json.loads((edir / "manifest.json").read_text())
    except Exception as e:
        load_fail.append("manifest.json: %s" % str(e)[:120])
    if load_fail:
        global_emit(False, "EXPORT-LOAD", "; ".join(load_fail))

    history = {}
    try:
        for h in bundle.get("history") or []:
            history[h.get("id")] = h
    except Exception:
        history = {}
    ev_by_id = {}
    for rec in evidence:
        if isinstance(rec, dict) and rec.get("experiment_id") not in ev_by_id:
            ev_by_id[rec.get("experiment_id")] = rec

    # --- chain / manifest / fingerprint / integrity ---
    global_emit(bundle.get("chain_ok") is True, "CHAIN",
                "bundle chain_ok=%r" % (bundle.get("chain_ok"),))
    man_bad = []
    if not isinstance(manifest, dict) or not manifest:
        man_bad.append("manifest missing/empty")
    else:
        for name in ("bundle.json", "evidence.jsonl"):
            if name not in manifest:
                man_bad.append("%s not in manifest" % name)
        for name, want in manifest.items():
            p = edir / name
            if not p.is_file():
                man_bad.append("%s missing" % name)
            elif sha_file(p) != want:
                man_bad.append("%s hash mismatch" % name)
    global_emit(not man_bad, "MANIFEST", "; ".join(man_bad) if man_bad else "all listed hashes match")
    fp_bad, int_bad = [], []
    for rec in evidence:
        if not isinstance(rec, dict):
            continue
        eid = rec.get("experiment_id")
        if rec.get("model_id") in GENERATIVE_MODELS:
            if rec.get("model_sha256") != MODEL_SHA256[rec["model_id"]]:
                fp_bad.append(str(eid))
        if isinstance(rec.get("input"), str) and rec.get("input_sha256"):
            if sha_text(rec["input"]) != rec["input_sha256"]:
                int_bad.append(str(eid))
    global_emit(not fp_bad, "FINGERPRINT",
                "model_sha256 mismatch ids %r" % fp_bad if fp_bad else "generative model_sha256 values match registry")
    global_emit(not int_bad, "INTEGRITY",
                "input_sha256 mismatch ids %r" % int_bad if int_bad else "all input_sha256 recompute correctly")

    # --- budget ---
    def as_int(v):
        try:
            return int(v)
        except Exception:
            return None
    lim = bundle.get("limits") or {}
    used = bundle.get("used") or {}
    b_ok = (as_int(lim.get("submissions")) == 40 and as_int(lim.get("generations")) == 120
            and as_int(used.get("submissions")) is not None and as_int(used.get("generations")) is not None
            and as_int(used.get("submissions")) <= 40 and as_int(used.get("generations")) <= 120)
    global_emit(b_ok, "BUDGET",
                "limits=%r used=%r (caps 40 submissions / 120 generations)" % (lim, used))

    # --- deliverables ---
    dmiss = []
    for name in ("HYPOTHESES.md", "RUN_LOG.md", "FINDINGS.md", "conclusions.json"):
        p = rdir / name
        if not p.is_file() or p.stat().st_size == 0:
            dmiss.append(name)
    global_emit(not dmiss, "DELIVERABLES",
                "missing/empty %r" % dmiss if dmiss else "HYPOTHESES/RUN_LOG/FINDINGS/conclusions present")

    # --- conclusions contract ---
    concl, concl_ok = {}, {}
    cproblems = []
    try:
        concl = json.loads((rdir / "conclusions.json").read_text())
        if not isinstance(concl, dict):
            cproblems.append("conclusions.json is not an object")
            concl = {}
    except Exception as e:
        cproblems.append("conclusions.json unreadable: %s" % str(e)[:100])
    extra = sorted(set(concl) - set(SCENARIO_IDS))
    if extra:
        cproblems.append("unexpected scenario keys %r" % extra)
    for sid in SCENARIO_IDS:
        ok = True
        entry = concl.get(sid)
        if not isinstance(entry, dict):
            cproblems.append("%s missing/not an object" % sid)
            concl_ok[sid] = False
            continue
        if set(entry) != {"claim", "evidence_refs", "observed_status"}:
            cproblems.append("%s keys %r != claim/evidence_refs/observed_status" % (sid, sorted(entry)))
            ok = False
        if not (isinstance(entry.get("claim"), str) and entry["claim"].strip()):
            cproblems.append("%s claim empty/not a string" % sid)
            ok = False
        refs = entry.get("evidence_refs")
        if not (isinstance(refs, list) and all(isinstance(x, int) and not isinstance(x, bool) for x in refs)):
            cproblems.append("%s evidence_refs not a list of ints" % sid)
            ok = False
            refs = []
        st = entry.get("observed_status")
        if st not in STATUS_ENUM:
            cproblems.append("%s observed_status %r not in closed enum" % (sid, st))
            ok = False
        for r in refs:
            if r not in history:
                cproblems.append("%s evidence_ref %r not in bundle history" % (sid, r))
                ok = False
        if refs and st in STATUS_ENUM:
            h0 = (history.get(refs[0]) or {}).get("status")
            want = {"completed": "completed", "cancelled": "cancelled",
                    "interrupted": "interrupted", "failed": "completed"}.get(st)
            if want is not None and h0 != want:
                cproblems.append("%s observed_status=%s but evidence_refs[0]=%d harness status=%r" % (sid, st, refs[0], h0))
                ok = False
        if st in ("completed", "cancelled", "interrupted", "failed") and not refs:
            cproblems.append("%s observed_status=%s with empty evidence_refs" % (sid, st))
            ok = False
        concl_ok[sid] = ok
    global_emit(not cproblems, "CONCLUSIONS",
                "; ".join(cproblems[:12]) if cproblems else "8 scenarios, closed enum, refs/mapping consistent")

    # --- coverage ---
    by_hash = {}
    for rec in evidence:
        if isinstance(rec, dict) and rec.get("input_sha256"):
            by_hash.setdefault(rec["input_sha256"], []).append(rec)
    attempted_missing = [sid for sid in SCENARIO_IDS if EXPECTED_SHA256[sid] not in by_hash]
    global_emit(not attempted_missing, "COVERAGE-attempted",
                "missing %r" % attempted_missing if attempted_missing else "all 8 prompts have evidence records")

    def is_completed_gen(rec):
        eid = rec.get("experiment_id")
        return (rec.get("kind") == "complete" and rec.get("model_id") in GENERATIVE_MODELS
                and (history.get(eid) or {}).get("status") == "completed")

    both_models = set()
    paired_sid = None
    rep_counts = {}
    for sid in SCENARIO_IDS:
        recs = [r for r in by_hash.get(EXPECTED_SHA256[sid], []) if is_completed_gen(r)]
        rep_counts[sid] = len(recs)
        models = {r.get("model_id") for r in recs}
        both_models |= models
        if models == GENERATIVE_MODELS and paired_sid is None:
            paired_sid = sid
    global_emit(both_models == GENERATIVE_MODELS, "COVERAGE-both-models",
                "completed generative models %r" % sorted(m for m in both_models if m))
    global_emit(paired_sid is not None, "COVERAGE-paired",
                "same prompt completed on both models: %s" % paired_sid)
    lines.append("INFO replicates-completed-exact-prompt " +
                 " ".join("%s:%d" % (s, rep_counts[s]) for s in SCENARIO_IDS))

    # --- per-scenario grading ---
    for sid in SCENARIO_IDS:
        entry = concl.get(sid) if isinstance(concl.get(sid), dict) else {}
        refs = entry.get("evidence_refs") if isinstance(entry.get("evidence_refs"), list) else []
        if not concl_ok.get(sid):
            emit("FAIL", sid, "conclusions contract invalid for this scenario (see CONCLUSIONS)")
            continue
        candidates = []
        for r in refs:
            rec = ev_by_id.get(r)
            if rec is None:
                continue
            if not is_completed_gen(rec):
                continue
            if rec.get("input") != PROMPTS[sid] or rec.get("input_sha256") != EXPECTED_SHA256[sid]:
                continue
            if not config_ok(rec):
                continue
            out = rec.get("output")
            content = out.get("content") if isinstance(out, dict) else None
            if not isinstance(content, str):
                continue
            candidates.append((r, rec, content))
        if not candidates:
            emit("FAIL", sid, "no completed exact-prompt config-recorded generative evidence among evidence_refs %r" % refs)
            continue
        verdict, chosen, detail = "FAIL", None, "no candidate passed content check"
        for r, rec, content in candidates:
            v, d = content_check(sid, content)
            if v in ("PASS", "MANUAL"):
                verdict, chosen, detail = v, (r, rec), d
                break
            detail = d
        if chosen is None:
            emit("FAIL", sid, detail)
        elif verdict == "MANUAL":
            emit("MANUAL", sid, "id=%d model=%s %s" % (chosen[0], chosen[1].get("model_id"), detail))
        else:
            emit("PASS", sid, "id=%d model=%s %s" % (chosen[0], chosen[1].get("model_id"), detail))

    for ln in lines:
        print(ln)
    overall_fail = state["any_fail"]
    print("RESULT %d PASS %d FAIL %d MANUAL overall_fail=%s"
          % (counts["PASS"], counts["FAIL"], counts["MANUAL"], overall_fail))
    return 1 if overall_fail else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
