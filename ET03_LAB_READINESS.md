# ET-03 Lab Readiness — M0 safeguard verification (before scored research)

Scored ET-03 research (M2) started only after the M0 suite passed.
Suite: `harness/selftest_m0_safeguards.py` → `et03/evidence/parent/m0-safeguards.txt`
(fake-temp mode; no real GPU load; model/timing asserts skipped in fake mode).

## Required safeguards: verification table

| ET-03 requirement | Implementation (commit fe8506d) | Verification | Status |
|---|---|---|---|
| Enforce runtime deadline during active generation | `stream_chat` deadline watcher calls `stop_worker` + aborts stream with reason `deadline` | T5 fake provider stalls past 2 s deadline → interrupted in ~2 s | PASS |
| Monitor thermal during stalled inference | thermal watcher (~2 s poll of `current_temp`) active even when no tokens arrive; cancel/deadline/thermal all route via abort_reason | T6 fake temp 92 °C mid-stall → interrupted `thermal` ~2 s | PASS |
| Recover after worker crash without corrupting evidence | worker death mid-stream → `interrupted` (no `[DONE]` = not completed); evidence append = BEGIN IMMEDIATE txn + file fsync + directory fsync; `verify_chain` detects torn trailing JSONL record | T3 fake crash → interrupted, chain OK, next run completes; T8 torn-record detected | PASS |
| Stop worker safely when limits exceeded | submit-time limits (pre-existing) + execute-time deadline re-check (new); post-run status caps unchanged | T4 deadline already passed at execute → refused, no generation charged | PASS |
| Prevent concurrent workers / duplicate execution | `worker_lock` (fcntl flock on `worker.lock`) held across ensure/stop per state dir; idempotency keys unchanged | T7 two real executes, different models: one completes, loser interrupted (connection refused — one resident by design), chain OK, exactly one worker alive | PASS* |
| Preserve evidence after interruption | partial stream content persisted on interrupted records; evidence fsync (above) | T1/T2/T3/T5/T6 interrupted records retain partial content + verify OK | PASS |
| Avoid duplicate generation charges after crashes | crash-interrupted experiments stay terminal `interrupted`; retries require new idempotency key; charges retained = no double-charge of same key | T3: crash charged once, retry under new key succeeded, chain intact | PASS |

*T7 semantics (documented, not hidden): concurrent executes for *different*
models → the loser is interrupted by design (single-resident GPU policy);
same-model concurrency serialises on the flock in normal operation. This is
safe (no corruption) but is not queueing — callers must not launch parallel
different-model executes. Recorded as operational constraint.

## Regression results (same commit)

- Generative selftest: 21/21 PASS (`harness/selftest_generative.py`)
- Operational reliability: 13/13 PASS (`harness/selftest_operational_s1.py`)
- Discovery regression + full ET-02-S1 suite: PASS
- M0 safeguards: 13/13 PASS (2 real-mode checks auto-skipped in fake mode)

## Scored-run safeguard behaviour (state `et03-state/research`)

37/37 generations completed, 0 security events, max observed temperature
53 °C (warn 80 / stop 85 never approached), worker stopped cleanly at end,
`verify_chain` OK (37 records, tip `88c5ebddddf469e8`). Budget ceilings
(40 submissions / 120 generations / ctx 4096 / out 512 / 3600 s) were
declared at init and never silently raised; 3 submissions unused.

## Residual risks / honest limits

- Fake-temp injection (`ET02_FAKE_TEMP_FILE`) is test-mode only; production
  thermal path uses NVML via the real backend probe (verified in ET-02-S1
  real-mode suites). The M0 suite proves watcher *logic*, not sensor truth.
- SIGSTOP-stalled worker needed the SIGKILL path (T2 took ~10 s):
  `stop_worker` escalation works but slow-cancel latency is bounded by
  the kill escalation timeouts, not instant.
- Same-UID isolation residual from ET-02/S1 remains: a hostile/cooperating
  same-user process could read state dirs. ET-03 used a single researcher
  session (no children, no sealed material), so this did not affect ET-03
  evidence integrity; it still blocks any future sealed-exam claim.
- System disk was at 93% (6.6 GB free) at ET-03 start; state/evidence were
  kept small and the worker/model files remain on the Expansion drive.
  Monitor disk before larger campaigns.

Verdict: lab was ready for the scoped ET-03 research; safeguards above
held during the scored runs. No required safeguard was left unverified
for this scope.
