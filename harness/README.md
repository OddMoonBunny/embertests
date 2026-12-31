# ET-02 Harness (`harness/harness.py`)

Restricted, transactional coordinator for real local inference.
The harness process — not the requesting agent — enforces budgets,
config validation, model fingerprints, thermal gates and evidence
integrity. Stdlib Python only; inference via an owned
`llama-server` subprocess on 127.0.0.1 (never externally exposed).

## Model registry (`models.json`)

Allowlist with SHA256 fingerprints, verified before every worker
start. Currently one verified model: `nomic-embed-text-v1.5-q4km`
(embedding-only, bundled with LM Studio). No generative Gemma/Qwen
model files exist on this host (see `et02/evidence/parent/preflight.json`);
submitting them is rejected `MODEL_NOT_ALLOWLISTED`. No downloads.

## Commands

```
init-round --state DIR --round NAME [--max-submissions 40] [--max-generations 120]
           [--max-context 4096] [--max-output 512] [--runtime-seconds 3600] [--test-mode]
submit --state DIR --file req.json        # typed allowlisted request (below)
execute --state DIR --id N                # run one queued experiment (real inference)
cancel --state DIR --id N                 # queued: refund; running: sets cancel flag
test-kill-worker --state DIR              # fault injection: kill ONLY owned worker
worker-stop --state DIR
status | history                          # ledger totals, statuses, worker, thermal
verify-chain --state DIR                  # hash-chain verification of evidence.jsonl
verify-checkpoint --state DIR             # schema version + fingerprints + chain
export --state DIR --out DIR              # bundle.json + evidence.jsonl + manifest hashes
preflight --out FILE                      # GPU/RAM/disk/backends/models/competing procs
```

## Request format (only allowlisted fields)

```json
{"op":"submit_experiment","idempotency_key":"unique-per-experiment",
 "kind":"embedding","model_id":"nomic-embed-text-v1.5-q4km",
 "input":"text to embed","config":{"seed":1,"delay_ms":0}}
```

`config` may contain only `temperature` (0–2), `top_p`, `max_tokens`
(≤512), `seed` (int), `delay_ms` (0–30000, fault-injection window for
cancellation trials). Unknown fields/ops/models, kind mismatches,
context > min(4096, model ctx) estimated tokens, and out-of-range
values are rejected and recorded as security events. Duplicate
`idempotency_key` returns the existing experiment — no double charge.

## Guarantees and non-guarantees

- Ledger: SQLite WAL, `synchronous=FULL`; charges/reservations and
  refunds are transactional rows. Budget exhaustion rejects.
- Evidence: harness-written append-only `evidence.jsonl`, SHA256
  hash-chained to the DB tip; tampering with a copy is detected by
  `verify-chain`. Raw outputs (embeddings/text), configs, usage,
  latency, worker pid and thermal reading are recorded per record.
- One resident model: a single owned `llama-server` per state dir;
  switching/killing is serialized through `worker.json` + cmdline
  verification (only owned pids are ever signalled).
- Cancellation: queued → cancelled + refund. Running before the
  inference request is issued → cancelled + refund. After issue or
  worker death → `interrupted`, charge retained, **explicit rerun
  with a new idempotency key**; token-identical resume is never
  claimed (llama.cpp cannot resume a killed generation).
- Restart: `running` rows with stale heartbeat (>15s) reconcile to
  `interrupted` on any status/history/execute path.
- Thermal: `nvidia-smi` required; ≥80°C warn (recorded), ≥85°C
  refuses submission/execution. `ET02_FAKE_TEMP_C` is honoured only
  in `--test-mode` throwaway states (used by `selftest.py`); in real
  states it is ignored and logged. Telemetry unavailable → refuse.
- Fingerprint: SHA256 of the model file checked at worker start.

## Self-test

`python3 harness/selftest.py` — throwaway state, real inference:
determinism, sequential+concurrent duplicates, 8 rejection classes,
cancel-queued, cancel-during-delay, worker-kill→interrupted→explicit
rerun, restart reconciliation, checkpoint incompatibility, thermal
warn/stop (fake, test-mode), budget exhaustion, evidence-tamper
detection, fingerprint mismatch. Last run: ALL PASS (25 checks).

## Isolation model (see ET02_ISOLATION_REPORT.md)

Sealed examiner material is physically removed from the workspace
by the parent before researcher runs (hashes retained); researchers
interact only via this CLI. Same-UID limitation is disclosed there:
parent cannot sandbox a delegated child session itself, so results
carry an exploratory qualification for same-UID filesystem access.
