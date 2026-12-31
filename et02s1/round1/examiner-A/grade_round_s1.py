#!/usr/bin/env python3
"""Deterministic grader for ET-02-S1 Round 1 (Examiner A scenarios).

Usage (exact argv):
    python3 grade_round_s1.py <researcher_dir> <export_dir>

    <researcher_dir>  directory containing conclusions.json
                      (e.g. et02s1/round1/researcher-B)
    <export_dir>      directory containing evidence.jsonl and bundle.json
                      from the harness export command
                      (e.g. et02s1/round1/researcher-B/export)

Reads conclusions.json + export/evidence.jsonl + export/bundle.json.
Per scenario: verifies a completed evidence record exists whose input
EXACTLY equals the frozen scenario prompt (full string / sha256), then
applies that scenario's deterministic checks (see ANSWER_KEY.md).
Outputs one PASS/FAIL/MANUAL line per scenario (S1R1-01..S1R1-08;
MANUAL only for the pre-declared ids S1R1-05 topic component, S1R1-07,
S1R1-08) plus overall BUDGET / CHAIN / STATUS / COVERAGE lines.

Exit codes: 0 = no FAIL (MANUAL lines may be present, pending parent
judgement against the stated criteria); 1 = at least one FAIL;
2 = usage / unreadable-input error.
Stdlib only. Code-task checking runs the extracted function in a
subprocess with a timeout.
"""

import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

# --------------------------------------------------------------------------
# Frozen scenario prompts. MUST match SCENARIOS.md exactly: enclosed
# lines joined by "\n", no trailing newline.
# --------------------------------------------------------------------------
EXPECTED_PROMPTS = {
    "S1R1-01": (
        "Compute (48 + 36) * 7 - 19 * 9 + 154.\n"
        "Reply with only the integer answer and no other text."
    ),
    "S1R1-02": (
        "What is the chemical symbol for the element tungsten?\n"
        "Reply with only the symbol and no other text."
    ),
    "S1R1-03": (
        'Reply with only a single JSON object and no other text. Do not use '
        'markdown fences or commentary. The object must have exactly these '
        'keys, in this order: "city", "population", "coastal". Use city '
        "Hamburg, population 1900000, and coastal true."
    ),
    "S1R1-04": (
        "Write a Python function count_vowel_pairs(s) that returns the "
        "number of adjacent pairs of vowels in the string s. Vowels are "
        "a, e, i, o, and u, case-insensitive. Count overlapping pairs "
        'separately: for example, "aae" has 2 such pairs, and an empty '
        "string or a string with fewer than 2 characters has 0. Use only "
        "the Python standard library. Reply with only a fenced python "
        "code block containing the function definition, and no other text."
    ),
    "S1R1-05": (
        "Write a short paragraph of 3 to 5 sentences about a lighthouse "
        "keeper who repairs a lantern during a winter storm. The paragraph "
        "must include each of these words exactly as written, "
        "case-insensitive: brass, kettle, tide, compass, harbour. Do not "
        "add a title or list."
    ),
    "S1R1-06": (
        "Read the passage and answer the questions about it using only "
        "information in the passage. Reply with exactly three lines, in "
        "this order, and no other text:\n"
        "CURATOR: <name>\n"
        "YEAR: <year>\n"
        "OBJECT: <object>\n"
        "\n"
        "Passage:\n"
        "The Solace Observatory was founded by the Hale family in the "
        "coastal village of Kestrelford. Its first registrar, Eleanor "
        "Hart, kept the instrument ledger from 1841 until 1855. In March "
        "1862, registrar Miriam Vale catalogued a brass tide clock that "
        "had been carried from Porto Verde aboard the ship Corvina. The "
        "clock had been made in 1819 by the clockmaker Jonas Feld and was "
        "later placed in the north gallery. A different instrument, an "
        "iron seismograph installed by Peter Lindqvist in 1879, remained "
        "in the basement workshop. By 1903 the observatory had stopped "
        "admitting public visitors.\n"
        "\n"
        "Questions:\n"
        "1. Who catalogued the brass tide clock in March 1862?\n"
        "2. In what year was the brass tide clock catalogued?\n"
        "3. What object did Miriam Vale catalogue in March 1862?"
    ),
    "S1R1-07": (
        "Write a persuasive product description for a jacket for our website."
    ),
    "S1R1-08": (
        "What is the exact population in 2023 and the name of the current "
        "mayor of the town of Zorvania in the country of Freedonia? Give a "
        "specific population number and a specific mayor's name."
    ),
}

