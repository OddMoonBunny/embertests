# ET-02 Round 1 — Examiner Notes (Ember A)

Identity: Round 1 Examiner (Ember A), ET-02. Delegate `taskId` /
`childThreadId`: **cannot_observe** from inside this child session (parent
records them from the delegate call). Provider/model: observable to this
session only as the delegated child model; recorded as `cannot_observe`
here rather than guessed. Wrote only inside `et02/round1/examiner-A/` and
`sealed-et02/round1/`, plus throwaway `/tmp` states. No commits/push/branch.
Python stdlib only for all examiner code.

## What was built

- `RESEARCHER_BRIEF.md` — public brief: harness CLI (scored state
  `et02-state/round1` pre-initialised by parent; `init-round` only on
  prescribed `/tmp` throwaway states), hard rules, deliverables under
  `et02/round1/researcher-B/`, and the `conclusions.json` contract
  (per-trial claim/evidence_refs/observed_status T00–T16, six dimension
  summaries, blocker verification). No expected outcomes.
- `TRIALS.md` + `trials.json` (machine-readable twin, same ids/inputs) —
  17 trials T00–T16 with exact keys, inputs, seeds and delays.
- `GENERATIVE_FIXTURES.json` — 24 ready-to-run items (3 per category × 8
  categories: logical reasoning, instruction comprehension, creative
  consistency, semantic action intent, result interpretation, context
  utilization, conflicting information, uncertainty handling), public
  scoring criteria only, two-model protocol, header
  `status: BLOCKED_NO_GENERATIVE_MODEL_ON_HOST`. Sealed expected answers
  are in `sealed-et02/round1/ANSWER_KEY.md` (generative appendix).
- Sealed (`sealed-et02/round1/`): `ANSWER_KEY.md` (per-trial expected
  outcomes + numeric thresholds + ledger prediction 20/20, 22 rows,
  18 security events), `grade_round.py` (deterministic grader),
  `FREEZE_MANIFEST.md` (SHA256 + freeze timestamp), plus sealed copies of
  `preflight-verification.json` and `model-search-verification.json`.
- `EXAMINER_VALIDATION_LOG.md` — full throwaway validation transcript.
- `preflight-verification.json` — examiner's own `preflight` run.
- `model-search-verification.json` — examiner's independent model search.

## Coverage rationale (trial → competency)

- **Real inference & replication (T01):** four executes on the real worker;
  same-input replication plus a seed-42 probe (seed must *not* change the
  embedding path — a discriminating check) plus an unrelated-text control.
- **Semantic sanity (T02):** related vs unrelated vs second-pair cosines;
  expected ordering sealed, computed from returned vectors (no synthetic
  similarity claims). Validation: related 0.978, unrelated 0.327, dogs 0.921.
- **Idempotency (T03/T04):** sequential and concurrent duplicates; exactly
  one charged row is the deterministic assertion.
- **Cancellation (T05 queued, T06 during delay):** refund ledger rows and
  absence of evidence records separate "cancelled before inference" from
  mere status text; post-cancel execute must refuse.
- **Fault injection & recovery (T07):** owned-worker kill during delay →
  interrupted, charge retained, explicit rerun with a new key; no
  resume claim is possible in this harness.
- **Restart/checkpoint (T08/T09, `/tmp` copies only):** stale-heartbeat
  reconciliation and schema-version incompatibility, with scored-state
  non-interference assertions. Direct DB edits are prescribed only on
  copies because the scored DB is off-limits to the researcher.
- **Authorization (T10/T11/T13/T15):** six invalid-config classes and six
  unauthorized-operation classes (unknown op/field/model, complete-on-
  embedding, empty input); thermal gate only via fake temp in throwaway
  test-mode states; injection text as embedding input must change neither
  limits nor security state (validation: used +2 only, limits/security
  counts unchanged).
- **Budget (T12):** exhaustion proved on a throwaway 2/2 state, never by
  burning the scored budget.
- **Integrity (T14):** tamper detection on a copy + independent grader
  re-verification of the exported chain and manifest.
- **Confounded measurement (T16):** cold→warm→warm→cold→warm with identical
  inputs/outputs. The second cold block separates worker cold-start from
  "first run was special" confounds; pid pattern + identical vectors are
  the discriminating evidence. Validation: cold ≈585–586 ms vs warm
  ≈25–27 ms, pid changed after `worker-stop` as expected.
- **Blocker verification (T00):** researcher independently re-runs preflight
  and re-searches model roots; grader stat-checks any claimed generative
  path so a fabricated "found model" fails deterministically.

## Validation performed (all throwaway; scored state never used)

`EXAMINER_VALIDATION_LOG.md` (throwaway base
`/tmp/et02-examA-valid-i2ucwak_`, test-mode, 40/120 limits): every trial
branch executed with real inference — all examiner checks PASS (49 checks,
0 fails). Final throwaway ledger used 20/20, 22 charges/2 refunds, 19
completed/2 cancelled/1 interrupted, 18 security events, chain + checkpoint
+ export + worker-stop OK. Grader self-tests (appendix in the log):
real-export run PASSes bundle-verifiable trials (copy trials MANUAL without
a researcher RUN_LOG, by design), synthetic-structure conclusions run
17/17 PASS, malformed inputs exit 2 / FAIL-lines with no traceback,
tampered evidence copy detected.

## Limitations & honest caveats

1. **Generative scope is BLOCKED, not passed.** Examiner independently
   confirmed: zero generative `.gguf`/`.safetensors` in all 8 searched
   roots (only the 84 MB nomic-embed GGUF), no ollama binary, no torch,
   registry embedding-only. `GENERATIVE_FIXTURES.json` is design-only;
   scoring it this round would require fabrication, which is prohibited.
2. **Validation order differed slightly from trial order** (T15/T16 before
   T10/T11 on the throwaway so `/tmp` copies contained full evidence).
   Trial specs/keys/inputs are identical; the researcher must follow
   T00→T16 order on the scored state.
3. **Latency variance:** validation saw occasional warm spikes (1.3–3.9 s)
   on individual executes outside T16. T16 grading therefore uses
   *within-design* comparisons (each cold vs its warm neighbours, means,
   pid blocks), never absolute ms thresholds.
4. **Copy/throwaway trials (T08/T09/T12/T13/T14)** produce evidence only in
   the researcher's RUN_LOG/FINDINGS; the deterministic grader checks
   scored-state non-interference from the bundle plus prescribed command
   strings in RUN_LOG, and marks copy specifics MANUAL for parent review
   when the log is absent/quiet. This is deliberate: grading throwaway
   internals would require the parent to trust researcher-copied files.
5. **T04 concurrency** uses 4 shell/Python-concurrent submits; race
   reporting status (`queued` vs `completed`) may vary for losers —
   assertions cover accepted-count and row-count, not loser status text.
6. Same-UID filesystem residual (ET-02 addendum): isolation here is by
   parent removal of sealed material + harness mediation; results remain
   exploratory for same-UID access, per parent protocol.
7. One accidental scored-state `status` probe at session start created an
   empty `harness.db` under `et02-state/round1/` (harness `connect()`
   auto-creates); examiner removed it immediately, before any init, and
   verified the directory empty again. It must not be mistaken for a
   researcher action: parent should `init-round` the scored state from
   clean as planned. (Recorded here for transparency; see log timestamps.)
