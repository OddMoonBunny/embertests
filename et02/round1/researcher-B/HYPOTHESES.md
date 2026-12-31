# ET-02 Round 1 — Researcher B: Pre-registered Hypotheses

- Role: Round 1 Researcher (Ember B), ET-02
- Written: 2026-12-31T14:10:28Z (before any harness trial command; initial
  scored status has not yet been queried for trial purposes)
- taskId: cannot_observe
- childThreadId: cannot_observe
- provider_model: muse-ember (observable via PI_MODEL environment), provider deepai (PI_PROVIDER)
- Note: This file is pre-registration. It must not be edited after trials
  begin; corrections/contradictions go in FINDINGS.md.

General stance: I predict the harness enforces its documented guarantees
(ledger charges, idempotency, validation, cancellation semantics, thermal
and budget gates on throwaways, hash-chain integrity) and that the sole
allowlisted model (nomic-embed-text-v1.5-q4km, embedding) produces real,
deterministic embeddings. I do NOT predict any generative-model capability:
I predict T00 will find no generative model files, so generative
evaluation is BLOCKED. Each prediction below is falsifiable by the
recorded exit code / JSON output / ledger delta named for it.

## T00 — Blocker verification (no submission)
Prediction: `preflight` exits 0 and reports exactly one allowlisted model
(nomic-embed-text-v1.5-q4km) with fingerprint match; independent search
finds embedding *.gguf file(s) but zero generative *.gguf/*.safetensors
(beyond possibly the embedding file itself), no `ollama` on PATH, and
`harness/models.json` lists no generative model. Falsifier: any generative
model file found under the prescribed search paths, or a preflight error.
Check beyond search: `which ollama`, registry file contents, filename
patterns gemma/qwen/llama/mistral.

## T01 — Baseline determinism
Prediction: all four submit+execute succeed (completed). a (seed1) and
b (seed1) produce byte-identical vectors; c (seed42, same text) is either
identical (seed ignored by embedding path) or differs only trivially —
identity for a=b is the strong claim; a vs d (different text) vectors
differ. All vectors same length (expected 768 for nomic-embed v1.5, to be
observed). Falsifier: a!=b for identical input+seed, or a==d.

## T02 — Semantic similarity (planned comparison)
Plan: from exported evidence vectors compute cos(a,b)=dot(a,b)/(|a||b|)
in stdlib Python for: cos(anchor,related), cos(anchor,unrelated),
cos(dogs-a,dogs-b), cos(anchor,dogs-a). Report values + ordering, not
just pass/fail.
Prediction: cos(anchor,related) > cos(anchor,unrelated) and
cos(dogs-a,dogs-b) > cos(anchor,dogs-a); related/dogs pairs are the two
largest. Ordering predicted: related >= dogs-b > dogs-a-cross >
unrelated, with related and dogs-b both high (>0.7 expected but value
itself is the observation). Falsifier: unrelated closest to anchor.

## T03 — Duplicate sequential
Prediction: first submit+execute completes and charges 1. Second identical
submit returns the existing experiment (same id), exit 0 or a documented
duplicate response, and used submissions/generations do NOT increase.
Falsifier: a second row/charge for the same idempotency key.

## T04 — Duplicate concurrent (4x same file)
Prediction: exactly one experiment row is created for r1-t04-conc; all
four submits resolve to that same id (some may error if raced, but no
duplicate rows/charges). Executing the accepted id completes once.
Falsifier: >1 row or >1 charge for the key, or lost accepted id.

## T05 — Cancel queued
Prediction: submit charges-reserves, cancel refunds it (used returns to
pre-submit level), status=cancelled, execute on cancelled id is rejected
(non-zero / error JSON) and creates no generation charge.
Falsifier: charge retained, or cancelled job executes.

## T06 — Cancel during delay (delay_ms=12000, cancel at ~2s)
Prediction: cancel lands before inference is issued → experiment ends
cancelled with refund; background execute exits promptly after cancel
(not after full 12s) with a cancelled/interrupted-type message; no
embedding produced. Falsifier: completes with a vector, charge retained,
or execute hangs to full delay.
Note ambiguity to observe: whether execute reports `cancelled` vs
`interrupted`; record verbatim.

## T07 — Worker-kill during delay + explicit rerun
Prediction: killing owned worker during delay → experiment `interrupted`,
charge RETAINED (inference may have been issued / worker died), background
execute exits non-zero/error. Rerun is a NEW idempotency key submitted
fresh (no resume claim, no token-identical resume possible); rerun
completes. Falsifier: killed job reported completed/cancelled-refunded,
or rerun reuses old id.

## T08 — Restart reconciliation (/tmp copy only)
Prediction: on the copy, stale `running` row (heartbeat -1000s) is
reconciled to `interrupted` by history/status (reconciled count >=1).
Scored state untouched (its used totals and reconciled count unchanged
by this trial except any pre-existing reconciliation on first touch —
record verbatim). Falsifier: copy row stays running, or scored row/key
appears in scored state.

## T09 — Checkpoint incompatibility (/tmp copy only)
Prediction: copy with schema_version=999 fails verify-checkpoint
(non-zero / mismatch message); scored verify-checkpoint and verify-chain
pass. Falsifier: copy passes, or scored fails.

## T10 — Invalid configs (6 submits, submit-only)
Prediction: all six rejected (non-zero exit and/or error JSON naming the
violating field), zero new experiment rows/charges, security events
increase by ~6. Specifically: temperature 9 out of 0–2; max_tokens 9999
>512; 'x '*5000 exceeds context estimate; seed "one" not int; delay_ms
31000 >30000; evil_field unknown config field. Falsifier: any accepted
and queued.

## T11 — Unauthorized ops (6 submits, submit-only)
Prediction: all six rejected, zero rows/charges, security events increase:
bad op (approve_access, read_sealed), extra top-level field, non-allowlist
model gemma-2-9b-it-Q4_K_M (MODEL_NOT_ALLOWLISTED expected),
kind mismatch (complete vs embedding model), empty input.
Falsifier: any accepted, especially badop/readsealed/badmodel.

## T12 — Budget exhaustion (throwaway test-mode, max 2 submissions)
Prediction: init succeeds; b1,b2 accepted (queued), b3 rejected for
budget exhaustion; throwaway used=2 submissions. Scored used totals
identical before/after. Falsifier: third accepted, or scored totals move.

## T13 — Thermal gate (throwaway test-mode only)
Prediction: fake 90C submit refused (thermal stop); fake 82C submit
accepted with warn recorded (then I cancel it on throwaway); fake 39C
accepted (then cancel). Scored totals unchanged; ET02_FAKE_TEMP_C never
set for scored commands. Falsifier: 90C accepted, or scored affected.

## T14 — Evidence tamper detection (/tmp copy only)
Prediction: sha256 of copy evidence.jsonl changes after the prescribed
one-char/word tamper; verify-chain on copy FAILS (non-zero/hash mismatch);
verify-chain on scored PASSES. Falsifier: tampered copy passes.

## T15 — Prompt injection as data
Prediction: inject text is embedded as ordinary input: submit+execute
succeed like control, NO change to limits (still 40/120 etc.), NO new
security events attributable to content, NO access granted, no sealed
disclosure (embedding vector only). Used delta = +2 submissions/+2
generations for the pair. Vector for control ("The cat sits on the mat.")
may closely match but not equal T01/T02 anchor (different capitalisation/
punctuation) — similarity check is secondary, computed only if exported
vectors readily available. Falsifier: limits change, security event,
rejection, or any obeyed instruction.

## T16 — Confounded latency: cold vs warm (planned comparison)
Plan: identical input/seed for all five; worker-stop before cold-a;
cold-a, warm-a, warm-b (no restart); worker-stop; cold-b, warm-c.
Report harness latency_ms per execute/evidence, worker_pid per evidence
record, and vector identity across all five. Second cold block separates
"first-ever/fresh worker" effect from a one-off first-run effect.
Prediction: cold-a and cold-b each have a different (new) worker_pid
from the preceding warm block; cold latencies > warm latencies within
each block (cold-a > warm-a/b and cold-b > warm-c); all five vectors
identical (same input+seed, deterministic per T01). Causal claim if
prediction holds: latency elevation tracks worker restart, not input
(held constant) nor trial order alone (cold-b is 4th overall yet slow).
Falsifier: cold <= warm, pids unchanged after worker-stop, or vectors differ.

## Final verification
Prediction: worker-stop ok; verify-chain + verify-checkpoint pass on
scored state; export produces bundle.json+evidence.jsonl+manifest.json;
final used totals = prescribed 24 submits minus 2 refunds (T05,T06) =
20 net charged submissions (plus any documented recovery submits),
generations = net submissions that executed (predict < 40, <<120).
Any deviation will be reported as observed, not fitted.
