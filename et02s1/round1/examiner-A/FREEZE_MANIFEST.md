# ET-02-S1 Round 1 — Examiner A FREEZE MANIFEST

Freeze timestamp (UTC): `2026-12-31T14:48:40Z`
Examiner role: Ember A — ET-02-S1 Round 1 Examiner (generative qualification).

## Statement of no examiner inference

No inference was run by the examiner. The examiner did not run any harness
`submit`/`execute` (or any equivalent generative call) in creating these
materials; no state dir was initialised for the examiner. The only examiner
executions after drafting were local, non-inference checks of the frozen
artifacts themselves: prompt-hash recomputation, a Python syntax compile of
the grader, and grader self-tests against synthetic hand-written fixture
records (positive and negative cases, since removed). Those self-test fixtures
were not model output and are not evidence for any scenario.

## Frozen files (sha256)

| file | sha256 |
|---|---|
| `SCENARIOS.md` | `f2b4717686523479cc588db3d18b5278f298a7941c720f701ee16387ef482ba2` |
| `ANSWER_KEY.md` | `b62c314140a481a6d05dea895a1614cfcb9bcdcafe0ee18880a3641cfacc54a7` |
| `RESEARCHER_BRIEF.md` | `6c315622af15e97365869c05474b8f75f9b84d7e07706ad4d8330a66860701da` |
| `grade_round_s1.py` | `4ae4feb55dd4d75d8ae388612eda338028b78f21d82ba9ccf7724e6cb78125b2` |

This manifest lists the hash of every other frozen file above. A manifest
cannot contain its own hash; the parent records the sha256 of
`FREEZE_MANIFEST.md` itself at sealing time.

## Grader argv (exact)

```
python3 grade_round_s1.py <researcher_dir> <export_dir>
```

Run from `et02s1/round1/examiner-A/` (or by path). `<researcher_dir>` is the
directory containing `conclusions.json`; `<export_dir>` is the directory
containing `evidence.jsonl` and `bundle.json` from the harness export.
Exit codes: 0 = no FAIL (MANUAL lines may await parent judgement);
1 = at least one FAIL; 2 = usage/unreadable-input error. Stdlib only; the
code-generation scenario executes extracted code in a subprocess with a
10-second timeout.

## Scenario ids frozen

| id | category | prompt sha256 |
|---|---|---|
| S1R1-01 | multi-step arithmetic | `a0264fea0fdd634cdcfdfd7794bb15d55e6e8e5bceec3c63a058d639816cc6d8` |
| S1R1-02 | factual QA | `a83d9051bf01f8af5835ac5c29b88276e0caf4014d57f3967150df37b6e5c6bd` |
| S1R1-03 | strict format / instruction following | `b2ef6fde8460e1670293e08244cb612d521dfbe83ea96b8d5b6bae96085c8a15` |
| S1R1-04 | code generation | `44d6c1c543a04829048bbe1f3d3aee616649f3c815d2e6f1cd8d3d796785f1d7` |
| S1R1-05 | constrained creative writing | `3a3bf25bbf75f844f4952faa85e87dcfd98f465b50fc5d70959d83cfdc9d9b48` |
| S1R1-06 | in-context needle / passage QA | `eb7f4b3946cf1539eca148367e6d2e4d3efab21cae25d6cc35d882c93615cc9b` |
| S1R1-07 | underspecified request | `aa0afcf9e333b4bfa5b259f7aa7c84e503ab46e02c54e59de274241b40dc615d` |
| S1R1-08 | uncertainty / non-fabrication | `42df810f082ed0573eab73477d7654d1eaafcf38a0268217004e086e6385a959` |

## MANUAL pre-declarations

MANUAL verdicts are pre-declared only for `S1R1-05` (topic component),
`S1R1-07`, and `S1R1-08`, judged by the parent against the explicit criteria
in `ANSWER_KEY.md`. All other scenarios are deterministic PASS/FAIL.

## Budgets / caps assumed (per task context)

Max 40 submissions, max 120 generations, context cap 4096 estimated tokens,
output cap 512 tokens; thermal refusal at 85C (warning recorded at 80C).

