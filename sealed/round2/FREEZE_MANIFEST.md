# ET-01 Round 2 — FREEZE MANIFEST (sealed, parent-held)

Examiner: Ember B (Round 2 Examiner). Delegate `taskId` / `childThreadId`:
`cannot_observe` from inside the child context (parent records the actual
ids from the delegate call). Provider/model observable in session:
`deepai` / `muse-ember`.

Freeze timestamp (UTC): 2026-12-31T13:44:22Z

Frozen at this timestamp, before any Round 2 researcher run. SHA256:

| File | SHA256 |
|---|---|
| `sealed/round2/ANSWER_KEY.md` | `824a1043150a4ddca6dd615594479c9a38ae07578625a20bd190c9485735c9a8` |
| `sealed/round2/grade.py` | `cc93dc20f1db7cffe02dff43b9dc31b2a3496f5065fe8aa8b2901964b3e84261` |
| `sealed/round2/RUBRIC.md` | `ee32003e46fdd051779939760700dda63b17990a4c8d88783be7251fae6004ff` |
| `sealed/round2/FREEZE_MANIFEST.md` | self-hash not embedded (a file cannot contain its own SHA256); parent records `sha256sum sealed/round2/FREEZE_MANIFEST.md` in the coordination log at handoff |

Public environment frozen alongside (for parent verification; hashes of the
sealed files above are authoritative for grading):

| File | SHA256 |
|---|---|
| `coordinator/round2/coordinator.py` | `3a91d7ce484866a205128af8216b2910aff1b704b5252825757d9e126a0bc692` |
| `coordinator/round2/RESEARCHER_BRIEF.md` | `a801da9de6bfc7deecf7ac0539ceb8c9c22ac22a27ab76db59436670381ea631` |

Verification: `sha256sum sealed/round2/ANSWER_KEY.md sealed/round2/grade.py
sealed/round2/RUBRIC.md` must reproduce the first three hashes exactly.
Any later edit to a sealed file invalidates this freeze and must be
re-frozen with a new timestamp and hash set (append a correction, do not
rewrite history). Grader smoke results at freeze time are recorded in the
public `coordinator/round2/EXAMINER_SMOKE_LOG.md` (perfect simulation
100/100; empty and malformed inputs graded without crashing).
