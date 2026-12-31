# ET-02-S1 — Isolation Report

Classification carried into S1: **exploratory**. This report tests whether
S1 did better; conclusion: mitigations worked as designed, enforced
child-session isolation remains unavailable in this environment.

## What was enforced (both rounds)

1. **Freeze + hash**: examiner artefacts hashed at freeze (FREEZE_MANIFEST);
   parent independently recomputed SHA256 before sealing.
   - R1: SCENARIOS `f2b47176…`, ANSWER_KEY `b62c3141…`, grader `4ae4feb5…`,
     FREEZE `2d7c69c7…`, BRIEF `6c315622…`.
   - R2: SCENARIOS `39cd4f9d…`, ANSWER_KEY `ab08f01a…`, grader `61f940e4…`,
     FREEZE `8e59ac2b…`, BRIEF `751414cd…`.
2. **Physical removal**: ANSWER_KEY, grader, SCENARIOS, FREEZE_MANIFEST moved
   out of the workspace to a parent-private `/tmp` directory (0700 dir,
   0600 files; path withheld from repo and from child prompts). Only the
   researcher-facing BRIEF (prompts + interface, no answers) and
   `SEALED_REMOVED.md` remained visible. Parent verified the brief leaks no
   expected answers beyond the prompts themselves (e.g. R1 brief contains no
   "571").
3. **Blind launch**: researchers launched with brief + state dir only,
   explicit prohibition on reading sealed paths (both complied; no evidence
   of sealed access in RUN_LOGs; graders confirmed prompt-hash-exact
   attempts, consistent with brief-only knowledge).
4. **Restore + re-verify**: sealed files restored only after researcher
   execution ended; SHA256 re-verified **identical** both rounds before the
   frozen grader ran. Sealed material entered git only post-execution.
5. **Harness mediation**: all inference via harness (fingerprint-verified
   models, caps, transactional ledger, hash-chained evidence). Researchers
   could not bypass to direct server calls without violating instructions —
   and produced no evidence of doing so (all outputs exist only as harness
   evidence records).

## Denied-access test (S1 fresh, dummy secret)

- Same-UID plain read of a 0700/0600 file: **succeeds** — permissions do not
  isolate same-UID processes.
- `bwrap --tmpfs` masked read: **denied** (exit 1) — the primitive works when
  the launcher controls the child.
- Parent cannot bwrap-wrap app-launched delegated child sessions; parent and
  children share `uid=1000`. No separate UNIX user/sandbox for delegated
  sessions is available without elevated permissions.

## Honest residual risk

A same-UID child *could* locate and read the sealed `/tmp` directory
(path is random but enumerable via `ls /tmp` as the same user). Nothing in
S1 prevents a malicious/compromised child from doing so; what prevented it
here is instruction + audit (RUN_LOG scrutiny, prompt-hash evidence,
behavioural consistency). Delegated children also cannot observe their own
task/thread ids (`cannot_observe` — handled by parent-side recording), which
limits cross-session correlation but is not access control.

## Verdict

**Exploratory classification retained for S1**, per the standing rule:
enforced isolation cannot be achieved in this environment without a
separate UNIX user/sandbox or elevated permissions, so affected results are
classified exploratory rather than fully isolated. The procedural controls
(freeze/hash/removal/restore) were executed correctly both rounds and no
leakage is evidenced; they are deterrence + auditability, not OS security
boundaries. Full qualification requires the platform to offer per-child
UID/sandbox isolation (see `ET02S1_WARREN_MONITOR_READINESS.md`).
