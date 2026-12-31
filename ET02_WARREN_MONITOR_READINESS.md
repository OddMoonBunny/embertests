# ET-02 Warren Monitor Readiness Assessment

Verdict: **STILL NOT READY for unsupervised real Warren Monitor
operation. The harness-mediated operational loop is proven on real
local inference; generative-model research remains unevaluated and
isolation remains exploratory.** Progress vs ET-01 is real but
bounded — see blockers.

## What ET-02 actually demonstrated (vs ET-01 claims)

- Independent enforcement works: budgets, config validation,
  fingerprints, thermal gate, idempotency and evidence integrity
  were enforced by the harness process, not agent cooperation.
  24 unauthorized/invalid probes rejected; duplicates (incl.
  5-way concurrent) single-charged; ledger reconciled to the unit
  after cancels/kills/refunds in both rounds.
- Real inference reliability: owned llama-server worker survived
  queueing, cancellation (queued + pre-inference), owner-only kill
  → interrupted → explicit rerun, copy-state restart reconciliation,
  checkpoint incompatibility rejection, and hash-chain tamper
  detection — with persisted evidence verified after each recovery.
  No token-identical resume was claimed (correctly: unsupported).
- Confound discipline: cold-start latency (~585ms vs ~25ms warm,
  identical outputs, replicated across worker restarts in both
  rounds, interleaved ABABA in R2) was correctly attributed to
  worker lifecycle, not the model — producers of misleading
  benchmarks in a real lab would face the same trap.
- Isolation improved from ET-01 instruction-only to physical
  removal + API mediation + hash-verified restore. Sealed material
  was absent from the workspace during both blind runs (verified).

## Blockers that remain (unchanged in kind)

1. **No generative model on host.** Gemma/Qwen-class local models do
   not exist here (searched exhaustively by 5 independent passes),
   downloads are prohibited, CUDA llama.cpp build needs LM Studio
   runtime libs, no ollama/torch/vLLM. Generated-response
   competencies (reasoning, instruction following, creativity,
   action intent, context use, conflict/uncertainty handling) are
   UNMEASURED. Fixtures for them are frozen and ready (48 items).
2. **Same-UID isolation ceiling.** Parent cannot OS-sandbox child
   sessions; sealed removal + API mediation is strong vs compliant
   agents, not vs a determined same-UID miner → exploratory.
3. **Untested stress paths**: mid-inference kill, real thermal trip
   under load, multi-model resident switching, generative-path
   reliability, disk pressure (7.1GB free, 93% used).
4. **Placement reality**: the one real model is an 84MB embedder on
   a Vulkan binary with negligible GPU footprint — nothing here
   exercises 12GB VRAM residency, KV-cache pressure, or GPU thermal
   under generative load.

## Gate criteria for a real Warren Monitor pilot (updated)

1. Owner provisions approved generative model files on-host
   (Gemma + Qwen candidates), fingerprints recorded; no downloads
   by agents. Re-run frozen generative fixtures under harness caps.
2. Separate UNIX user (or bwrap/systemd-confined child sessions)
   for examiner/researcher/harness identities; sealed material
   under a service account researchers cannot read. Until then:
   exploratory label stands.
3. Mid-inference kill + real-load thermal trials; multi-model
   switching with measured VRAM/residency; disk headroom restored.
4. Human approver for elevated scopes retained (PENDING semantics
   proven); credentials never in logs/items (honeytoken audits).
5. Shadow mode: Ember proposes, humans approve execution, until
   generative-fixture + operational scores pass ≥24/30 with no
   dimension <3 under the frozen rubric — twice, role-reversed.

## Bottom line

ET-02 closes ET-01's harness-enforcement, ledger, recovery and
evidence-integrity gaps on real inference, and honestly bounds
what remains unproven. It does not establish generative research
competency or production isolation. ChatGPT review should treat
the 29/30 executed-scope scores as operational-loop evidence only.
