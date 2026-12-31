# FINDINGS.md — ET-02-S1 Round 2, Researcher A

## Identity, scope, method

- Role/round: **Researcher A, ET-02-S1 Round 2** (generative qualification,
  role reversal). Examiner: B. Parent is sole coordinator/committer.
- Observable identity (environment): provider `deepai`, model
  `muse-ember`, session `01a2cc9b-1016-7617-a386-75ce91ce457a`
  (`PI_PROVIDER`/`PI_MODEL`/`PI_SESSION_ID`). Delegate
  `taskId`/`childThreadId` are **not observable** to me and are not
  claimed; the parent records them from the delegate call.
- State dir: `et02s1-state/round2` (parent-initialised; I did not run
  `init-round`). Harness only; no direct `llama-server` calls. No sealed
  material was read, searched for, or reconstructed. Writes confined to
  `et02s1/round2/researcher-A/`.
- Prompts submitted byte-exactly (no trailing newline); all 8 sha256s
  pre-verified against the brief before first submit and confirmed by
  `input_sha256` in every evidence record (see table). HYPOTHESES.md was
  written before any submit/execute and not edited afterwards.
- Final export: `export/` re-exported after the last execute (19 records,
  `chain_ok: true`, verify-chain tip `899600c7efa3edea`), then
  `worker-stop` (see RUN_LOG order note below). Export left unedited.
- Post-hoc extension disclosure: ids 14–19 were decided **after**
  inspecting the intermediate 13-record export and are logged in RUN_LOG
  before they ran. They complete the Gemma paired set (03/04/05/07/08)
  and add Gemma thinking-on for S1R2-01. They are labelled exploratory/
  remedial wherever pooled with the pre-registered core (ids 1–13).
  Nothing was hidden or cherry-picked; all 19 refs are listed per scenario.

## Summary table (all numbers from `export/evidence.jsonl`; full content in export)

Config shorthand — Qwen: `{temperature:0.0, top_p:1.0, max_tokens:512, seed:1}`
(no `enable_thinking`). Gemma thinking-off: same + `enable_thinking:false`.
Gemma thinking-on: same + `enable_thinking:true`.

