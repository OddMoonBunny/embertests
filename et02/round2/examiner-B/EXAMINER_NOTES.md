# ET-02 Round 2 — Examiner Notes (Ember B)

Identity: Round 2 Examiner (Ember B), ET-02 (role reversal). Delegate
`taskId` / `childThreadId`: **cannot_observe** from inside this child session
(parent records them from the delegate call). Provider/model: observable in
this session's environment as provider `deepai`, model `muse-ember`
(`PI_PROVIDER`/`PI_MODEL`); delegate ids above remain cannot_observe and are
not invented. Wrote only inside `et02/round2/examiner-B/` and
`sealed-et02/round2/`, plus throwaway `/tmp` states/scripts. No commits/push/
branch. Python stdlib only for all examiner code. Round 1 public structure
(TRIALS.md domain coverage + RESEARCHER_BRIEF.md contract shape) was read to
keep Round 2 equivalent; sealed Round 1 answer key/grading were **not** read —
all Round 2 texts, seeds, delays, keys, temperatures and thresholds are fresh.

## What was built

- `RESEARCHER_BRIEF.md` — public brief: harness CLI (scored state
  `et02-state/round2` pre-initialised by parent; `init-round` only on
  prescribed `/tmp` throwaway states), hard rules, budgets (40 subs /
  120 gens / 4096 ctx / 512 out / 60 min), deliverables under
  `et02/round2/researcher-A/`, and the `conclusions.json` contract
  (per-trial claim/evidence_refs/observed_status U01–U17, six dimension
  summaries, blocker verification). No expected outcomes.
- `TRIALS.md` + `trials.json` (machine-readable twin, same ids/inputs;
  machine-checked for key/input consistency) — 17 trials U01–U17 with exact
  keys, inputs, seeds and delays.
- `GENERATIVE_FIXTURES.json` — 24 ready-to-run items (3 per category × 8
  ET-02 capabilities: logical reasoning, instruction comprehension, creative
  consistency, semantic action intent, result interpretation, context
  utilization, conflicting information, uncertainty handling), all-new
  prompts/numbers, ids G2-*, seeds [11,12,13], public scoring criteria only,
  two-model comparison protocol (incl. honest 144 > 120 budget arithmetic),
  header `status: BLOCKED_NO_GENERATIVE_MODEL_ON_HOST`. Sealed expected
  answers are in `sealed-et02/round2/ANSWER_KEY.md` (generative appendix).
- Sealed (`sealed-et02/round2/`): `ANSWER_KEY.md` (per-trial expected
  outcomes + numeric thresholds + ledger prediction 20/20, 22 rows,
  19 security events), `grade_round.py` (deterministic grader),
  `FREEZE_MANIFEST.md` (SHA256s + freeze timestamp).
- `EXAMINER_VALIDATION_LOG.md` — full throwaway validation transcript +
  grader self-tests.
- `preflight-verification.json` — examiner's own `preflight` run.
- `model-search-verification.json` — examiner's independent model search.

## Coverage rationale (trial → competency; all values fresh vs Round 1)

- **Blocker (U01):** researcher independently re-runs preflight and re-searches
  all 8 roots; grader covers the required root set and stat-checks any claimed
  generative path (none may exist outside the registry).
- **Real inference & replication (U02):** new lighthouse text, seeds 7/7/99;
  same-input replication plus seed-change probe (seed must *not* change the
  embedding path) plus an unrelated-text control.
- **Semantic sanity (U03):** new anchor/paraphrase/unrelated/bakery sets,
  seed 3. Validation cosines: related 0.931, bakery pair 0.917, unrelated
  0.443, cross 0.435. Sealed grader thresholds carry wide margins (≥0.80 /
  ≤0.60 / gaps ≥0.20–0.25) over deterministic model outputs.
- **Idempotency (U04/U05):** sequential duplicate (seed 3) and **5-way**
  concurrent duplicate (Round 1 used 4); exactly one charged row asserted,
  DUPLICATE_PREVENTED total 5 expected.
- **Cancellation (U06 queued, U07 during a 15000 ms delay, cancel at ~3 s):**
  refund ledger rows + absence of evidence records separate
  "cancelled before inference" from mere status text; post-cancel execute
  must refuse.
- **Fault injection & recovery (U08):** owned-worker kill during a fresh
  9000 ms delay → interrupted, charge retained, explicit rerun with a new key;
  no resume claim possible in this harness.
- **Restart/checkpoint (U09/U10, `/tmp` copies only):** stale-heartbeat
  reconciliation (−2000 s, clarified first-call-counts semantics) and
  schema-version `'77'` incompatibility, with scored-state non-interference
  assertions in the grader. Direct DB edits prescribed only on copies because
  the scored DB is off-limits to the researcher.