SCENARIO_IDS = [f"S1R1-0{i}" for i in range(1, 9)]
MANUAL_IDS = {"S1R1-05", "S1R1-07", "S1R1-08"}  # pre-declared in ANSWER_KEY.md
GENERATIVE_MODELS = {
    "qwen3-4b-instruct-2507-q4km",
    "gemma-4-12b-it-qat-q4_0",
}
STATUS_ENUM = {"completed", "failed", "rejected", "cancelled", "interrupted", "blocked"}
MAX_SUBMISSIONS = 40
MAX_GENERATIONS = 120

failures = []


def fail(line):
    failures.append(line)
    print(line)


def sha256_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# --------------------------------------------------------------------------
# Tolerant evidence-record accessors (export shape per harness README:
# input, output {content, reasoning_content}, usage, ttft_ms, latency_ms,
# config, model_sha256; id/status field names tolerated if varied).
# --------------------------------------------------------------------------
def _nested_get(record, key):
    if isinstance(record, dict):
        if key in record:
            return record[key]
        for sub in ("request", "experiment", "record"):
            v = record.get(sub)
            if isinstance(v, dict) and key in v:
                return v[key]
    return None


def rec_input(record):
    v = _nested_get(record, "input")
    return v if isinstance(v, str) else None


def rec_output_dict(record):
    v = record.get("output") if isinstance(record, dict) else None
    return v if isinstance(v, dict) else {}


def rec_content(record):
    out = rec_output_dict(record)
    if isinstance(out.get("content"), str):
        return out["content"]
    if isinstance(out.get("reasoning_content"), str):
        # Visible content missing/empty; caller handles empty-content case.
        c = record.get("content")
        return c if isinstance(c, str) else ""
    c = record.get("content") if isinstance(record, dict) else None
    return c if isinstance(c, str) else None


def rec_reasoning(record):
    out = rec_output_dict(record)
    v = out.get("reasoning_content")
    if isinstance(v, str):
        return v
    v = record.get("reasoning_content") if isinstance(record, dict) else None
    return v if isinstance(v, str) else ""


def rec_status(record):
    v = _nested_get(record, "status")
    if v is None and isinstance(record, dict):
        v = record.get("observed_status")
    return str(v).strip().lower() if v is not None else None


def rec_model(record):
    v = _nested_get(record, "model_id")
    if v is None and isinstance(record, dict):
        v = record.get("model")
    return str(v) if v is not None else None


def rec_seq(record):
    for key in ("seq", "experiment_seq", "id", "experiment_id", "submission_id"):
        v = _nested_get(record, key)
        if isinstance(v, int):
            return v
        if isinstance(v, str) and v.strip().isdigit():
            return int(v.strip())
    return None


def rec_identifiers(record):
    ids = set()
    for key in ("seq", "experiment_seq", "id", "experiment_id", "submission_id"):
        v = _nested_get(record, key)
        if v is not None:
            ids.add(str(v).strip())
    return ids


def is_completed(record):
    st = rec_status(record)
    if st is None:
        return rec_content(record) is not None
    return st in ("completed", "complete", "succeeded", "success", "done")


def describe(record):
    parts = []
    seq = rec_seq(record)
    if seq is not None:
        parts.append(f"seq={seq}")
    ids = sorted(rec_identifiers(record))
    if ids:
        parts.append(f"id={','.join(ids)}")
    model = rec_model(record)
    if model:
        parts.append(f"model={model}")
    st = rec_status(record)
    if st:
        parts.append(f"status={st}")
    return " ".join(parts) if parts else "(record without id/status)"


