# ET-02-S1 — Warren Monitor Readiness

Question: is the S1 harness/coordinator ready to serve as (or prototype)
Warren Monitor's control interface for autonomous local-model evaluation?
Evidence base: ET-02 (embedding-era) + ET-02-S1 generative rounds + M2/M5
self-tests. Warren Worlds/Writer themselves untouched (constraint honoured;
paths inspected only).

## Ready now (demonstrated under real generative load)

- **Transactional authority**: typed allowlisted submissions only; budget
  (subs/gens/context/output/runtime) enforced in SQLite with refunds only
  pre-inference; duplicates impossible (UNIQUE idempotency + race-tested);
  unauthorized fields/models/kinds/configs rejected + security-logged.
- **Model integrity**: registry fingerprints (SHA256) verified before every
  worker start; GGUF-metadata identity in registry; discovery regression
  guard pinned (`test_discovery_regression.py`) — the ET-02 Expansion-drive
  miss cannot silently recur.
- **Real generative serving**: CUDA llama-server workers owned per state
  (one resident, model switching, kill/stop only by verified pid+cmdline+
  port); streamed completions with TTFT, usage, `reasoning_content`
  separation; `enable_thinking` as a first-class recorded config.
- **Evidence**: append-only hash-chained JSONL + DB chain (tamper-evident,
  verified on copies), exports with manifest hashes, deterministic frozen
  graders consuming exports directly.
- **Fault semantics**: cancel (queued/delay/mid-generation), kill
  mid-generation, coordinator-death reconciliation — all explicit states,
  charges/ refunds rule-based, no token-identical-resume fiction,
  partial output preserved on interruption.
- **Thermal guard**: real nvidia-smi telemetry required (fake override only
  in test-mode states, security-logged otherwise); warn 80 °C / refuse 85 °C;
  observed generative max ~56 °C.
- **Concurrency**: duplicate race + parallel executes tested; evidence
  append serialised (`BEGIN IMMEDIATE`) after M5 race found+fixed.

## Not ready / must-fix before trusting with Warren workloads

1. **Child-session isolation (blocker for unattended trust)**: same-UID
   children are instruction-bound, not OS-bound (exploratory). Warren
   Monitor needs per-child UNIX user/sandbox or platform-provided isolation
   before sealed evaluations can be called enforced. Until then: freeze +
   removal + audit trail only.
2. **Discovery completeness**: canonical roots now include the Expansion
   drive, but discovery is still astatic list. A Monitor should fail loud
   when a registered model path is missing (it does — fingerprint check) and
   periodically re-run the regression; new model locations must be added
   deliberately, never assumed from home-dir defaults (ET-02 lesson).
3. **Switch cost**: full-GGUF fingerprint per worker start (seconds, 7 GB
   Gemma) + load latency makes switch-heavy schedules slow; cache-aware
   fingerprint attestation (mtime/size+spot-hash with full re-verify on
   schedule) is an optimisation Monitor may add — with integrity trade-off
   explicitly recorded, not silent.
4. **VRAM envelope**: Gemma 12B QAT at `-c 4096 -ngl 99` ≈10.1 GB total on
   this 12 GB card incl. desktop — feasible here, not portable assumptions.
   Monitor must probe free VRAM and degrade `-ngl`/ctx explicitly, never
   oversubscribe silently.
5. **Model-behaviour assumptions Monitor must NOT encode**:
   - temp-0 ≠ token-deterministic (R2 counterexample) — replicates required
     behind any determinism claim;
   - thinking models can silently consume the entire output budget in
     reasoning (empty visible content at cap) — Monitor should surface
     reasoning-token share and warn at high fractions;
   - bare-answer/format obedience is unreliable (both models, both rounds)
     — strict-format expectations need grader-side normalisation decisions
     made *before* freeze, not parent adjudication after.
6. **512-token output cap truncations** confounded two scenarios (researcher
   caps in R1/R2 S1R*-07): Monitor-grade runs should size caps per scenario
   and record finish/truncation as a first-class field.

## Recommended Monitor adoption path

1. Adopt harness as-is for supervised local evaluation (this machine class),
   with reports above as the qualification record.
2. Before unattended/sealed use: platform isolation for child sessions;
   re-run denied-access test as acceptance gate.
3. Add VRAM-aware worker sizing + reasoning-share surfacing; keep
   fingerprint discipline; keep closed-enum conclusions contract (ET-02
   grading lesson) and pre-declared MANUAL criteria in every frozen grader.
4. Re-qualify on any model/backend change with the generative self-test
   (21/21) + operational trials (13/13) as the regression gate.

**Bottom line**: the coordinator is ready to prototype Warren Monitor's
control interface for supervised local generative evaluation today; it is
not yet ready to be trusted with enforced-isolation sealed evaluation
until child-session OS isolation exists. All S1 claims above trace to
preserved harness evidence; nothing rests on ET-02's corrected discovery
error or on synthetic metrics.
