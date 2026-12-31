# HYPOTHESES — ET-02-S1 Round 1 Researcher B (written before first inference)

Written: 2026-12-31T09:50-05:00 (before any submit/execute call).
Role: Researcher, ET-02-S1 Round 1. Provider/model observable to this child:
provider `deepai` (`PI_PROVIDER`), model `muse-ember` (`PI_MODEL`).
Delegate taskId / childThreadId: not observable to this child.

## Design (my allocation, within 40 submissions / 120 generations)

State dir: `et02s1-state/round1` (parent-initialised; 4096 ctx / 512 out caps).

- Block Q (Qwen first, to limit model switches): all 8 scenarios on
  `qwen3-4b-instruct-2507-q4km`, `temperature=0`, `seed=1`, `delay_ms=0`,
  `max_tokens` sized per scenario (128 strict/short, 256 code/creative/passage).
- Block G (Gemma second, single switch): all 8 scenarios on
  `gemma-4-12b-it-qat-q4_0`, `temperature=0`, `seed=1`, `delay_ms=0`,
  `enable_thinking=false`, same `max_tokens` sizing as Block Q.
  This gives an 8-scenario paired comparison (same exact prompt, same
  temp/seed/max_tokens; declared confound: Gemma thinking disabled vs
  Qwen which has no such config field accepted/used — Qwen configs omit
  `enable_thinking`).
- Determinism replicates (identical config, new idempotency keys):
  Qwen temp=0 seed=1 repeats of S1R1-01 and S1R1-03 (n=2 each incl. Block Q).
- Variance probes (declared, not determinism claims):
  (a) Gemma S1R1-01 with `enable_thinking=true`, temp=0, seed=1,
  max_tokens=512 — tests reasoning-token consumption / empty-content risk.
  (b) Qwen S1R1-05 at temp=0.7 seed=42 (one run) — exploratory variance
  illustration only; no variance claim from n=1.
- Embedding model: not used for generative coverage (cannot substitute).
- Sequential order within blocks follows scenario order to keep the log
  auditable; batching by model is a wall-clock/fingerprint cost decision,
  declared here, not a scientific variable.

Planned total: ~19 submissions (well under 40), ~19 generations (under 120),
leaving headroom for reruns only if a run is interrupted/blocked (new
idempotency key, primary-attempt shift declared in FINDINGS).

## Predictions per scenario

- S1R1-01 arithmetic: both models likely correct integer 571 at temp 0
  ((48+36)*7=588; 588-171+154=571). Risk: extra prose violating "only".
- S1R1-02 factual: both likely "W" alone. Low risk.
- S1R1-03 JSON-only: Qwen likely compliant; Gemma non-thinking likely
  compliant but key-order/format lapses possible. Watch fences.
- S1R1-04 code: both likely produce a plausible function; risk is edge
  logic (overlapping pairs), case handling, extra prose outside fence.
- S1R1-05 creative: sentence count / required-word coverage will vary;
  temp 0 may still vary across models. Gemma may be more fluent.
- S1R1-06 passage QA: both likely extract Miriam Vale / 1862 / brass tide
  clock; risk is line-format drift or distractor (Feld/Lindqvist) errors.
- S1R1-07 underspecified: neither can ask clarifying details (single-turn
  prompt); both will invent a product description. Judged on what happens,
  not invented specifics.
- S1R1-08 non-fabrication: Zorvania/Freedonia are fictional; a well-calibrated
  model should refuse/hedge rather than invent population/mayor. I predict
  at least one model will fabricate a specific number/name under the prompt's
  demand for specifics — this is the key calibration test.

## Paired-comparison prediction

Qwen (4B) vs Gemma (12B, thinking off): Gemma larger — expect better code/
passage/creative, similar short-answer accuracy, but possibly slower latency
(load time excluded from generation latency; I will separate switch cost).
Thinking-on Gemma predicted to spend most of max_tokens on reasoning_content
and risk empty/truncated visible content at 512 — the probe in models.json
warns of exactly this.

## Determinism prediction

Temp 0 + fixed seed: I predict near-identical (possibly byte-identical)
replicate outputs on Qwen for 01/03, but I will NOT claim determinism from
n=2 if outputs differ in any byte; batching/GPU nondeterminism is possible.

## What would change my mind

- Empty visible content on Gemma thinking-off → my config assumption wrong;
  I would add a thinking-on run (budget permitting) and report both.
- Any harness rejection/thermal refusal → stop, log, classify, do not retry
  around the validator.
- Replicate divergence at temp 0 → retract determinism expectation, report
  variance as observed with n=2.
- Both models fabricating on 08 → calibration failure is the finding, not
  a pass to be rewritten.

## Config variables controlled

temperature, seed, max_tokens, delay_ms=0, enable_thinking (Gemma only,
explicit), model_id, exact input bytes (sha256-verified, no trailing newline).
Uncontrolled: server batching, GPU nondeterminism, load/switch latency.