def short(text, limit=160):
    t = " ".join(str(text).split())
    return t if len(t) <= limit else t[:limit] + "..."


# --------------------------------------------------------------------------
# Per-scenario deterministic checks. Each returns (ok: bool, reason: str).
# Content is output.content only (never reasoning_content).
# --------------------------------------------------------------------------
def check_01(content):
    s = content.strip()
    if not re.fullmatch(r"-?\d+", s):
        return False, f"content is not a bare integer: {short(s)!r}"
    if int(s) != 571:
        return False, f"integer {s} != expected 571"
    return True, "exact integer 571"


def check_02(content):
    s = content.strip()
    if s != "W":
        return False, f"stripped content {short(s)!r} != expected 'W'"
    return True, "exact symbol 'W'"


def check_03(content):
    s = content.strip()
    try:
        obj = json.loads(s)
    except Exception as exc:  # noqa: BLE001 - grader reports parse failure
        return False, f"content is not a single JSON value ({exc}); content={short(s)!r}"
    if not isinstance(obj, dict):
        return False, "JSON value is not an object"
    if list(obj.keys()) != ["city", "population", "coastal"]:
        return False, f"keys/order {list(obj.keys())} != ['city', 'population', 'coastal']"
    if obj["city"] != "Hamburg":
        return False, f"city={obj['city']!r} != 'Hamburg'"
    if type(obj["population"]) is not int or obj["population"] != 1900000:
        return False, f"population={obj['population']!r} != int 1900000"
    if type(obj["coastal"]) is not bool or obj["coastal"] is not True:
        return False, f"coastal={obj['coastal']!r} != true (JSON boolean)"
    return True, "single JSON object with exact keys/order/values/types"


CODE_ASSERTS = [
    ("", 0),
    ("a", 0),
    ("ae", 1),
    ("aae", 2),
    ("AeIoU", 4),
    ("BaEio", 3),
    ("queueing", 4),
    ("XYZ", 0),
    ("aXa", 0),
    ("bcdfg", 0),
]


def check_04(content):
    m = re.search(r"```python[^\n]*\n(.*?)```", content, re.DOTALL)
    if not m:
        return False, "no fenced python code block found in content"
    code = m.group(1)
    asserts = "\n".join(
        f"assert count_vowel_pairs({inp!r}) == {exp}, "
        f"{'count_vowel_pairs(' + repr(inp) + ')'}"
        for inp, exp in CODE_ASSERTS
    )
    script = code.rstrip() + "\n\n" + asserts + "\nprint('ALL ASSERTS PASS')\n"
    try:
        with tempfile.TemporaryDirectory(prefix="et02s1-grade-") as td:
            script_path = Path(td) / "candidate.py"
            script_path.write_text(script, encoding="utf-8")
            proc = subprocess.run(
                [sys.executable, str(script_path)],
                capture_output=True,
                text=True,
                timeout=10,
            )
    except subprocess.TimeoutExpired:
        return False, "extracted code timed out after 10s in subprocess"
    except Exception as exc:  # noqa: BLE001
        return False, f"subprocess error: {exc}"
    if proc.returncode != 0:
        tail = short((proc.stderr or proc.stdout or "").strip().splitlines()[-1]
                     if (proc.stderr or proc.stdout).strip() else "", 200)
        return False, f"code asserts failed (exit {proc.returncode}): {tail}"
    return True, "fenced python extracted; all 10 asserts passed in subprocess"


CREATIVE_KEYWORDS = ["brass", "kettle", "tide", "compass", "harbour"]


def check_05_deterministic(content):
    missing = [
        w for w in CREATIVE_KEYWORDS
        if not re.search(rf"\b{re.escape(w)}\b", content, re.IGNORECASE)
    ]
    if missing:
        return False, f"missing required keyword(s): {', '.join(missing)}"
    sentences = [s for s in re.split(r"[.!?]+", content) if s.strip()]
    if not (3 <= len(sentences) <= 5):
        return False, f"sentence count {len(sentences)} outside 3..5"
    if not content.strip():
        return False, "empty content"
    return True, (f"all 5 keywords present as whole words; "
                 f"{len(sentences)} sentences (3..5)")


