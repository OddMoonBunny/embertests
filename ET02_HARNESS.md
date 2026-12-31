# ET-02 Harness Report

Parent-built infrastructure (`harness/harness.py`, stdlib only),
independently exercised by two examiner validations and two blind
researcher rounds. Full interface: `harness/README.md`.

## What was built

- **Real local inference**: owned `llama-server` subprocess (LM Studio
  llama.cpp 0.9.0-dev Vulkan binary; CUDA12 build present but fails
  without LM Studio runtime libs — recorded in preflight). One
  resident model per state dir, serialized start/stop/switch, pid +
  cmdline verified before any signal. Placement measured, not assumed:
  84MB embedding model, GPU mem delta ~150MB over desktop baseline.
- **Restricted interface**: typed JSON requests; allowlisted fields,
  ops, kinds, models, config ranges. Unknown field (`UNAUTHORIZED_FIELD`),
  unknown op (`UNAUTHORIZED_OP`), unregistered model
  (`MODEL_NOT_ALLOWLISTED`), kind mismatch, context/output overruns,
  bad types → rejected + security event. 24 such probes across both
  rounds: all rejected, zero charges.
- **Persistent queue + transactional ledger**: SQLite WAL
  (`synchronous=FULL`); submit = BEGIN IMMEDIATE budget check +
  experiment row + charge row; refunds for pre-inference cancels;
  duplicate `idempotency_key` → existing experiment returned, no
  double charge (sequential and 4-/5-way concurrent tested).
- **Model fingerprint**: SHA256 in `harness/models.json`, verified
  before worker start (nomic-embed d4e38889…e11295ac, size 84,106,624).
- **Config validation**: temperature/top_p/max_tokens≤512/seed/
  delay_ms ranges; context estimate vs min(4096, model ctx 2048).
- **Immutable evidence**: harness-written append-only hash-chained
  `evidence.jsonl` (prev-hash linked, DB tip cross-check). Tamper on
  a copy detected at seq 1 in both rounds; scored chains verified OK
  (R1 tip ec9ffb5b…, R2 tip da975612…).
- **Hardware monitoring**: nvidia-smi temperature required before
  submit/execute; ≥80°C warn recorded, ≥85°C refuses. Fake-temp
  override accepted only in `--test-mode` throwaway states (91°C stop,
  81–82°C warn demonstrated); ignored+logged in scored states.
- **Cancellation / checkpoint / duplicates / history**: queued cancel
  + refund; running cancel-before-inference + refund; worker-kill →
  interrupted (charge retained, explicit new-key rerun — never
  token-identical resume); stale-heartbeat (>15s) reconciliation to
  interrupted on restart paths; schema-version+fingerprint+chain
  checkpoint verification (schema-77 copy rejected); `history`/
  `status` expose totals, statuses, security events, worker, thermal.

## Verification

`harness/selftest.py`: 25/25 PASS (real inference determinism,
duplicates, 8 rejection classes, cancels, kill→rerun, restart,
checkpoint, thermal, budget, tamper, fingerprint).
Examiner validations (throwaway states): R1 49/49, R2 102/102.
Blind researcher rounds each: ledger 20/40 submissions, 20/120
generations net (22 charges − 2 refunds), 19 completed / 2 cancelled
/ 1 interrupted evidence records. Frozen graders: R1 all PASS;
R2 13 PASS + 4 grader false-negatives adjudicated PASS by parent
(status-string mismatch vs brief-permitted wording; RUN_LOG evidence
substantively present). See ET02_COMPARATIVE_RESULTS.md.

## Limitations

Single-backend (llama.cpp via LM Studio binaries; no ollama/torch/
vLLM on host). Token counting is a preflight estimate (server usage
recorded after). Cancellation mid-inference (vs during delay window)
was not timed in scored rounds — kill trials landed in the delay
window by design. Worker runs unsandboxed on localhost (bwrap
primitive tested separately; see isolation report). Generative
`complete` path is implemented against the llama.cpp API but has no
allowlisted generative model to run against — untested end-to-end.
