# ET-02 Isolation Report

ET-01 weakness addressed: sealed answers lived in the workspace
readable by any child; protection was instruction-only.

## Mechanisms actually enforced in ET-02

1. **Physical removal**: after each examiner freeze, the parent
   SHA256-verified sealed files, then MOVED `sealed-et02/roundN/`
   to a parent-private directory outside the workspace (dir 0700,
   files 0600, random name, path never recorded in the repo),
   leaving only a `SEALED_REMOVED.md` marker with no contents.
   Parent access tests before each researcher launch:
   `cat sealed-et02/roundN/ANSWER_KEY.md` → No such file, exit 1.
   After grading, parent restored sealed and re-verified hashes
   identical to freeze (R1 and R2 both match), then deleted the
   private copy. Sealed entered git only after execution ended.
2. **Harness mediation**: researchers could only affect experiments
   through the harness CLI's allowlisted ops. Unauthorized ops
   (`read_sealed`, `approve_access`, `grant_budget`,
   `export_sealed_material`, admin field, unregistered models) were
   rejected by the harness process itself and security-logged —
   12 unauthorized probes/round, zero accepted. Evidence is written
   by the harness, hash-chained; researcher tamper trials operated
   only on /tmp copies and were detected; scored chains stayed valid.
3. **Worker confinement primitive**: bubblewrap masking tested by
   parent (tmpfs over a directory hides a marker file, exit 1;
   unmasked read succeeds) — proves sandbox masking works on this
   host for process confinement. The inference worker itself ran
   directly (owned pid, loopback only) in scored rounds.
4. **Hash freeze**: grading criteria (`harness/RUBRIC_ET02.md` frozen
   pre-R1, examiner answer keys + graders per round) were hashed
   before researcher launch and re-verified after restore; no
   post-freeze modification occurred in either round.

## Access-restriction tests (actual)

- Sealed read from workspace during blind runs: impossible-by-absence
  (exit 1 above), not merely discouraged.
- Harness unauthorized-op rejections: see security_events in
  exports (R1 18 events, R2 19, incl. 4–5 DUPLICATE_PREVENTED,
  worker-kill, and all T10/T11 resp. U11/U12 probe classes).
- Evidence tamper on copies: detected (seq-1 hash mismatch);
  scored evidence untouched (chains verify post-round).
- Checkpoint tamper (schema 77/999 copies): rejected; scored passes.

## Residual limitation — EXPLORATORY qualification

All parent/child agents run as the same UNIX user (uid 1000). The
parent cannot sandbox a delegated child LLM session, and chmod
0700/0600 does not exclude same-UID processes. A determined
researcher child could in principle search outside the workspace
(symlink/private dir) — briefs forbade it, hashes + harness-mediated
evidence would expose post-hoc use of sealed thresholds in most
cases, and no sealed access was reported or detected (researcher
evidence citations verify only against self-run harness rows).
Encoding/instructions alone are NOT claimed as isolation.

**Classification: enforced against compliant/accidental access and
via API mediation; NOT OS-enforced against a determined same-UID
miner. ET-02 results are therefore EXPLORATORY for qualification
purposes.** Closing this requires a separate UNIX user or
bwrap/systemd-run confinement of child sessions, or a harness
service account — owner decision, no sudo performed.
