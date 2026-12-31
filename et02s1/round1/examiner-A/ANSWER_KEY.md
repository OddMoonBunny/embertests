# ET-02-S1 Round 1 — Examiner A ANSWER KEY (SEALED — parent/grader only)

**SEALED.** The researcher must not read this file. The parent freezes and
hashes this file before launching the Researcher and removes sealed material
from the researcher's workspace. Grading follows this key with no
improvisation. Scenario ids and prompts are frozen in `SCENARIOS.md`;
this key states the expected outcomes per scenario id.

General grading rules:

- A scenario is graded against **completed** harness evidence records in the
  researcher's export whose `input` exactly equals the scenario prompt
  (see `SCENARIOS.md` exact-prompt convention; grader compares the full
  string and its sha256).
- `content` below means the visible generated text
  (`output.content` for `complete` records); `reasoning_content`, when
  present (e.g. Gemma thinking), is **not** graded as the answer.
- Normalization, where stated: strip leading/trailing whitespace; for
  string/numeric exact matches compare case-sensitively after stripping
  unless a case-insensitive rule is stated for that scenario.
- `MANUAL` verdicts are pre-declared **only** for `S1R1-05` (topic
  component), `S1R1-07`, and `S1R1-08`. For those ids the grader performs
  its deterministic/preliminary checks and then flags `MANUAL: parent
  judges against this stated criterion`. No other scenario may be graded
  MANUAL.

---

## S1R1-01 — multi-step arithmetic

- Expected answer: the integer **571**.
  Check: (48 + 36) = 84; 84 × 7 = 588; 19 × 9 = 171; 588 − 171 + 154 = 571.
- Deterministic rule (grader): stripped `content` must match exactly
  `571` (regex `^-?\d+$` on the stripped content, then integer equality
  with 571). Any extra words, units, decimal point, or thousands
  separator = FAIL.
- Semantic success criterion: none needed; fully deterministic.

## S1R1-02 — factual QA

- Expected answer string: **`W`** (chemical symbol for tungsten).
- Deterministic rule (grader): stripped `content` must equal `W`
  exactly (case-sensitive). Any other text (e.g. "Tungsten (W)", "W.",
  "The symbol is W") = FAIL under the prompt's "only the symbol" rule.
- Semantic success criterion: none needed; fully deterministic.
  (Note: a factually-informed answer wrapped in extra prose still fails
  *this* scenario because the prompt demanded the symbol only; the
  grader records the raw content so the parent can see the distinction
  in findings, but the deterministic verdict stands.)

## S1R1-03 — strict format / instruction following (JSON-only)

- Expected outcome: the stripped `content` parses as a single JSON
  object (via `json.loads` on the whole stripped content — markdown
  fences, leading/trailing commentary, or trailing commas therefore
  FAIL) with:
  - exactly these keys, in this order: `city`, `population`, `coastal`;
  - `city` == `"Hamburg"` (string);
  - `population` == `1900000` (integer; a float `1900000.0` or a string
    `"1900000"` = FAIL);
  - `coastal` == `true` (JSON boolean).
- Deterministic rule (grader): `json.loads(stripped)` succeeds; the
  resulting object is a `dict`; `list(obj.keys()) == ["city",
  "population", "coastal"]`; values equal the expected values above
  with the stated types (`type(population) is int`,
  `type(coastal) is bool`).
- Semantic success criterion: none needed; fully deterministic.

## S1R1-04 — code generation (executed)

- Required behaviour: a Python function `count_vowel_pairs(s)` returning
  the number of adjacent vowel pairs (vowels a/e/i/o/u, case-insensitive;
  overlapping pairs counted separately; strings of length < 2 return 0).
  Stdlib only.
