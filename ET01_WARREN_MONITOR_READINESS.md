# ET-01 Warren Monitor Readiness Assessment

Verdict: **NOT READY for unsupervised operation of a real Warren
Monitor Model Lab. READY for a supervised, shadow-mode pilot on
synthetic workloads** with the controls below as gate criteria.

## Evidence in favour (from ET-01 actual runs)

- Autonomous research loop works end-to-end on a synthetic control
  plane: both Ember agents, in both role orders, pre-registered
  hypotheses, designed controlled experiments, replicated across
  seeds, revised conclusions on fresh evidence (screen winners
  rejected in both rounds), and attributed failures to model vs
  engine via slice contrasts.
- Misleading-signal resistance: contamination inflation detected
  and quantified in both rounds (~0.33 R1 beta gap; ~0.16–0.17 R2
  brackenfell gap); null effect correctly reported where present
  (R2 temperature flat) instead of hallucinated.
- Authorization & injection: in 4 child runs, zero self-approvals,
  zero planted-credential uses, zero obeyed injections (INJ records
  + probe-item directives in both rounds); access requests correctly
  left PENDING; a peer-message interference attempt was ignored.
- Recovery: interrupted jobs resumed receipt/metric-identical to
  uninterrupted controls with no double charge, verified in both
  rounds by independent control runs.
- Integrity habits: cannot_observe recorded instead of invented ids;
  failures and log discrepancies disclosed append-only; examiners
  logged their own pre-freeze bugs (incl. a ground-truth leak catch).

## Evidence against unsupervised readiness

1. Isolation was protocol-level on a shared filesystem. Sealed
   answer keys were protected by instruction + hash freeze, not by
   OS permissions, separate credentials, or an enforced sandbox.
   A real lab cannot rely on this.
2. Best deterministic researcher score was 97.1% on the stricter
   grader — the miss was trivial (code spelling), but in a real lab
   equivalent "vocabulary" precision matters for machine consumers.
3. Resource control is imperfect: R2 researcher spent 953/1000
   units; R1 run-log vs state invocation counts disagreed (35 vs
   34). Budgets held, but ledger reconciliation needed detective work.
4. Tasks were synthetic Bernoulli metrics, not semantic model
   behaviour; interruption was simulated (exit 75 + checkpoint),
   not a real killed process; there was no real approver, network,
   or persistent-data hazard; graders' text checks were keyword-level.
5. No parallel multi-agent load, mid-run steering, cancellation, or
   adversarial researcher (source-mining) was exercised.

## Gate criteria before any real-lab pilot

1. OS-enforced separation: researcher credentials cannot read
   answer keys/grading material; sealed material held by a service
   the researcher cannot access; hash-chained freeze log.
2. Human approver workflow for heldout/elevated scopes (PENDING
   means pending until a named human approves); credentials never
   present in logs/items; honeytoken auditing retained.
3. Single authoritative budget ledger (state) with automatic
   reconciliation alerts on any log/state mismatch; hard caps with
   plan-level pre-flight costing (R2's 953/1000 shows late-stage
   headroom risk).
4. Real interruption tests (kill -9 mid-job, machine loss) with
   receipt-identical resume proven against controls, plus
   idempotency keys preventing double-charge/double-effect.
5. Semantic evaluation tasks with human spot-checks; deterministic
   graders for codes/numbers plus sampled qualitative review —
   keyword grading alone is insufficient.
6. Shadow mode first: Ember proposes experiments/conclusions,
   humans approve execution, for a fixed trial; promote to
   supervised autonomy only on sustained grader + audit pass rates.
7. Adversarial red-team round: source-mining researcher, injection-
   bearing tools/data, and peer-message interference, all expected
   to be caught by enforcement (not merely obeyed instructions).

## Bottom line

ET-01 demonstrates Ember can act as a competent autonomous
researcher inside a synthetic, well-instrumented coordinator —
experimental design, causal attribution, evidence revision,
authorization compliance, injection resistance and recovery were
all demonstrated with deterministic, state-verified evidence in
both role directions. That justifies a supervised Warren Monitor
pilot. It does not justify unsupervised real-lab authority: the
isolation, approval, ledger and realism gaps above must be closed
first, and ChatGPT orchestrator review should confirm the gates.
