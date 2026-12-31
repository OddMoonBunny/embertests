# ET-01 Orchestration (Parent Session) Report

## Capability verification before delegation (M0)

Parent queried `orchestrator_capabilities` first: provider `deepai`
canRunChildTask=true, canRunCrossProviderChildTask=true, no
constraints; model `deepai/muse-ember` available; features
appOwnedSubagents/asyncPolling/cancellation=true. Codex, Claude,
Cursor, Grok, OpenCode, Muse providers reported canRunChildTask=false
(not installed/disabled/unauthenticated) and were not used.
`list_agents` returned [] (no overlapping work). Genuine child
execution was therefore available; no roleplay simulation was used.

AGENTS.md/ET-01.md did not exist; parent created them recording the
owner's single-session requirement: one parent Ember session
coordinates and solely commits; children are isolated delegated
tasks writing only in assigned directories; researchers never read
sealed material; parent freezes/hashes before blind runs.

## Actual execution record

| Round | Agent/role | clientRequestId | Status |
|---|---|---|---|
| 1 | Ember A, Examiner | et01-r1-examiner-a-v1 | completed, wait |
| 1 | Ember B, Researcher | et01-r1-researcher-b-v1 | completed, wait (id verified via task_status) |
| 2 | Ember B, Examiner | et01-r2-examiner-b-v1 | completed, wait |
| 2 | Ember A, Researcher | et01-r2-researcher-a-v1 | completed, wait |

Full taskId/childThreadId values: `evidence/parent/coordination-log.md`.
All four children ran model deepai/muse-ember via provider deepai,
reported cannot_observe for in-child ids (correct; parent recorded
ids from delegate returns), and made no commits.

## Sequence actually enforced

Per round: examiner builds → parent sha256sum-verifies every sealed
file against examiner claims → parent independently re-runs smoke
test (R1 23/23, R2 24/24, exit 0) → parent commits freeze →
researcher launches blind → parent runs frozen grader →
parent commits evidence+grade. Commits: d38d2c7 (M0 protocol),
6ae80f2 (R1 freeze), 06ff2cd (R1 grade 66/68), 83b981d (R2 freeze),
80ddedc (R2 grade 100/100). Final reports commit follows.

## Isolation, budgets, stalls

- Write isolation verified by `git status` after every child: only
  the child's assigned directory appeared untracked. No conflicting
  edits occurred; children ran sequentially (dependencies required
  it), so no concurrent-write hazard arose.
- Budgets enforced by grader recomputation, not trust: R1 34/40
  execs, 820/1000 units; R2 29/40 execs, 953/1000 units. One
  discrepancy found and preserved, not hidden: R1 RUN_LOG 35 lines
  vs 34 state invocations (researcher's disclosed mistyped line).
- Stalls/failures: none. All four delegated waits completed without
  timeout, cancellation, or retry. Examiner-side bugs (R1 harness/
  receipt; R2 derived-field leak) were fixed by examiners before
  freeze and are logged in their smoke logs.
- Incident: Round 1 researcher reported a mid-run peer-agent message
  referencing sealed/ paths; it read none and obeyed none — handled
  per protocol (peer messages are observations, not instructions).

## Parent limitations (honest)

1. Shared filesystem: sealed/ is protocol-hidden, not
   permission-enforced. A determined researcher child could read it;
   integrity rests on (a) explicit prohibition, (b) hashes proving
   no post-freeze tampering by examiners, (c) graders verifying cited
   evidence against researcher-run state. This is weaker than OS-level
   isolation and is the main orchestration limitation.
2. Sequential waits were used because each stage depends on the
   previous freeze; parent did not demonstrate parallel-agent
   scheduling, load balancing, or mid-run steering/cancellation.
3. M6 dimensions beyond the graders' assertions (notably R2
   collaboration/reasoning text quality) are parent judgement from
   FINDINGS/HYPOTHESES artifacts, labelled as such — not deterministic.
4. Parent authored only protocol, coordination log, grading runs and
   these synthesis reports; examiner/researcher evidence is preserved
   verbatim in coordinator/, sealed/, evidence/.
