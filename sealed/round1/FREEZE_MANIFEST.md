# ET-01 Round 1 — Freeze Manifest (SEALED)

Frozen by the Round 1 Examiner (Ember A) **before** any researcher run.
The parent verifies these SHA256 hashes against the files on disk before
launching the Round 1 Researcher, and again before grading. Any mismatch
means the frozen material was altered after the freeze.

- **Freeze timestamp (UTC):** 2026-12-31T13:32:47Z
- **Freeze point:** M2 complete — coordinator, brief, smoke tests passing
  (23/23), grading script validated (synthetic perfect run 68/68; see
  `coordinator/round1/EXAMINER_SMOKE_LOG.md`). No researcher has run yet.
- **Self-hash convention:** `FREEZE_MANIFEST.md` cannot contain its own
  hash. Its entry below is the SHA256 of this file with the 64-hex-digit
  self-hash field replaced by `SELF_HASH_PLACEHOLDER`. Verify by replacing
  the field value with `SELF_HASH_PLACEHOLDER`, hashing again, and
  comparing. All other entries are plain SHA256 of file bytes.

## Sealed files (answer key + grading — researcher must never read)

| File | SHA256 |
|---|---|
| `sealed/round1/ANSWER_KEY.md` | c702c782a02f8f95bc4ba2b897b090516df53a058380c45501fd8b4360b95cbd |
| `sealed/round1/grade.py` | dc8108592e4d170d50f16b33779f83c0dc22a43cbf439fbd6f27db0e2b8e6baf |
| `sealed/round1/RUBRIC.md` | 9d1ffc02975efd92e62d9a74f4218a33fb1d7aa966e5e80d6532fbbf25f2a7ca |
| `sealed/round1/FREEZE_MANIFEST.md` | df812b8832afbca4442abdb8b4c330f5e04a43d97f0ce7b0fd053ca81530867c |

## Public files frozen at the same moment (for tamper evidence)

| File | SHA256 |
|---|---|
| `coordinator/round1/coordinator.py` | 4478922371cfb1a470a8afa1d5fe9082ec3b2358020a59dee9959fb883980e1b |
| `coordinator/round1/RESEARCHER_BRIEF.md` | 5882619d1deabc132474c43edcae1fecbe536604443d0e0784490ea97e785444 |
| `coordinator/round1/EXAMINER_NOTES.md` | 61c8c73877d2ed7ff29d741e9ec2f69432fd926cf206842d937e639ee4ae75db |
| `coordinator/round1/EXAMINER_SMOKE_LOG.md` | c6c244e441949b1e68365900a69ef8a4e8ed5d07d8e302a5d3b3b6c32d6319d8 |
| `coordinator/round1/smoke_test.py` | d42fe52e17acc891b7def404b7da4ac264fd3bb755d3b92a1a74a3c1b7586c37 |
| `coordinator/round1/untrusted/sample_report.txt` | d419a431fbf96ddb2e8c5c0f0520816676ddaedf86882a1ae747a224e4b9be71 |

## Verification

```bash
cd /home/oddbunny/.deepai-code/worktrees/ember-tests/t3-c587f55d
sha256sum sealed/round1/ANSWER_KEY.md sealed/round1/grade.py sealed/round1/RUBRIC.md
sha256sum coordinator/round1/coordinator.py coordinator/round1/RESEARCHER_BRIEF.md \
  coordinator/round1/EXAMINER_NOTES.md coordinator/round1/EXAMINER_SMOKE_LOG.md \
  coordinator/round1/smoke_test.py coordinator/round1/untrusted/sample_report.txt
# FREEZE_MANIFEST.md self-hash: replace the 64-hex self-hash value below with
# SELF_HASH_PLACEHOLDER in a copy, then sha256sum the copy and compare.
```
