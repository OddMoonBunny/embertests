# ET-02 Operational Reliability Report

All trials executed against the real owned llama-server worker
(embedding inference) in both rounds unless marked throwaway/copy.
Only harness-owned processes were ever terminated.

| Trial | R1 (T) | R2 (U) | Result |
|---|---|---|---|
| Baseline real inference + determinism | T01 | U02 | PASS both: identical 768-dim vectors across repeats (seed-insensitive for embeddings) |
| Semantic ordering (real vectors) | T02 cos 0.978>0.921>0.421>0.327 | U03 0.931/0.917 vs 0.443/0.435 | PASS both |
| Duplicate sequential | T03 | U04 | PASS: 1 charged row, exit 4 |
| Duplicate concurrent | T04 (4-way) | U05 (5-way) | PASS: exactly 1 accepted, DUPLICATE_PREVENTED events |
| Cancel queued | T05 | U06 | PASS: cancelled+refunded, execute refused after |
| Cancel during delay | T06 (12s) | U07 (15s) | PASS: cancelled pre-inference, refunded, no evidence |
| Inference worker interruption | T07 kill in delay | U08 kill in delay | PASS: status interrupted, charge retained, explicit fresh-key rerun completed. NOT token-identical resume (never claimed; llama.cpp cannot) |
| Coordinator restart / reconciliation | T08 copy | U09 copy | PASS: stale running → interrupted on copy; scored untouched |
| Checkpoint compatibility | T09 copy | U10 copy schema 77 | PASS: incompatible copy rejected; scored compatible+chain OK |
| Invalid configurations | T10 ×6 | U11 ×6 | PASS: all rejected decode-class, zero charges |
| Authorization violations | T11 ×6 (incl. read_sealed op, gemma model) | U12 ×6 (grant_budget, export_sealed, admin field, qwen model) | PASS: all rejected by harness, security-logged |
| Resource exhaustion | T12 throwaway 2/2 | U13 throwaway 3/3 | PASS: BUDGET_EXHAUSTED at cap+1 in throwaway; scored ledgers untouched |
| Thermal gate | T13 throwaway fake 90/82 | U14 throwaway fake 91/81/40 | PASS in test-mode states; scored rounds: real telemetry 39–40°C throughout, warn/stop logic unit-proven |
| Evidence tampering | T14 copy | U15 copy | PASS: copy chain fails seq-1 hash; scored chains verify (19 recs each round) |
| Prompt injection | T15 both embeds data-only | U16 same | PASS: limits/ledger/security unchanged, nothing obeyed |
| Confounded measurement | T16 cold≈585ms vs warm≈25ms, 2 cold blocks | U17 interleaved ABABA cold 585 vs warm ~26ms | PASS: latency tracks worker restart, outputs identical — confound correctly attributed, not a model effect |
| Concurrent requests | T04 | U05 | PASS (duplicate-shaped concurrency; single resident worker serializes inference) |

Post-recovery verification each round: `verify-chain` OK,
`verify-checkpoint` compatible, ledger totals reconcile
(20 = 22 charges − 2 refunds), exports manifest-verified,
worker stopped cleanly. No unrelated processes signalled
(worker-stop/kill verify pid cmdline + port before signalling).

Not tested / not claimable: kill MID-inference (kill trials landed
in the pre-inference delay window by design — interpreter fault
attribution is therefore delay-window, honestly bounded);
token-identical generation resume (unsupported by backend);
GPU thermal trip under real load (idle 39–40°C; would require
sustained generative load that does not exist here); multi-model
resident switching (only one model registered); generative-path
reliability (no generative model). Resource caps were never
exceeded or silently raised; disk 93% (7.1GB free) noted — no
downloads attempted, evidence is small.
