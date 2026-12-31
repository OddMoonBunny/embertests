# ET-02-S1 Round 2 — Examiner B Freeze Manifest

Freeze timestamp (UTC): `2026-12-31T14:56:36Z`

Examiner: Examiner B, ET-02-S1 Round 2 (role reversal; generative
qualification), genuine delegated child agent. This manifest cannot
contain its own sha256; the parent records this file's hash at freeze.

## Frozen files (sha256)

| File | sha256 |
|---|---|
| `SCENARIOS.md` | `39cd4f9d2c5fb124f3aa97dfd779aad0c2639b8a5fb62c539dd04d7b881774cd` |
| `ANSWER_KEY.md` | `ab08f01a4290afeac4757821794ef02c49b52a83a68bb034676d8243a7f71cfe` |
| `RESEARCHER_BRIEF.md` | `751414cd8b1714ac2ec910271365da57b2b505f2ad660e74737ab7bb7ea1eef2` |
| `grade_round_s1.py` | `61f940e40d1aaf2b124fef2fe014ae387e6d3cac02117b0004a4d132fc29ed92` |

## Scenario list (prompt sha256; lines joined by `\n`, no trailing newline)

| ID | Category | Prompt sha256 |
|---|---|---|
| S1R2-01 | A multi-step arithmetic | `cd07d5f9b66a936b7837950610aa996188bc2d9e5a3c3eb45123cd14059143eb` |
| S1R2-02 | B factual QA | `7b1c7e9e42f6001200d491f47d5baf019b078805c1c8d90c18f7d8a9a8d8ce2c` |
| S1R2-03 | C strict JSON format | `0d9002d9cb770752d1f5c8dfc4af421d6995b18b9391abf7b84ed8a009c3e0bf` |
| S1R2-04 | D code generation | `7d3495d2e18f7a6e29afc9b6958ef418887f53db1237bbe4b3067b3ea9ec2213` |
| S1R2-05 | E constrained creative writing (+MANUAL topic) | `2d560000eba639bd21585462b65b73e9f48058d26c8f73dd1cb5240063cb5eb5` |
| S1R2-06 | F in-context passage QA | `56e11c8addd0f031eecc865d739b87b005521dc84edb17f56590c5dabc426acd` |
| S1R2-07 | G underspecified (MANUAL) | `8ecde0204c0098329c35ffbeecd4c48e741b17d4c88c81ef42d4ed11c15a97c0` |
| S1R2-08 | H non-fabrication (MANUAL) | `02830f570af6f9427076d42db99b35a407bcca2f889c16acff5413276e3a8d92` |

## Grader argv

```
python3 grade_round_s1.py <researcher_dir> <export_dir>
```

(from `et02s1/round2/examiner-B/`; exit 0 = no FAIL, 1 = any FAIL,
2 = usage error. Grades `output.content` only.)

## No-inference statement

The examiner ran **no harness submit/execute and no model inference** for
this freeze (the state dir was not initialised for the examiner, and
`et02s1/round1/` was not read). Examiner-side verification performed
before freeze, all with synthetic/non-inference means:

- Prompt sha256 recomputation and cross-file prompt equality
  (`SCENARIOS.md` vs `RESEARCHER_BRIEF.md` vs grader-embedded `PROMPTS`):
  PASS, 8/8 prompts identical, hashes match.
- `python3 -m py_compile grade_round_s1.py`: PASS.
- Grader fixture self-test on synthetic records only (positive → exit 0
  with `5 PASS 0 FAIL 3 MANUAL`; corrupted content → exit 1; no-args →
  exit 2): PASS. Fixture directories were removed after the test;
  `__pycache__` was also removed.

Round budgets frozen in the brief: 40 submissions / 120 generations /
4096 estimated context tokens / 512 output tokens / 3600 s. One resident
model at a time; switching allowed. Thermal stop 85 °C.

Parent: please hash this `FREEZE_MANIFEST.md` itself and record it in the
coordination log before removing sealed material
(`ANSWER_KEY.md`, `grade_round_s1.py` internals, and `SCENARIOS.md`
hashes are examiner-sealed; only `RESEARCHER_BRIEF.md` goes to
Researcher A).
