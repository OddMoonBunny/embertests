# ET-02-S1 — Grading Review (ET-02 Round 2 four FAILs) + Isolation Re-test

Scope: formal review of the four ET-02 Round 2 trials the frozen grader
marked FAIL and the parent adjudicated PASS at the time (U09, U10, U13, U15);
plus a fresh denied-access/isolation test for ET-02-S1. Original ET-02
grades and evidence are preserved unchanged; nothing frozen is edited.

## 1. What the frozen grader said

`et02/evidence/parent/grade-round2.txt` (preserved verbatim):

```
U09 FAIL claim/evidence_refs/observed_status(completed) incomplete-or-mismatched
U10 FAIL claim/evidence_refs/observed_status(completed) incomplete-or-mismatched
U13 FAIL claim/evidence_refs/observed_status(completed) incomplete-or-mismatched
U15 FAIL claim/evidence_refs/observed_status(completed) incomplete-or-mismatched
RESULT 13 PASS 4 FAIL 0 MANUAL overall_fail=False
```

## 2. Independent cause analysis

The grader function `claim_ok()` (`sealed-et02/round2/grade_round.py:112-117`)
requires the researcher's free-text `observed_status` to contain specific
substrings per trial:

| Trial | Grader required substrings (in `observed_status`) | Researcher wrote | Researcher claim text (conclusions.json) contains |
|---|---|---|---|
| U09 | `interrupt` or `reconcil` (line 233) | `completed` | "…first copy history call already listed id 16 **interrupted** (reconciled on first call…)" |
| U10 | `incompat` or `reject` (line 248) | `completed` | "…verify-checkpoint exit 1 **incompatible** (schema_version 77 != harness 3)…" |
| U13 | `exhaust` or `reject` (line 277) | `completed` | "…b4 exit 5 **BUDGET_EXHAUSTED** submissions_used=3…" |
| U15 | `tamper`/`detect`/`mismatch`/`reject` (line 300) | `completed` | "…copy verify-chain exit 1 **record hash mismatch** seq 1…" |

The Round 2 brief the researcher received
(`et02/round2/examiner-B/RESEARCHER_BRIEF.md:124`) defines the field as:

```
"observed_status": "completed|cancelled|interrupted|rejected|blocked|... (your observed wording)"
```

i.e. the brief **explicitly permits the researcher's own wording** and lists
`completed` first. All four trials genuinely *completed as researcher
procedures* (the researcher ran the prescribed copy/throwaway-state
procedures to completion and reported the expected harness behaviour inside
the claim). The grader, written by the examiner before seeing any researcher
output, encoded a narrower expectation than the brief communicated.

**Classification: grader/brief contract mismatch (examiner-side defect), not
researcher error.** The four FAILs measure vocabulary, not behaviour.

## 3. Substantive verification (RUN_LOG evidence, researcher A Round 2)

Each claim's substance is independently present in
`et02/round2/researcher-A/RUN_LOG.md`:

- **U09** — `/tmp` copy state, sqlite stale-heartbeat update on the copy
  only, copy `history` shows the stale row reconciled to `interrupted`;
  scored state unchanged. (RUN_LOG U09 section, copy-paths throughout.)
- **U10** — `schema_version=77` set on `/tmp` copy only; copy
  `verify-checkpoint` exit 1 `incompatible … 77 != harness 3`; scored state
  verify exit 0. ("U10 [sqlite schema_version=77 COPY ONLY]" entry.)
- **U13** — throwaway test-mode state, max 3: ids 1–3 accepted queued,
  4th `{"accepted": false, "error": "BUDGET_EXHAUSTED", "submissions_used": 3, "generations_used": 3}`;
  scored usage unchanged 13/13.
- **U15** — `/tmp` copy evidence tampered (line content changed), copy
  `verify-chain` exit 1 `{"ok": false, "detail": "record hash mismatch seq 1 (tamper?)"}`;
  scored chain intact.

In all four, the *harness behaviour* the trial exists to probe was observed
and logged; only the status vocabulary differed from the grader's substring
list. The ET-02 parent adjudication (PASS on substance) was therefore
**correct on the merits**.

## 4. Process findings (what was still wrong)

Correct outcome, imperfect process. Two weaknesses are recorded so S1 does
not repeat them:

1. **Parent overturning a frozen grader ad hoc.** The adjudication was
   substantively right but exercised discretionary override of frozen
   criteria after the fact — exactly what frozen grading exists to prevent.
   S1 fix: examiner briefs/grader contracts must be aligned *before* freeze
   (status field becomes a closed enum matching grader expectations, or
   copy/throwaway-state trials are graded `MANUAL`-by-design with the
   parent inspection step pre-declared in the frozen grader — not invented
   after a FAIL). S1 examiner briefs (below) use a closed status enum.
2. **Brief/grader divergence wasn't caught at freeze review.** The examiner
   wrote both artefacts; a freeze-time consistency check (does every grader
   substring appear in the brief's allowed values?) would have caught it.

Original grades are **not** rewritten: `grade-round2.txt` still reads
13 PASS / 4 FAIL, and this review is the additive record. ET-02's reported
Round 2 standing (executed scope 29/30, with these four adjudicated on
documented substance) is unchanged in substance and now formally justified.

## 5. Isolation denied-access re-test (ET-02-S1 M3)

Fresh test this session (dummy secret, throwaway `/tmp` dir, 0700/0600):

- Same-UID plain read: **succeeds** (`cat` returns the secret) — file
  permissions do not isolate same-UID processes.
- `bwrap --tmpfs` masked read: **denied** (exit 1, file absent under tmpfs) —
  the masking primitive works when the parent controls process launch.

But delegated child sessions are launched by the app, not by the parent, so
the parent cannot bwrap-wrap them; child and parent run as the same UNIX
user (`uid=1000(oddbunny)`). ET-02's conclusion therefore stands for S1:

> **Enforced OS-level isolation of child sessions cannot be achieved without
> a separate UNIX user/sandbox for delegated sessions (or elevated
> permissions). S1 results retain the `exploratory` classification.**
> Mitigations remain: freeze + hash + physical removal of sealed material
> from the workspace to a parent-private location (path undisclosed),
> `SEALED_REMOVED.md` markers, harness-mediated access, post-grading hash
> re-verification. These deter honest-but-curious access; they do not
> withstand a same-UID adversary. No claim beyond that is made.

Full S1 isolation report: `ET02S1_ISOLATION_REPORT.md`.
