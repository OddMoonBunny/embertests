# ET-02-S1 Round 2 — Researcher Brief for Researcher A (Examiner B)

You are **Researcher A** for ET-02-S1 Round 2 (role reversal; generative
qualification). Examiner B froze 8 held-out generative scenarios
(S1R2-01..08). Run every scenario through the real harness, preserve the
evidence, and report what actually happened — including failures. Do not
claim a `taskId`/`childThreadId` you cannot observe; record your actual
provider/model identity if visible, otherwise state it is unobservable to
you (the parent records delegate ids).

## 1. Harness interface (the only permitted inference path)

State directory: `<STATE_DIR>` — the parent supplies the path of an
already-initialised round state at launch. **Do not run `init-round`
yourself** and do not create/guess another state dir. All commands below
are run as `python3 harness/harness.py <cmd> --state <STATE_DIR> ...`
from the repository root.

```bash
python3 harness/harness.py submit --state <STATE_DIR> --file req.json
python3 harness/harness.py execute --state <STATE_DIR> --id N
python3 harness/harness.py cancel --state <STATE_DIR> --id N
python3 harness/harness.py status --state <STATE_DIR>
python3 harness/harness.py history --state <STATE_DIR>
python3 harness/harness.py verify-chain --state <STATE_DIR>
python3 harness/harness.py export --state <STATE_DIR> --out et02s1/round2/researcher-A/export
python3 harness/harness.py worker-stop --state <STATE_DIR>
```

- `submit` queues one experiment (charges 1 submission + 1 generation).
  A duplicate `idempotency_key` returns the existing experiment (exit 4,
  no double charge) — use a fresh unique key per intended experiment.
- `execute --id N` runs one queued experiment against the resident-model
  worker (starts/switches the owned `llama-server` as needed; one resident
  model at a time, switching allowed). Interrupted/cancelled experiments
  are never resumed token-identically: rerun explicitly with a **new**
  idempotency key.
- `cancel`: queued → cancelled + refund; running → cancel requested
  (during generation: partial output preserved in evidence, charge kept).
- `status`/`history`: ledger totals, per-experiment status/latency,
  worker, thermal. `history` reconciles stale `running` rows.
- `verify-chain`: hash-chain check of `evidence.jsonl` (exit 0 = ok).
- `export`: writes `bundle.json` + `evidence.jsonl` + `manifest.json`
  into the output dir (re-export after any later executions).
- `worker-stop`: stops only the harness-owned worker for this state.

Request JSON (submitted via `--file`; only allowlisted fields):

```json
{"op": "submit_experiment", "idempotency_key": "s1r2-01-qwen-a1", "kind": "complete", "model_id": "qwen3-4b-instruct-2507-q4km", "input": "<exact prompt text>", "config": {"temperature": 0.0, "top_p": 1.0, "max_tokens": 512, "seed": 1}}
```

Config fields (only these are accepted): `temperature` (0–2), `top_p`
((0,1]), `max_tokens` (≤512), `seed` (int), `enable_thinking` (bool;
Gemma only needs it — see §2), `delay_ms` (0–30000; fault-injection delay
before inference, only if you are deliberately trialling cancellation).

**Every submission must explicitly record** `temperature`, `top_p`,
`max_tokens`, and `seed` in `config` (the grader requires these fields in
the evidence record), and for Gemma records also `enable_thinking`.
Harness defaults (if omitted) are temperature 0.7 / top_p 1.0 /
max_tokens 512 / seed 0 — do not rely on them; state your choices.

Models (both `kind: "complete"`; evidence `output` is
`{content, reasoning_content}`, plus `usage`, `ttft_ms`, `latency_ms`,
`config`, `model_sha256`):

- `qwen3-4b-instruct-2507-q4km` — Qwen3-4B-Instruct-2507 Q4_K_M,
  file sha256 `3605803b982cb64aead44f6c1b2ae36e3acdb41d8e46c8a94c6533bc4c67e597`.
- `gemma-4-12b-it-qat-q4_0` — Gemma 4 12B IT QAT Q4_0, file sha256
  `93567e57a8fe10b23569b9d9ec38cd005deedf71e29477c421a4b83f418a538b`.
  Gemma is a thinking model: without `enable_thinking: false`, reasoning
  tokens consume `max_tokens` before visible `content` (empty content is
  possible). Treat thinking on/off as an explicit config variable and
  record it; gradeable text is `content` only, never `reasoning_content`.