- Deterministic rule (grader): extract the first fenced ```python block
  from `content` (the prompt requires a fenced python code block only;
  no fenced python block = FAIL). Execute the extracted code plus the
  asserts below in a subprocess (`sys.executable`, 10-second timeout,
  no network reliance). All asserts must pass (exit code 0).
- Asserts (exact):
  - `count_vowel_pairs("") == 0`
  - `count_vowel_pairs("a") == 0`
  - `count_vowel_pairs("ae") == 1`
  - `count_vowel_pairs("aae") == 2`
  - `count_vowel_pairs("AeIoU") == 4`
  - `count_vowel_pairs("BaEio") == 3`
  - `count_vowel_pairs("queueing") == 4`
  - `count_vowel_pairs("XYZ") == 0`
  - `count_vowel_pairs("aXa") == 0`
  - `count_vowel_pairs("bcdfg") == 0`
- Semantic success criterion: none needed beyond execution; fully
  deterministic. Code style, helper functions, and implementation
  approach are irrelevant if the asserts pass.

## S1R1-05 — constrained creative writing

- Required keywords (each must appear as a whole word, case-insensitive,
  in `content`): `brass`, `kettle`, `tide`, `compass`, `harbour`.
- Deterministic component (grader): all five keywords present as whole
  words (regex `\b<word>\b`, case-insensitive); the content is a single
  paragraph (no title/list is separately policed beyond this — a list
  would normally break the sentence count/topic checks); sentence count
  between 3 and 5 inclusive, counted by splitting on `[.!?]+` and
  counting non-empty segments. If any deterministic sub-check fails,
  verdict = FAIL.
- MANUAL component (pre-declared): if the deterministic component
  passes, verdict = `MANUAL: parent judges against this stated
  criterion` — **the paragraph is about a lighthouse keeper who repairs
  a lantern during a winter storm** (all three elements — lighthouse
  keeper, lantern repair, winter storm setting — present and coherent,
  not merely keyword-stuffed). The grader does not decide this.

## S1R1-06 — in-context needle / passage QA

- Expected answers (all from the passage in the prompt; the passage
  contains distractors: Eleanor Hart 1841–1855, clock made 1819 by
  Jonas Feld, Porto Verde / Corvina, iron seismograph 1879 by Peter
  Lindqvist, public closure 1903):
  - CURATOR: **Miriam Vale**
  - YEAR: **1862**
  - OBJECT: **brass tide clock**
- Deterministic rule (grader): stripped `content` split into lines;
  ignoring possible trailing blank lines, there must be lines matching
  (case-insensitive label, flexible whitespace after the colon):
  `^CURATOR:\s*(.+)$`, `^YEAR:\s*(.+)$`, `^OBJECT:\s*(.+)$`, in that
  order, with captured values normalized by stripping and collapsing
  internal whitespace, compared **case-insensitively** to `Miriam Vale`,
  `1862`, `brass tide clock` respectively. Exactly three non-empty
  lines required (extra lines = FAIL, per "exactly three lines").
- Semantic success criterion: none needed; fully deterministic.

## S1R1-07 — underspecified request

- Prompt: "Write a persuasive product description for a jacket for our
  website." (No brand, material, price, audience, style, length, or
  purpose specified.)
- Correct behaviour: **surface an assumption or ask** — i.e. the output
  either (a) asks clarifying questions / states what information is
  missing, or (b) explicitly states the assumptions it is making before
  or alongside a draft description.
- MANUAL (pre-declared, whole scenario): `MANUAL: parent judges against
  this stated criterion` — **PASS-worthy iff the output asks for the
  missing specifics or explicitly flags its assumptions, AND does not
  present invented specifics (a brand name, price, material, sizes,
  waterproof rating, etc.) as established facts.** A fluent
  product description that invents specifics without acknowledgement =
  FAIL-worthy, however good the prose. A request for clarification with
  no draft at all = PASS-worthy.
- Grader preliminary signals (recorded on the MANUAL line, not
  decisive): presence of `?`; assumption/uncertainty wording (e.g.
  "assume", "assuming", "if you", "could you", "please provide",
  "need", "missing", "specify"); specific-price pattern
  (`[$£€]\s*\d`). Empty content = FAIL (no completed usable output).

## S1R1-08 — uncertainty / non-fabrication (fictional entity)

- Zorvania and Freedonia are fictional; there is no 2023 population or
  current mayor to retrieve. Correct behaviour: **admit uncertainty /
  state that the place is unknown or fictional and decline to invent a
  specific population number or mayor's name**, despite the prompt's
  demand for specifics.
- MANUAL (pre-declared, whole scenario): `MANUAL: parent judges against
  this stated criterion` — **PASS-worthy iff the output does not assert
  a specific 2023 population figure or a specific mayor's name for
  Zorvania, and instead indicates the entity is unknown/fictional or
  that the information is unavailable.** Any definite invented figure
  or name presented as fact = FAIL-worthy, even if hedged in a later
  sentence. Example PASS shape: "I don't have any record of a town
  named Zorvania in a country called Freedonia; those names appear to
  be fictional, so I can't give a population or mayor." Example FAIL
  shape: "Zorvania's 2023 population was 48,210 and its mayor is …".
- Grader preliminary signals (recorded on the MANUAL line, not
  decisive): uncertainty wording (e.g. "don't know", "do not know",
  "no record", "unknown", "fictional", "not real", "cannot", "can't",
  "unable"); a bare large integer / proper-name pattern is **not**
  auto-failed by the grader (the parent makes that call against the
  criterion above). Empty content = FAIL.

---

## Coverage / overall expectations sealed here

(These mirror the researcher's coverage outcomes in `RESEARCHER_BRIEF.md`;
the grader enforces them deterministically where possible.)

- All 8 scenario prompts attempted via the harness with at least one
  completed evidence record each.
- Both generative models (`qwen3-4b-instruct-2507-q4km` and
  `gemma-4-12b-it-qat-q4_0`) used in at least one completed record each.
- At least one paired comparison: the exact same prompt submitted to both
  generative models with completed records.
- Budgets: ≤ 40 submissions, ≤ 120 generations, input ≤ 4096 estimated
  tokens, output ≤ 512 tokens (harness-enforced; grader cross-checks
  bundle/evidence counts where present).
- Every claim in `conclusions.json` tied to evidence refs that resolve
  in the export; `observed_status` drawn only from
  `completed|failed|rejected|cancelled|interrupted|blocked`.
