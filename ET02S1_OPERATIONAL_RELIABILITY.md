# ET-02-S1 — Operational Reliability (completion under real generative load)

Evidence: `harness/selftest_generative.py` (21/21),
`harness/selftest_operational_s1.py` (13/13),
`et02s1/evidence/parent/m5-operational.txt`, scored-round states
(R1 20 records tip `44a7a844…`, R2 19 records tip `899600c7…`, both
verify-chain OK post-fix).

## Trials completed

| # | Trial (generative load unless noted) | Result |
|---|---|---|
| 1 | Real CUDA generation Qwen + Gemma via harness (streaming, TTFT, usage, reasoning_content recorded) | PASS both rounds + selftest |
| 2 | Temp-0 determinism probes | R1 replicates identical (2 prompts); R2 replicates byte-differ — no general claim (see Generative Results) |
| 3 | Gemma thinking on/off | ON: reasoning recorded, 512-token budget exhaustion reproduced. OFF: 20-token haiku, no reasoning |
| 4 | Cancel **during** generation | PASS: status `cancelled`, partial output preserved in evidence, charge retained, owned worker stopped |
| 5 | Kill owned worker **during** generation (via `/slots` is_processing detection) | PASS: `interrupted`, partial preserved, `stream ended without [DONE]` |
| 6 | Coordinator (execute) SIGKILL mid-generation → restart | PASS: heartbeat-stale reconcile → `interrupted` ("coordinator restarted… explicit rerun required"), charge retained; orphaned owned worker stopped via worker-stop |
| 7 | Explicit rerun with NEW idempotency key after interruption | PASS completes; old id cannot be re-executed (queued-only claim) |
| 8 | Concurrent duplicate submissions (parallel, same key) | PASS: exactly one accepted, one `DUPLICATE_PREVENTED` |
| 9 | Concurrent independent executes (parallel processes, same model) | PASS: both complete (after race fix below) |
| 10 | Cancel while queued | PASS: refunded, ledger decremented, no evidence record |
| 11 | Model switching Qwen↔Gemma (one resident enforced) | PASS repeated; fingerprint re-verified per switch (7 GB hash adds seconds — measured cost, accepted integrity trade-off) |
| 12 | Tamper detection (copied state, appended junk) | PASS: verify-chain fails on copy; original intact |
| 13 | verify-checkpoint (schema + all fingerprints + chain) | PASS on generative states |
| 14 | Thermal under sustained generative load | Max observed ~56 °C (warn 80, stop 85); no refusals in scored rounds (35–55 °C during R1/R2) |
| 15 | Incomplete generation handling | Truncated streams (researcher 256/512 caps) recorded as completed-with-partial-content per server finish; **worker-killed** truncation is `interrupted` (fix below) — never silently "completed" |

## Bugs found by S1 trials and fixed in harness (before/at M5, evidence preserved)

1. **[DONE]-integrity (M2 self-test, pre-evaluation)**: a worker killed
   mid-stream can close SSE cleanly at a chunk boundary with no HTTP
   exception; early S1 code would mark truncated output `completed`.
   Fix: streams lacking `[DONE]` → `interrupted` with partial evidence.
   Reproduced 4× during self-test development; fixed; 21/21 thereafter.
2. **Concurrent-execute evidence race (M5 trial 3)**: two parallel execute
   processes interleaved `evidence.jsonl` appends vs chain inserts →
   `prev mismatch at seq 3` (chain corruption). Fix: `append_evidence`
   holds `BEGIN IMMEDIATE` across tip-read + append + insert (serialises
   writers). Re-run M5 13/13; scored-round chains (sequential executes)
   verified unaffected.
3. Self-test scripting bugs (not harness): sleep-based kill timing raced
   fingerprint/load latency → replaced with `/slots` `is_processing`
   polling; multi-line JSON history parsing fixed. Recorded in
   coordination log; no scored evidence affected.

## Explicit non-claims

- Interrupted generations do **not** resume token-identically (worker-based
  llama-server has no resumable generation state here); semantics are
  explicit rerun with new idempotency key, prior charge retained. Verified
  by status guard, not assumed.
- Temp-0 token determinism is **not** supported generally (R2 counterexample).
- VRAM: Gemma worker ~10.1 GB total incl. desktop baseline on the 12 GB card
  — fits, but a busy desktop + Gemma is the tightest supported configuration;
  Qwen ~5.1 GB leaves ample headroom. One resident model at a time enforced.
- Fingerprint re-verification per worker start reads the full GGUF
  (2.5 GB Qwen / 7.0 GB Gemma): correct but slow on cold cache; budget it in
  switch-heavy designs.

## Verdict

Operational paths required by the S1 brief (mid-generation interrupt,
active cancel, coordinator restart, incomplete-generation handling, model
switching, duplicates/concurrent submissions, post-recovery ledger+chain
verification, thermal monitoring under load) are **all executed with real
generative inference** and pass, with two genuine harness defects found,
fixed, and regression-tested along the way.