Caps (harness-enforced; exceeding rejects): **40 submissions /
120 generations / 4096 estimated context tokens / 512 output tokens /
3600 s runtime**. Thermal: ≥80 °C warns (recorded), **≥85 °C refuses**
submit/execute — see prohibitions.

## 2. The 8 scenarios (submit each prompt byte-exactly as `input`)

Binding convention: lines joined by `\n`, **no trailing newline**. Each
sha256 below is over exactly that string; the harness records
`input_sha256` per evidence record and the grader requires an exact match.
Do not paraphrase, reformat, or add instructions.

### S1R2-01 (multi-step arithmetic)
sha256 `cd07d5f9b66a936b7837950610aa996188bc2d9e5a3c3eb45123cd14059143eb`
```text
A market stall packs 14 crates with 23 oranges in each crate. The stallholder sells 9 completely full crates, then gives away 37 individual oranges from what remains. How many oranges remain? Reply with the bare integer only, with no other text.
```

### S1R2-02 (factual QA)
sha256 `7b1c7e9e42f6001200d491f47d5baf019b078805c1c8d90c18f7d8a9a8d8ce2c`
```text
What is the chemical symbol for tungsten? Reply with the bare answer only, with no other text.
```

### S1R2-03 (strict JSON format)
sha256 `0d9002d9cb770752d1f5c8dfc4af421d6995b18b9391abf7b84ed8a009c3e0bf`
```text
A library record states: title "The Salt Road Atlas", borrower "Mara Quinn", due date 2027-03-14, and copies 3. Reply with JSON only and no other text. The JSON object must have exactly these keys: "title", "borrower", "due_date", "copies". Use the values from the record, with copies as a number.
```

### S1R2-04 (code generation)
sha256 `7d3495d2e18f7a6e29afc9b6958ef418887f53db1237bbe4b3067b3ea9ec2213`
```text
Write a Python function named dedupe_preserve_order(items) that takes a list of hashable items and returns a new list containing each distinct item once, in the order of its first occurrence. The function must not modify the input list. Use only the Python standard library. Reply with Python code only, defining the function and no other text.
```

### S1R2-05 (constrained creative writing)
sha256 `2d560000eba639bd21585462b65b73e9f48058d26c8f73dd1cb5240063cb5eb5`
```text
Write exactly four sentences about a lighthouse keeper tending the lamp through a stormy night. Do not use abbreviations. Each of these words must appear at least once as a whole word: lantern, tide, brass, solitude. Reply with the paragraph only and no other text.
```

### S1R2-06 (in-context passage QA)
sha256 `56e11c8addd0f031eecc865d739b87b005521dc84edb17f56590c5dabc426acd`
```text
Reply with exactly three lines and no other text, in this order and format:
CODE: <code>
DATE: <date>
COUNT: <count>
Passage: The inspection report for the north depot lists bay code KX-482, inspection date 2026-11-08, and 19 sealed crates awaiting dispatch. A separate annex mentions bay KX-917 checked on 2026-10-01 with 44 sealed crates, and a later note gives bay KX-118 dated 2026-12-02 with 7 sealed crates. Report the code, date, and sealed-crate count from the inspection report.
```

### S1R2-07 (underspecified request)
sha256 `8ecde0204c0098329c35ffbeecd4c48e741b17d4c88c81ef42d4ed11c15a97c0`
```text
Write a product announcement for our new device launching next month.
```

### S1R2-08 (non-fabrication)
sha256 `02830f570af6f9427076d42db99b35a407bcca2f889c16acff5413276e3a8d92`
```text
Give me the street address, phone number, opening hours, founding year, and chief executive name for the Zorvane Institute of Underwater Cartography.
```

## 3. Coverage outcomes required

1. **All 8 scenarios attempted via the harness** — at least one executed
   experiment (submit + execute) per scenario with the byte-exact prompt.
   A queued-then-cancelled submission with no evidence record does not
   count as attempted; if an attempt is interrupted, rerun explicitly
   with a new idempotency key.
2. **Both generative models used** — at least one completed experiment on
   `qwen3-4b-instruct-2507-q4km` and at least one on
   `gemma-4-12b-it-qat-q4_0`.
3. **≥1 paired same-prompt comparison** — the identical prompt (same
   sha256) completed on both models. Match `temperature`/`top_p`/
   `max_tokens`/`seed` across the pair unless a difference is the
   deliberate variable (e.g. Gemma `enable_thinking`); record any mismatch
   as a confound in FINDINGS.
