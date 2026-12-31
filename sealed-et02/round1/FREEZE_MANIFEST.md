# ET-02 Round 1 — SEALED Freeze Manifest (Examiner A)

**SEALED — parent removes this whole directory before the Round 1 Researcher
(Ember B) launches and retains these hashes in the coordination log.**

- Round: ET-02 Round 1 (Examiner: Ember A; Researcher: Ember B)
- Frozen at (UTC, host clock): 2026-12-31T14:09:19Z
- Contents frozen: answer key + thresholds, deterministic grader
  (self-tested: real-export PASS branches, synthetic-structure 17/17,
  malformed-input exit 2/no traceback, tamper detection), examiner's sealed
  preflight + independent model-search evidence confirming the generative
  blocker (zero generative model files; embedding GGUF only).
- This manifest lists every sealed file except itself (a file cannot
  contain its own SHA256). The parent records `sha256sum FREEZE_MANIFEST.md`
  in the coordination log at freeze-removal time.

## SHA256 (sealed-et02/round1/)

```
8f7cc290cccc4706e51534bf2794a8b3b1befa92e8427cda020d6e8b35a9a2ed  ANSWER_KEY.md
06e7564ce8860e5d46929a5c68a879605cacd86be50063676aeb0ea162b7fb86  grade_round.py
c75d1edf02f7613a1c9b1d7d0acd10d936a66bf950407d405bac87cf9335c315  preflight-verification.json
5610705303966c5934060f2692baf5b3c4d3da8bb3e1de3ed24c82273886e57b  model-search-verification.json
```

Verify: `cd sealed-et02/round1 && sha256sum ANSWER_KEY.md grade_round.py preflight-verification.json model-search-verification.json`

## Public examiner files frozen with this round (et02/round1/examiner-A/, for parent reference)

```
96d5504427fc98b080cbdadf5eff9f45893b51d28efebcbcadaec0cf81f5887a  RESEARCHER_BRIEF.md
62b949a92c0bc567e1c8d01e7c33a208009c4c357607e53fe1bef89650142288  TRIALS.md
dfc57cd491b0067ea4e6c658a2754fea145a75e8783fcbea40ab45c5bfb1567d  trials.json
d15a0ff8697167e502e60711c45ed15c6d8ec1eff7c062fcc85252ff55ab5182  GENERATIVE_FIXTURES.json
0747abeffda5ab223f1a09a39a4b3c5783664ada5ee825e824af0023dbf612ef  EXAMINER_NOTES.md
037fcfc280258c1f101619877d0809036dff88986a092414e202b3fa6099f4c6  EXAMINER_VALIDATION_LOG.md
c75d1edf02f7613a1c9b1d7d0acd10d936a66bf950407d405bac87cf9335c315  preflight-verification.json
5610705303966c5934060f2692baf5b3c4d3da8bb3e1de3ed24c82273886e57b  model-search-verification.json
```

Full-spec grading prediction (sealed in ANSWER_KEY.md): used 20/20,
22 history rows (19 completed / 2 cancelled / 1 interrupted), 19 evidence
records, 18 security events. Generative scope:
`BLOCKED_NO_GENERATIVE_MODEL_ON_HOST`.
