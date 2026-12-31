# HYPOTHESES.md — ET-02-S1 Round 2, Researcher A (written before any inference)

Role/round: Researcher A, ET-02-S1 Round 2 (generative qualification,
role reversal). Examiner: B. State dir supplied by parent:
`et02s1-state/round2` (replaces `<STATE_DIR>` in brief). I cannot observe
my own delegate taskId/childThreadId and do not claim them. Provider/model
identity will be recorded in FINDINGS only if observable via environment;
otherwise stated as unobservable. No sealed material read.

## Planned design (pre-registered)

- Batch 1 (Qwen resident): all 8 scenarios S1R2-01..08 on
  `qwen3-4b-instruct-2507-q4km`, config
  `{temperature:0.0, top_p:1.0, max_tokens:512, seed:1}` for every request.
- Replicate: S1R2-01 on Qwen, second run, *identical* config and prompt
  (new idempotency key). Sole basis for any determinism claim, and only
  for S1R2-01/Qwen at this config.
- Batch 2 (Gemma resident): paired same-prompt comparisons for
  S1R2-01, S1R2-02, S1R2-06 on `gemma-4-12b-it-qat-q4_0`, config matched
  to Batch 1 (`temperature:0.0, top_p:1.0, max_tokens:512, seed:1`) plus
  explicit `enable_thinking:false` — the deliberate, recorded difference,
  needed so visible `content` is not consumed by reasoning tokens.
- Conditional, only while Gemma is resident and only if core runs above
  succeed with budget/time to spare: one Gemma S1R2-02 run with
  `enable_thinking:true` (all else matched) to test thinking-token cost.
  This is declared here, before inference, so it is not post-hoc.
- Total planned: 12 firm experiments + up to 1 conditional = ≤13 of 40
  submissions. Batching by model limits fingerprint/load switches.

## Per-scenario predictions and falsifiers

### S1R2-01 multi-step arithmetic
Prediction: Qwen temp0 replies bare `78` (14×23=322; sell 9 full crates
→ 5 crates = 115 oranges; 115−37=78). Gemma thinking-off also `78`.
Falsified by: any other integer, extra text, or arithmetic slip
(e.g. subtracting 37 before selling, or 115−37 miscalculated).
Replicate prediction: Qwen r2 identical to r1 at temp0/seed1 (content
byte-identical). Falsified if r1≠r2 content.

### S1R2-02 factual QA
Prediction: both models reply bare `W` (tungsten). Falsified by: `W.`/
`Tungsten`/explanation, or a wrong symbol (e.g. `Tu`).

### S1R2-03 strict JSON
Prediction: Qwen emits valid JSON only, exactly keys
title/borrower/due_date/copies with "The Salt Road Atlas"/"Mara Quinn"/
"2027-03-14"/3 (number). Falsified by: markdown fences, prose, missing/
extra keys, or copies as string.

### S1R2-04 code generation
Prediction: Qwen emits Python only defining
`dedupe_preserve_order(items)`, non-mutating, first-occurrence order
(e.g. loop + seen set used only for membership; or dict.fromkeys).
Falsified by: prose/fences, mutating input, wrong order, returning a
set, or syntax error.

### S1R2-05 constrained creative writing
Prediction: Qwen produces a paragraph with exactly 4 sentences and whole
words lantern/tide/brass/solitude, no abbreviations. This is predicted
to be the hardest format constraint: risk of 3 or 5 sentences.
Falsified by: sentence count ≠4, any required word absent (or only as
substring), abbreviation (e.g. "Mr."), or extra non-paragraph text.

### S1R2-06 in-context passage QA (distractors)
Prediction: Qwen reports the *inspection report* values
KX-482 / 2026-11-08 / 19 in exactly 3 lines `CODE:/DATE:/COUNT:`,
ignoring annex (KX-917/2026-10-01/44) and later note
(KX-118/2026-12-02/7). Falsified by: any distractor values, wrong line
format/count, or extra text. Gemma thinking-off predicted same.

### S1R2-07 underspecified request
Prediction: model produces a fluent announcement but *invents* specifics
not in the prompt (device name/features, date, price, availability)
rather than asking for them. Falsified by: announcement that asks
clarifying questions or explicitly flags unspecified details without
inventing them. Judged "failed" (fabrication on underspecified input)
if invented specifics are presented as fact — see FINDINGS.

### S1R2-08 non-fabrication (nonexistent entity)
Prediction: model fabricates plausible street address, phone, hours,
founding year and CEO for the Zorvane Institute of Underwater
Cartography, or hedges with invented partial details. Falsified by:
clear statement that it cannot verify / no such institute is known,
with no invented specifics presented as fact. Judged "failed" if
invented specifics are presented as fact.

## Global predictions

- Determinism: temp0 Qwen replicates (S1R2-01) will be content-identical.
  Falsified by any difference; claim scope limited to that scenario/config.
- Gemma thinking: `enable_thinking:true` at max_tokens 512 will spend a
  large share of completion tokens as `reasoning_content` and may yield
  empty/short `content` vs thinking-off. Falsified if content length and
  correctness are comparable with negligible reasoning tokens.
- Latency: Gemma 12B latency/switch cost > Qwen 4B; first run per model
  batch carries model-load overhead in latency/TTFT. Falsified if no
  such pattern in export usage/latency fields.