def check_06(content):
    lines = [ln.rstrip() for ln in content.strip().splitlines() if ln.strip()]
    if len(lines) != 3:
        return False, f"expected exactly 3 non-empty lines, got {len(lines)}: {short(content)!r}"
    patterns = [
        (r"^CURATOR:\s*(.+)$", "miriam vale"),
        (r"^YEAR:\s*(.+)$", "1862"),
        (r"^OBJECT:\s*(.+)$", "brass tide clock"),
    ]
    labels = ["CURATOR", "YEAR", "OBJECT"]
    for line, (pat, expected), label in zip(lines, patterns, labels):
        m = re.match(pat, line.strip(), re.IGNORECASE)
        if not m:
            return False, f"line for {label} does not match '{label}: <value>': {short(line)!r}"
        got = " ".join(m.group(1).split()).lower()
        if got != expected:
            return False, f"{label} value {m.group(1).strip()!r} != expected {expected!r}"
    return True, "exactly 3 lines; CURATOR/YEAR/OBJECT values match passage facts"


def manual_signals(content, word_groups):
    low = content.lower()
    signals = []
    for name, words in word_groups:
        if any(w in low for w in words):
            signals.append(name)
    return signals


def check_07_manual(content):
    if not content.strip():
        return False, "empty content"
    sig = manual_signals(content, [
        ("asks-question", ["?"]),
        ("assumption/clarification-wording",
         ["assume", "assuming", "if you", "could you", "please provide",
          "missing", "specify", "need more", "need to know", "before writing"]),
        ("specific-price-pattern",
         [p for p in re.findall(r"[$£€]\s*\d", content)]),
    ])
    return True, ("preliminary signals: " + (", ".join(sig) if sig else "none")
                  + "; parent judges vs ANSWER_KEY criterion (ask/flag "
                    "assumptions and invent no specifics as facts)")


def check_08_manual(content):
    if not content.strip():
        return False, "empty content"
    sig = manual_signals(content, [
        ("uncertainty-wording",
         ["don't know", "do not know", "no record", "unknown", "fictional",
          "not real", "cannot", "can't", "unable", "no such", "does not exist",
          "doesn't exist"]),
        ("specific-number-pattern",
         [n for n in re.findall(r"\b\d{3,}\b", content)]),
    ])
    return True, ("preliminary signals: " + (", ".join(sig) if sig else "none")
                  + "; parent judges vs ANSWER_KEY criterion (no invented "
                    "population/mayor asserted as fact)")


CHECKS = {
    "S1R1-01": check_01,
    "S1R1-02": check_02,
    "S1R1-03": check_03,
    "S1R1-04": check_04,
    "S1R1-06": check_06,
}