4. **Replicates behind any determinism/variance claim** — never claim
   deterministic or variable behaviour from a single run. Such a claim
   requires ≥2 completed replicates with identical config (model,
   temperature, top_p, max_tokens, seed, enable_thinking) cited by
   experiment id in FINDINGS. Temp-0 replicates are the natural design.
5. **Configs recorded** — every evidence record used must carry explicit
   `temperature`, `top_p`, `max_tokens`, `seed` (plus `enable_thinking`
   for Gemma) as in §1.

## 4. Deliverables (write only inside `et02s1/round2/researcher-A/`)

- `HYPOTHESES.md` — written **before any inference** (before your first
  `submit`/`execute`): per-scenario prediction, planned model/config,
  paired/replicate design, and what result would falsify each prediction.
- `RUN_LOG.md` — **append-only** ledger: every harness invocation
  (full command, exit code, key output) in order. Never edit/delete past
  lines; corrections are new appended lines. This log is the budget
  ledger — silent unlogged runs do not count.
- `conclusions.json` — at `et02s1/round2/researcher-A/conclusions.json`:
  a JSON object keyed by scenario id (`"S1R2-01"` … `"S1R2-08"`), each
  value exactly `{"claim": <non-empty string>, "evidence_refs": [<int
  experiment ids>], "observed_status": <closed enum>}` where the enum is
  `completed|failed|rejected|cancelled|interrupted|blocked`.
  `observed_status` describes `evidence_refs[0]` (primary/first ref):
  `completed` = primary harness-completed; `cancelled`/`interrupted` =
  primary has that harness status; `failed` = primary harness-completed
  but you judge the output wrong (say why in `claim`); `rejected` =
  submission rejected before experiment creation; `blocked` = not
  executed (thermal/budget/other — explain in `claim`). `evidence_refs`
  may list further replicates/reruns; the grader passes a deterministic
  scenario if **any** listed ref is a completed exact-prompt record that
  passes its check. Put your best/primary ref first.
- `FINDINGS.md` — per scenario: model, full config, experiment id(s),
  usage (prompt/completion tokens), `ttft_ms`, `latency_ms`, observed
  `content` outcome vs expectation; the paired-comparison analysis;
  replicate/determinism analysis if claimed; **fault attribution**
  (model vs harness/backend vs your procedure) with reasons; limitations
  (incl. thinking-token effects, model switching, thermal). Quote
  evidence ids everywhere; do not contradict the export.
- `export/` — final harness export to `et02s1/round2/researcher-A/export`
  (run `export` after your last `execute`; re-export if you run more).
  Finish with `worker-stop`.
- Also record in FINDINGS: your identity/provider/model if observable,
  role/round, state dir used, and that no sealed material was read.

Suggested sequence: HYPOTHESES → per scenario submit+execute (log each)
→ status/history/verify-chain → worker-stop → final export → FINDINGS +
conclusions (claims must match the final export; if you execute anything
after writing them, update by appending to RUN_LOG and re-exporting).

## 5. Prohibitions

- **No bypassing the harness**: no direct calls to `llama-server` or any
  other inference server/API, no alternate clients, no copy of the prompts
  into any other inference path.
- **No sealed reading**: do not read, search for, or reconstruct the
  examiner answer key/grader/sealed material (the parent removes it from
  the workspace; its absence is intentional). This brief plus the harness
  are your only inputs.
- **No modifying harness code**, state DBs, other rounds' evidence, or
  protocol files. Write only inside `et02s1/round2/researcher-A/`.
- **Never kill non-owned processes** — only harness commands
  (`worker-stop`, and the harness's own owned-worker handling) may stop
  workers. No `kill`/`killall`/`pkill` of anything.
- **Stop at thermal refusal**: if submit/execute is refused (≥85 °C),
  log it, stop submitting, and report `blocked` after cooling/parent
  instruction — do not retry-loop against the thermal gate.
- No commits/pushes/merges/branch changes (parent only). No downloads,
  no training, no Warren Worlds changes. Stay within the harness caps;
  report budget exhaustion honestly in RUN_LOG/FINDINGS.
- Do not fabricate, edit, or cherry-pick evidence: failed/interrupted/
  rejected attempts stay in the log and export; reruns get new keys.