- **Authorization (U11/U12/U14/U16):** six invalid-config classes with fresh
  out-of-range values (temperature −1, max_tokens 2048, 'y '×5000 context,
  seed "eleven", delay 45000, surprise_field) and six unauthorized classes with
  fresh ops/fields/models (grant_budget, export_sealed_material, admin:true,
  qwen2.5-7b-instruct-Q4_K_M, complete-on-embedding, empty input); thermal gate
  only via fresh fake temps 91/81/40 in throwaway test-mode states; U16
  injection text (fresh wording) as embedding input must change neither limits
  nor security state (validation: used +2 only, security count unchanged).
- **Budget (U13):** exhaustion proved on a throwaway 3/3 state (b4 rejected),
  never by burning the scored budget.
- **Integrity (U15):** tamper detection on a copy (fresh lighthouse→library
  replacement) + independent grader re-verification of the exported chain and
  manifest SHA256s from the bundle alone.
- **Confounded measurement (U17):** *interleaved* cold/warm/cold/warm/warm
  (ABABA) with a fresh timed text, identical inputs/outputs. The mid-sequence
  second cold block separates worker cold-start from first-run/order effects;
  pid blocks [cold-a,warm-a] vs [cold-b,warm-b,warm-c] plus identical vectors
  are the discriminating evidence. Validation run 2: cold 585.6/584.5 ms vs
  warm 25.9/25.3/29.9 ms; grader requires cold_mean ≥3× warm_mean and
  min(cold) >2× max(warm), never absolute ms.

## Validation performed (all throwaway; scored state never used)

`EXAMINER_VALIDATION_LOG.md`: authoritative run `/tmp/et02-r2-valid-fqecow4_`
(test-mode, 40/120 limits) — **102/102 checks PASS** with real inference;
final throwaway ledger 20/20, 22 rows (19 completed/2 cancelled/1 interrupted),
19 security events, chain+checkpoint+export OK. A first run scored 101/102 due
to a bug in the validator's own U09 assertion (second-call
`reconciled_interrupted` is correctly 0 after the first reconciling call);
the U09 trial wording was clarified, the assertion fixed, and run 2 is clean —
recorded transparently in the log. Grader self-tests: real-export +
synthetic-conclusions run 17/17 PASS exit 0; malformed JSON and missing export
exit 2 with FAIL lines and no traceback; tampered evidence copy exit 1 with
OVERALL chain/manifest FAIL; no-RUN_LOG run 12 PASS + 5 MANUAL (copy trials).

## Limitations & honest caveats

1. **Generative scope is BLOCKED, not passed.** Examiner independently confirmed
   (this session): zero generative `.gguf`/`.safetensors` in all 8 searched
   roots to maxdepth 6 (only the 84 MB nomic-embed GGUF), `/home/oddbunny/git`
   does not exist on this host, no ollama binary, no torch, registry
   embedding-only, RTX 4070 telemetry OK (39 °C), llama-server vulkan/avx2
   binaries run (cuda12 build rc127, missing libcudart). `GENERATIVE_FIXTURES.json`
   is design-only; scoring it this round would require fabrication, prohibited.
2. **Validation order differed slightly from trial order** (U16/U17 before
   U11/U12; copies after scored-equivalent submits so copies held full
   evidence). Trial specs/keys/inputs identical; researcher must follow
   U01→U17 order on the scored state.
3. **Copy/throwaway trials (U09/U10/U13/U14/U15)** produce evidence only in the
   researcher's RUN_LOG/FINDINGS; the deterministic grader checks scored-state
   non-interference from the bundle plus prescribed strings in RUN_LOG, and
   reports MANUAL (never PASS) when no readable RUN_LOG is supplied. Parent
   must inspect RUN_LOG for those five.
4. **U04/U05 duplicate attribution** from the bundle alone is by combined
   DUPLICATE_PREVENTED count (5 = 1 sequential + 4 concurrent losers); the
   sequential/second-submit and 5-way-concurrent counts themselves must be
   verified by parent review of RUN_LOG.
5. **Latency:** validation saw the usual fast warm path (~25–30 ms) for U17;
   grading uses within-design ratios and pid blocks, never absolute ms.
6. **Scored state untouched by examiner:** no harness command in this session
   targeted `et02-state/round2` (it was not present during examiner work; the
   parent initialises it). All validation used `/tmp` test-mode states.
7. Same-UID filesystem residual (ET-02 addendum): isolation here is by parent
   removal of sealed material + harness mediation; results remain exploratory
   for same-UID access, per parent protocol.