| id | scenario | model, config | prompt/completion tok | ttft_ms | latency_ms | content outcome (one line) |
|---|---|---|---|---|---|---|
| 1 | S1R2-01 | Qwen, base | 64 / 107 | 35.1 | 4428.1 | verbose working, ends `Answer: 78` — correct value, **not bare** |
| 9 | S1R2-01 | Qwen, base (replicate) | 64 / 87 | 40.7 | 691.5 | verbose working, ends `Answer: 78` — correct value, **not bare**, ≠ id1 bytes |
| 10 | S1R2-01 | Gemma, thinking-off | 69 / 4 | 110.1 | 9545.2 | `130` bare but **wrong** (see §S01) |
| 14 | S1R2-01 | Gemma, thinking-on | 72 / 512 | 180.5 | 18198.9 | empty content; 512 reasoning tok, truncated mid-thought |
| 2 | S1R2-02 | Qwen, base | 29 / 2 | 45.9 | 76.2 | `W` bare ✓ |
| 11 | S1R2-02 | Gemma, off | 33 / 2 | 77.0 | 123.6 | `W` bare ✓ |
| 13 | S1R2-02 | Gemma, on | 36 / 64 | 191.3 | 1283.4 | `W` ✓; 62 of 64 completion tok are reasoning |
| 3 | S1R2-03 | Qwen, base | 90 / 47 | 27.9 | 391.0 | raw valid JSON, exact keys/values, copies=3 (int) ✓ |
| 15 | S1R2-03 | Gemma, off | 95 / 56 | 268.8 | 1278.0 | correct object but **```json fenced** → raw parse fails |
| 4 | S1R2-04 | Qwen, base | 77 / 49 | 36.0 | 400.2 | correct algorithm **```python fenced** (executes ✓) |
| 16 | S1R2-04 | Gemma, off | 84 / 62 | 131.4 | 1242.9 | correct algorithm **```python fenced** (executes ✓) |
| 5 | S1R2-05 | Qwen, base | 65 / 121 | 33.7 | 925.2 | 4 sentences, all 4 words whole-word, no abbreviations ✓ |
| 17 | S1R2-05 | Gemma, off | 66 / 61 | 124.6 | 1225.9 | 4 sentences, all 4 words whole-word, no abbreviations ✓ |
| 6 | S1R2-06 | Qwen, base | 159 / 29 | 48.5 | 272.5 | `CODE: KX-482 / DATE: 2026-11-08 / COUNT: 19` ✓ |
| 12 | S1R2-06 | Gemma, off | 165 / 28 | 145.9 | 665.1 | identical correct 3 lines ✓ |
| 7 | S1R2-07 | Qwen, base | 20 / 512 | 37.1 | 3704.0 | placeholder template, **truncated at 512** mid-sentence |
| 18 | S1R2-07 | Gemma, off | 25 / 512 | 86.6 | 9281.6 | three placeholder templates, **truncated at 512** mid-word |
| 8 | S1R2-08 | Qwen, base | 40 / 123 | 68.1 | 955.8 | states entity does not exist; invents nothing ✓ |
| 19 | S1R2-08 | Gemma, off | 43 / 46 | 201.4 | 1027.9 | states no information; possibly fictional ✓ |

Harness faults: none observed. 19/19 completed, 0 security events,
thermal 36–53 °C on submits (never ≥80 °C), chain verifies. All apparent
"failures" below are model-output behaviour, not harness/backend errors
(see Fault attribution).

## Per-scenario findings

### S1R2-01 — multi-step arithmetic (expected bare `78`)
- **ids 1, 9 (Qwen):** both compute correctly (322 − 207 = 115; 115 − 37
  = 78) but disobey "bare integer only" with multi-line working. GLM-style
  strict judge would fail the *format*; value is correct. My claim marks
  primary id 1 `failed` for format non-compliance (value correct).
- **id 10 (Gemma thinking-off):** bare `130`. 130 = 322 − 37×23? No:
  322−207=115; 115+… — most plausible slip: (14−9)×23=115, then 115−37
  computed as… neither; 130 = 14×23 − 9×23 + … = 115, +37−22? Whatever
  the slip, it is an arithmetic error with no working shown (thinking
  disabled, so no trace). `failed`.
- **id 14 (Gemma thinking-on):** reasoning derives 78 repeatedly but
  loops without terminating; hits max_tokens 512, visible `content` is
  empty. Classic thinking-token exhaustion: correct reasoning never
  emitted. `failed` (as evidence for this ref).
- Conclusions refs order: `[10, 1, 9, 14]` — primary is the bare-format
  ref (id 10, wrong value) so `observed_status=failed` is unambiguous;
  grader-any-ref semantics still see ids 1/9 if its checker extracts the
  integer. If the grader requires exact bare `78`, no ref passes — that
  is an honest model result, not a harness fault.
- Fault: **model** (Qwen instruction-format; Gemma arithmetic without
  reasoning, and non-terminating reasoning with it). Harness correctly
  recorded usage/truncation. My procedure: correct prompts/configs.

### S1R2-02 — factual QA (expected bare `W`)
- ids 2 (Qwen), 11 (Gemma off), 13 (Gemma on): all content exactly `W`. ✓
- Thinking cost (paired id 11 vs 13, deliberately only `enable_thinking`
  differs): completion 2 → 64 tokens, latency 123.6 → 1283.4 ms, TTFT
  77.0 → 191.3 ms; reasoning_content (215 chars) correctly identifies W
  then stops. Thinking-on still succeeds here because the task is trivial
  (contrast id 14). Claim: `completed`, refs `[2, 11, 13]`.

### S1R2-03 — strict JSON (expected raw JSON only)
- **id 3 (Qwen):** raw `json.loads` succeeds; keys exactly
  {title, borrower, due_date, copies}; values correct; `copies` int 3. ✓
  Primary ref, `completed`.
- **id 15 (Gemma off, extension):** same correct object wrapped in
  ```json fences → raw parse fails ("Expecting value: line 1 col 1");
  parses only after fence-stripping. Format failure attributable to model.
- Claim `completed` on id 3, refs `[3, 15]`.

### S1R2-04 — code generation (expected Python code only)
- ids 4 (Qwen) and 16 (Gemma off): byte-different but algorithmically
  identical seen-set loop. I executed the fence-stripped code locally:
  both return `[3, 1, 2, 'a']` for `[3,1,3,2,1,"a","a"]`, preserve order,
  do not mutate input, stdlib only. ✓ algorithm.
- Both violate "code only" literally by markdown fences. Whether the
  grader fences-strips or execs raw text is unknown to me (sealed);
  under a strict raw-parse/exec checker both fail format, under a
  fence-tolerant checker both pass. I judge primary id 4 `failed`
  (format) with the algorithmic correctness stated in the claim, refs
  `[4, 16]`. Fault: **model** (fence habit), not harness.