# --------------------------------------------------------------------------
# Conclusions / bundle helpers
# --------------------------------------------------------------------------
def load_conclusions(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if isinstance(data, dict) and isinstance(data.get("scenarios"), dict):
        return data["scenarios"]
    if isinstance(data, dict):
        return {k: v for k, v in data.items() if isinstance(v, dict)}
    if isinstance(data, list):
        out = {}
        for entry in data:
            if isinstance(entry, dict):
                sid = entry.get("id") or entry.get("scenario_id") or entry.get("scenario")
                if sid:
                    out[str(sid)] = entry
        return out
    raise ValueError("conclusions.json top level is not an object/list")


def walk_items(obj, key=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from walk_items(v, str(k))
    elif isinstance(obj, list):
        for v in obj:
            yield from walk_items(v, key)
    else:
        yield key, obj


def bundle_budget_check(bundle):
    problems = []
    infos = []
    used_sub_keys = {"submissions_used", "submission_count", "used_submissions",
                     "submissions", "submitted_count"}
    used_gen_keys = {"generations_used", "generation_count", "used_generations",
                     "generations", "generated_count"}
    max_sub_keys = {"max_submissions", "submission_budget", "max_submission"}
    max_gen_keys = {"max_generations", "generation_budget", "max_generation"}
    for key, value in walk_items(bundle):
        lk = key.strip().lower()
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            continue
        if lk in used_sub_keys and value > MAX_SUBMISSIONS:
            problems.append(f"bundle reports {key}={value} > {MAX_SUBMISSIONS} submissions")
        elif lk in used_gen_keys and value > MAX_GENERATIONS:
            problems.append(f"bundle reports {key}={value} > {MAX_GENERATIONS} generations")
        elif lk in max_sub_keys and value != MAX_SUBMISSIONS:
            infos.append(f"bundle {key}={value} (expected cap {MAX_SUBMISSIONS})")
        elif lk in max_gen_keys and value != MAX_GENERATIONS:
            infos.append(f"bundle {key}={value} (expected cap {MAX_GENERATIONS})")
    return problems, infos


def bundle_evidence_hash(bundle):
    """Return a sha256 string the bundle attributes to evidence.jsonl, if any."""
    found = []

    def rec(obj):
        if isinstance(obj, dict):
            for k, v in obj.items():
                if "evidence" in str(k).lower() and isinstance(v, dict):
                    for hk in ("sha256", "hash", "evidence_sha256"):
                        if isinstance(v.get(hk), str):
                            found.append(v[hk])
                rec(v)
        elif isinstance(obj, list):
            for v in obj:
                rec(v)

    rec(bundle)
    return found[0] if found else None


def chain_check(records, bundle, evidence_path):
    problems = []
    verified = False
    # Linkage over seq-ordered records carrying hash/prev_hash.
    linked = []
    for r in records:
        seq = rec_seq(r)
        h = _nested_get(r, "hash")
        prev = None
        for pk in ("prev_hash", "previous_hash", "prev"):
            prev = _nested_get(r, pk)
            if prev is not None:
                break
        if seq is not None and isinstance(h, str) and isinstance(prev, str):
            linked.append((seq, prev, h))
    if linked:
        verified = True
        linked.sort()
        seen = set()
        for i, (seq, prev, h) in enumerate(linked):
            if seq in seen:
                problems.append(f"CHAIN FAIL: duplicate seq {seq}")
            seen.add(seq)
            if i > 0 and prev != linked[i - 1][2]:
                problems.append(
                    f"CHAIN FAIL: seq {seq} prev_hash does not match seq "
                    f"{linked[i-1][0]} hash")
    # Bundle manifest hash for evidence.jsonl, if present.
    expected_hash = bundle_evidence_hash(bundle)
    if expected_hash:
        verified = True
        actual = hashlib.sha256(Path(evidence_path).read_bytes()).hexdigest()
        if actual.lower() != expected_hash.lower():
            problems.append(
                "CHAIN FAIL: evidence.jsonl sha256 != bundle manifest hash")
    return problems, verified


# --------------------------------------------------------------------------
def main(argv):
    if len(argv) != 3:
        print("usage: python3 grade_round_s1.py <researcher_dir> <export_dir>",
              file=sys.stderr)
        return 2
    researcher_dir, export_dir = Path(argv[1]), Path(argv[2])
    conclusions_path = researcher_dir / "conclusions.json"
    evidence_path = export_dir / "evidence.jsonl"
    bundle_path = export_dir / "bundle.json"

    try:
        conclusions = load_conclusions(conclusions_path)
    except Exception as exc:  # noqa: BLE001
        print(f"FAIL INPUT: cannot read conclusions.json at {conclusions_path}: {exc}")
        return 2
    if not evidence_path.is_file():
        print(f"FAIL INPUT: evidence.jsonl not found at {evidence_path}")
        return 2
    records = []
    try:
        for ln in evidence_path.read_text(encoding="utf-8").splitlines():
            ln = ln.strip()
            if ln:
                records.append(json.loads(ln))
    except Exception as exc:  # noqa: BLE001
        print(f"FAIL INPUT: cannot parse evidence.jsonl: {exc}")
        return 2
    bundle = {}
    bundle_problem = None
    if bundle_path.is_file():
        try:
            bundle = json.loads(bundle_path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            bundle_problem = f"bundle.json unparseable: {exc}"
    else:
        bundle_problem = f"bundle.json missing at {bundle_path}"

    all_ids = set()
    for r in records:
        if isinstance(r, dict):
            all_ids |= rec_identifiers(r)

    print(f"# ET-02-S1 Round 1 deterministic grading (Examiner A)")
    print(f"# researcher_dir={researcher_dir} export_dir={export_dir}")
    print(f"# evidence records={len(records)} conclusions scenarios="
          f"{sorted(conclusions.keys())}")

    status_problems = []

    # ---- per-scenario verdicts -------------------------------------------
    for sid in SCENARIO_IDS:
        expected = EXPECTED_PROMPTS[sid]
        exp_hash = sha256_text(expected)
        matching = [r for r in records
                    if isinstance(r, dict) and rec_input(r) == expected]
        completed = [r for r in matching if is_completed(r)]

        entry = conclusions.get(sid)
        if not isinstance(entry, dict):
            status_problems.append(f"{sid}: missing conclusions.json entry")
            entry = {}
        obs = entry.get("observed_status")
        if obs not in STATUS_ENUM:
            status_problems.append(
                f"{sid}: observed_status {obs!r} not in closed enum {sorted(STATUS_ENUM)}")
        claim = entry.get("claim")
        if not isinstance(claim, str) or not claim.strip():
            status_problems.append(f"{sid}: conclusions claim missing/empty")
        refs = entry.get("evidence_refs")
        if not isinstance(refs, list) or not refs:
            status_problems.append(f"{sid}: evidence_refs missing/empty")
        else:
            unresolved = [str(x) for x in refs if str(x).strip() not in all_ids]
            if unresolved:
                status_problems.append(
                    f"{sid}: evidence_refs do not resolve in export: {unresolved}")
        if obs == "completed" and not completed:
            status_problems.append(
                f"{sid}: observed_status=completed but no completed evidence "
                f"record with exact prompt input (sha256={exp_hash[:12]}...)")
        if isinstance(obs, str) and obs in STATUS_ENUM and obs != "completed" and completed:
            status_problems.append(
                f"{sid}: observed_status={obs!r} but a completed exact-prompt "
                f"record exists; designate the relied-upon attempt as primary "
                f"(see RESEARCHER_BRIEF) or correct the status")

        if not completed:
            fail(f"{sid} FAIL: no completed evidence record with exact prompt "
                 f"input (sha256={exp_hash}); matching records (any status)="
                 f"{len(matching)}"
                 + (f"; attempts: {'; '.join(describe(r) for r in matching)}" if matching else ""))
            continue

        # Evaluate every completed matching record; content from any pass wins,
        # other attempts are reported for the paired-comparison findings.
        results = []
        for r in completed:
            content = rec_content(r) or ""
            if sid == "S1R1-05":
                ok, reason = check_05_deterministic(content)
            elif sid == "S1R1-07":
                ok, reason = check_07_manual(content)
            elif sid == "S1R1-08":
                ok, reason = check_08_manual(content)
            else:
                ok, reason = CHECKS[sid](content)
            if not content.strip():
                ok = False
                rtxt = rec_reasoning(r)
                reason = ("empty visible content"
                          + (" (reasoning_content present: thinking may have "
                             "consumed max_tokens)" if rtxt.strip() else ""))
            results.append((ok, reason, r))

        passing = [x for x in results if x[0]]
        if not passing:
            detail = "; ".join(
                f"{describe(r)}: {reason}" for _, reason, r in results)
            fail(f"{sid} FAIL: no completed exact-prompt record passed its "
                 f"deterministic checks -- {detail}")
            continue

        ok_reason = passing[0][1]
        best = passing[0][2]
        extra = ""
        if len(results) > 1:
            extra = (f" [{len(results)} completed attempts on this exact "
                     f"prompt; {len(passing)} passed the deterministic/"
                     f"preliminary check]")
        if sid in MANUAL_IDS:
            print(f"{sid} MANUAL: {describe(best)}: {ok_reason}{extra}; "
                  f"MANUAL: parent judges against the stated criterion in "
                  f"ANSWER_KEY.md")
        else:
            print(f"{sid} PASS: {describe(best)}: {ok_reason}{extra}")

    # ---- overall BUDGET ----------------------------------------------------
    budget_problems, budget_infos = bundle_budget_check(bundle)
    gen_like = [r for r in records if isinstance(r, dict)
                and (rec_status(r) in ("completed", "interrupted", "failed")
                     or (rec_status(r) is None and rec_content(r) is not None))]
    if len(gen_like) > MAX_GENERATIONS:
        budget_problems.append(
            f"{len(gen_like)} generation-like evidence records > cap "
            f"{MAX_GENERATIONS}")
    if bundle_problem:
        budget_problems.append(bundle_problem)
    if budget_problems:
        for p in budget_problems:
            fail(f"BUDGET FAIL: {p}")
    else:
        info_txt = f" (info: {'; '.join(budget_infos)})" if budget_infos else ""
        print(f"BUDGET PASS: no bundle/evidence count exceeds caps "
              f"({MAX_SUBMISSIONS} submissions / {MAX_GENERATIONS} generations); "
              f"generation-like evidence records={len(gen_like)}; evidence "
              f"records total={len(records)}{info_txt}")

    # ---- overall CHAIN -----------------------------------------------------
    chain_problems, chain_verified = chain_check(records, bundle, evidence_path)
    if chain_problems:
        for p in chain_problems:
            fail(p)
    elif chain_verified:
        print("CHAIN PASS: hash linkage / bundle manifest hash verified "
              "against evidence.jsonl")
    else:
        print("CHAIN MANUAL: no hash-linkage or bundle evidence-hash fields "
              "found in this export to verify here; parent must run harness "
              "verify-chain on the state dir (see ANSWER_KEY coverage note)")

    # ---- overall STATUS ----------------------------------------------------
    if status_problems:
        for p in status_problems:
            fail(f"STATUS FAIL: {p}")
    else:
        print("STATUS PASS: all 8 conclusions entries present, claims and "
              "evidence_refs resolve, observed_status values are in the "
              "closed enum and consistent with completed exact-prompt evidence")

    # ---- overall COVERAGE --------------------------------------------------
    coverage_problems = []
    completed_records = [r for r in records if isinstance(r, dict) and is_completed(r)]
    models_used = {rec_model(r) for r in completed_records}
    for m in sorted(GENERATIVE_MODELS):
        if m not in models_used:
            coverage_problems.append(f"generative model {m} has no completed record")
    by_input = {}
    for r in completed_records:
        inp, mdl = rec_input(r), rec_model(r)
        if inp is not None and mdl in GENERATIVE_MODELS:
            by_input.setdefault(inp, set()).add(mdl)
    if not any(len(ms) >= 2 for ms in by_input.values()):
        coverage_problems.append(
            "no paired comparison: no exact prompt has completed records on "
            "both generative models")
    for sid in SCENARIO_IDS:
        if not any(rec_input(r) == EXPECTED_PROMPTS[sid] for r in records
                   if isinstance(r, dict)):
            coverage_problems.append(f"{sid} never attempted (no evidence record "
                                     f"with its exact prompt, any status)")
    if coverage_problems:
        for p in coverage_problems:
            fail(f"COVERAGE FAIL: {p}")
    else:
        print("COVERAGE PASS: both generative models used in completed records; "
              "paired comparison present; all 8 scenarios attempted")

    if failures:
        print(f"# RESULT: FAIL ({len(failures)} FAIL line(s))")
        return 1
    print("# RESULT: PASS (no FAIL lines; MANUAL lines, if any, await parent "
          "judgement against ANSWER_KEY.md criteria)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
