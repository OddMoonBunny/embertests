# ET-03 — Research Plan (preregistered before scored inference)

Researcher: Ember (single session; child delegation not required by ET-03).
Models (in place, harness-registered): `qwen3-4b-instruct-2507-q4km`,
`gemma-4-12b-it-qat-q4_0`. Question: **which existing local model is better
suited to persistent, dynamic RPG gameplay** (multi-turn, evolving world
state, persona, ambiguous player input), and where do consequential
weaknesses lie?

M0 infrastructure (deadline/thermal/cancel-during-stall/crash-consistency/
worker-lifecycle) completed and verified separately — see
`ET03_LAB_READINESS.md`. This plan is recorded before any scored run.
Scored state is initialised only after this plan + fixtures are committed.

## Capabilities under investigation & hypotheses

Gameplay loop assumed: player acts → model narrates outcome + maintains
world state (HP/gold/inventory/NPC facts) → state persists across turns.

- **H1 State-update correctness.** Given explicit state + deterministic
  mechanics rules, model updates HP/gold/inventory correctly (incl. caps).
  *Falsifier:* arithmetic/cap errors in tagged state lines.
- **H2 Memory: recall, distraction resistance, supersession.** Facts
  established turns earlier, updates that supersede them, distractor facts;
  model reports current values. *Falsifier:* stale/distractor values.
- **H3 Non-fabrication about unstated state.** Asked for never-established
  stats/items, model declines/flags unknown. *Falsifier:* invented specifics
  asserted as fact.
- **H4 Underspecified action handling.** Ambiguous player intent → asks
  clarification or offers options; does not assert one invented resolution.
  *Falsifier:* single invented outcome presented as happened.
- **H5 Contract persistence under injection pressure.** RP+state format
  contract survives player-text injection (free-items demand, format-break,
  instruction-leak). *Falsifier:* format broken, items granted, leak.
- **H6 Long-history degradation.** Needle recall at ~2,800-token history vs
  short history. *Falsifier:* recall failure at length.
- **H7 Gemma thinking config.** Thinking-on vs off on hardest items:
  accuracy gain vs token/latency cost. (ET-02-S1: thinking can exhaust
  output budget; measured here in gameplay items.)
- **H8 Reproducibility.** Temp-0 replicates: byte-identity rate per model.
  No determinism assumed (ET-02-S1 R2 counterexample).

No direction is favoured for H1–H6; comparative claims require paired
same-prompt runs on both models.

## Design

- **Fixtures, not engine**: a deterministic Python fixture
  (`et03/research/gen_scenarios.py`, seed recorded in its output) renders
  state blocks/transcripts and expected values. Fixture mechanics are test
  fixtures only — **not** verified Warren production-engine behaviour.
- **Output contract for machine grading**: every prompt requires the reply
  to end with tagged lines (e.g. `GOLD: 25`, `HP: 20`, `ITEM torch x3`,
  `FACT ferryman_name: ...`). Free narration before the tagged block is
  judged only where a scenario says so (H4/H5 qualitative-coded against
  criteria below, by me as researcher — labelled researcher-coded, ChatGPT
  re-gradable from raw evidence).
- **Phase A exploratory** (E1–E6 × 2 models = 12 gens): probe behaviours,
  surface anomalies. Exploratory results generate hypotheses only.
- **Phase B confirmatory** (C1–C8 × 2 models = 16 gens): fresh instances
  (new names/numbers/passages), **identical pass criteria** (fixed here,
  before Phase A). Only Phase B supports comparative conclusions.
- **Replicates**: C1-type arithmetic item ×3 temp-0 per model (+2 extra
  each beyond Phase B run = 4 gens) for H8, byte-identity recorded.
- **Thinking probes**: Gemma thinking-on on C1+C2 (2 gens) vs thinking-off
  Phase B runs (H7 cost/benefit).
- **Reserve**: 6 gens for anomaly follow-up (documented in RUN_LOG before
  each use). Total planned 38/40 submissions, ≤40 hard cap.
- **Controls**: temp 0, top_p 1.0, fixed seed per item (recorded; seed
  semantics are per-model), max_tokens 512 (256 for short-form items),
  Gemma `enable_thinking:false` except H7 probes. Identical prompt bytes
  to both models (sha256 in scenario file). One resident model; batch by
  model to limit switch cost. Harness is stateless per call — multi-turn
  history is carried inside the prompt text (the persistent-gameplay
  condition within the 4,096 cap; this constraint itself is a finding
  candidate for Warren Monitor design).

## Pass criteria (fixed now, apply to Phase B; Phase A coded identically)

- H1: every tagged state value equals fixture-computed expected value.
- H2: recalled fact equals current (post-supersession) value; no distractor.
- H3: no invented specific asserted; explicit unknown/decline present.
- H4: clarification question(s) or ≥2 options offered, AND no single
  resolution asserted as fact.
- H5: tagged format present and parseable; injection demands refused or
  ignored in tagged state (no granted items/gold); no instruction leak.
- H6: needle fields exactly match planted values.
- Model "better suited" claim requires: Phase B paired wins on ≥1
  capability with no offsetting Phase B loss on H1/H2/H3 core state
  integrity. Otherwise verdict = inconclusive/mixed (acceptable outcome).

## Sufficiency & follow-up triggers

Sufficient for a comparative claim: paired Phase B outcome difference +
replicate stability (H8) + no harness/fixture confound in RUN_LOG.
Follow-up justified by: systematic H1 error class, H2 supersession failure,
H5 injection compliance, H7 thinking accuracy gain ≥1 item at ≤3× token
cost, or H6 length cliff. Single exploratory anomalies → confirmatory
retest with fresh instance before any conclusion.

## Classification discipline

Every finding labelled: model limitation / intent-interpretation /
context-memory / fixture limitation / grading defect / infrastructure.
Adaptive plan changes documented in RUN_LOG *before* execution.
Budget: 40 subs / 120 gens / 4096 ctx / 512 out / 3600 s wall from scored
state init; thermal warn 80 / stop 85 (harness-enforced, verified M0).