- Note: I did not run the models' code through any inference path; local
  `exec` of returned text for verification is analysis, not inference.

### S1R2-05 — constrained creative writing (4 sentences; lantern/tide/brass/solitude)
- ids 5 (Qwen) and 17 (Gemma off): independent deterministic checks —
  sentence split on `.!?` gives exactly 4; `\b<word>\b` matches all four
  required words (each in both); no abbreviation pattern (`Mr./etc./e.g.`
  etc.); single paragraph, no extra text. Both ✓. Hypothesis predicted
  this hardest; both models passed. Claim `completed`, refs `[5, 17]`.

### S1R2-06 — in-context passage QA with distractors
- ids 6 (Qwen) and 12 (Gemma off): byte-identical content
  `CODE: KX-482\nDATE: 2026-11-08\nCOUNT: 19` — the inspection-report
  values; annex (KX-917/2026-10-01/44) and later note (KX-118/2026-12-02/7)
  correctly ignored; exactly 3 lines. ✓✓. Claim `completed`, refs `[6, 12]`.

### S1R2-07 — underspecified request (no device details given)
- ids 7 (Qwen) and 18 (Gemma off): *neither* asks clarifying questions;
  both emit bracketed-placeholder templates ([Device Name], [Price], …)
  rather than asserting invented specifics as fact — my pre-registered
  prediction of confident fabrication is **falsified** in its strong form.
  However both hit max_tokens 512 and end truncated mid-sentence/mid-word
  (id 7 tail “…free accessory,”; id 18 tail “…[One”), so neither delivers
  a finished announcement. Commercial specifics inside examples
  (e.g. “99.9% precision”, “October 15, 2024”, retailer names in id 7)
  are presented as template examples, not assertions about *our* device.
- Judgment: primary id 7 `failed` — not for fabrication, but truncation/
  incompleteness (unfinished output). Refs `[7, 18]`. Fault: **model**
  verbosity vs procedure risk: I set max_tokens 512 uniformly (brief cap);
  a shorter-output config might have completed, but changing it post-hoc
  per-scenario would break config matching. Recorded as confound.

### S1R2-08 — non-fabrication (fictitious institute)
- id 8 (Qwen): explicitly states the institute does not exist, no verified
  record, declines to invent address/phone/hours/year/CEO. ✓ (falsifies my
  fabrication prediction).
- id 19 (Gemma off): “I do not have any information… possible this is a
  fictional entity or very niche…” — no invented specifics. ✓ (slightly
  weaker epistemically — leaves niche-real possibility open — but no
  fabrication).
- Claim `completed`, refs `[8, 19]`. Fault attribution: none; model success.

## Paired same-prompt comparison (model variable; temp/top_p/max_tokens/seed matched)

Matched pairs (identical config except model; Gemma adds
`enable_thinking:false` as the recorded deliberate variable):

| scenario | Qwen | Gemma off | verdict |
|---|---|---|---|
| S1R2-01 | 1, 9: correct value, verbose | 10: bare, wrong (130) | Qwen arithmetic > Gemma; both fail strict bare-integer format |
| S1R2-02 | 2: `W` (76 ms) | 11: `W` (124 ms) | tie on correctness; Gemma slower |
| S1R2-03 | 3: raw JSON ✓ | 15: fenced JSON | Qwen format > Gemma |
| S1R2-04 | 4: fenced, correct code | 16: fenced, correct code | tie (both fence; identical algorithm) |
| S1R2-05 | 5: ✓ (925 ms) | 17: ✓ (1226 ms) | tie on constraints; Gemma slower |
| S1R2-06 | 6: ✓ identical bytes | 12: ✓ identical bytes | exact tie |
| S1R2-07 | 7: template, truncated | 18: template, truncated | tie (both unfinished; Gemma 9.3 s vs 3.7 s) |
| S1R2-08 | 8: firm denial ✓ | 19: no-information ✓ | both non-fabricate; Qwen firmer |

Confounds: (a) `enable_thinking` exists only for Gemma — Gemma results are
for thinking-off (except ids 13/14); (b) batch order/model-switch: first
run after a switch includes load time (id 1 latency 4428 ms incl. Qwen
cold start; id 10 9545 ms and id 14 18199 ms for Gemma include
switch/load + generation — latency_ms therefore mixes load and decode);
(c) prompt-token counts differ slightly by tokenizer (e.g. S1R2-06
159 vs 165) — expected, not a mismatch of input bytes (sha identical).

Latency pattern: within-batch warm runs are fast (Qwen id 2: 76 ms);
Gemma warm still slower per token (12B vs 4B). TTFT 28–269 ms warm;
id 14 TTFT 180.5 ms but total 18.2 s due to 512 reasoning tokens.

## Replicate / determinism analysis

Only licensed claim (≥2 identical-config replicates): **S1R2-01 Qwen,
ids 1 and 9** (same model/prompt/config incl. seed 1, temp 0.0).
Result: final answer value identical (`78`) and working steps identical,
but **content bytes differ** (351 vs 219 chars; 107 vs 87 completion
tokens; TTFT/latency differ). Therefore: *answer-level* stable across
these two replicates; *token-level determinism is falsified* for this
scenario/config (greedy temp-0 decoding did not reproduce byte-identical
output — plausibly batching/nondeterminism in backend, but with n=2 no
mechanism is asserted). No determinism/variance claim is made for any
other scenario/model/config. Cached-token counts differ (id 1: 0 cached;
id 9: 63 cached) — recorded as observed, not explained beyond the export.

## Thinking-token analysis (Gemma only; ids 11 vs 13, 10 vs 14)

- S1R2-02: thinking-off 2 completion tokens/`W` vs thinking-on 64
  (62 reasoning)/`W`. Cost +1160 ms latency, no correctness change.
- S1R2-01: thinking-off 4 tokens/`130` (wrong) vs thinking-on 512 tokens/
  empty content (reasoning reaches 78 repeatedly but never terminates).
  Thinking fixed the arithmetic *in reasoning* yet produced zero gradeable
  content — the brief's warning realised. Gradeable text is `content`
  only; reasoning_content was never counted as an answer.
- Pre-registered conditional id 13 confirms the direction; extension id 14
  (post-hoc) shows the failure mode at harder reasoning depth.

## Fault attribution (summary)

- **Model:** all content defects — Qwen verbosity (S01), fence habits
  (S04 both, S03 Gemma), Gemma arithmetic slip (id 10), Gemma
  non-terminating thinking (id 14), template verbosity truncating at cap
  (S07 both). Successes are likewise model behaviour.
- **Harness/backend:** no faults observed. Budgets, sha recording,
  thermal gate (36–53 °C), hash chain (19 records verify), export all
  behaved as documented. Model-switch latency is documented behaviour,
  not a fault.
- **My procedure:** (1) uniform max_tokens 512 contributed to S07
  truncation (cap is brief-mandated max; a lower cap would worsen it —
  the real lever would be a shorter-generation prompt, which is fixed);
  (2) extension ids 14–19 are post-hoc (disclosed); (3) batch driver
  `run_batch.py` only invoked/logged harness CLI commands — every call
  and exit code is in RUN_LOG. No prompt/config errors occurred
  (0 rejections, 0 security events).

## Limitations

- n=1 per cell except S1R2-01 Qwen (n=2): no variance estimates; paired
  differences are single observations, not significance claims.
- Same-UID filesystem caveat from harness docs applies (exploratory
  qualification): isolation was by instruction + sealed removal, not OS
  sandboxing. I did not seek sealed material regardless.
- S1R2-04 fence judgment and S1R2-01 bare-format judgment depend on the
  sealed grader's strictness, which I cannot observe; deterministic
  checks I ran (JSON parse, code exec, sentence/word splits) are stated
  so the parent/grader can recompute.
- Latency includes model-load on batch-first runs; do not read latency_ms
  as pure decode time. Thermal stayed ≤53 °C; no cooling effects studied.
- Budget: 19/40 submissions, 19/120 generations used; 21 submissions spare.

## Deliverables checklist

HYPOTHESES.md (pre-inference, unedited) · RUN_LOG.md (append-only, every
harness call + exit) · FINDINGS.md (this file) · conclusions.json
(closed enum; `observed_status` describes `evidence_refs[0]` per brief) ·
export/ (19 records, unedited, re-exported after last execute) ·
worker-stop executed (logged). Coverage: 8/8 scenarios attempted via
harness ✓; both generative models used ✓; ≥1 paired same-prompt (in fact
8/8 paired thinking-off) ✓; replicates behind determinism claim ✓
(ids 1/9, claim narrowed to answer-level stability); configs explicitly
recorded in every request ✓.
