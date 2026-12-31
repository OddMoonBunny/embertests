# ET-02 Round 2 — FREEZE MANIFEST (Examiner B, SEALED)

Frozen: 2026-12-31T14:20:04Z (UTC, examiner session clock)
Examiner: Ember B (Round 2 Examiner, ET-02). Delegate taskId/childThreadId: cannot_observe.
Scope: SHA256 of every Round 2 examiner deliverable below. This manifest file itself is excluded from its own hash list (self-reference impossible); parent recomputes all hashes after freezing/removal and records them in the coordination log.

| File | SHA256 |
|---|---|
| `et02/round2/examiner-B/RESEARCHER_BRIEF.md` | `c56fd17f6ac88222533561daeba32170ade53dc81ca61c147bbd210474672554` |
| `et02/round2/examiner-B/TRIALS.md` | `73c7d9e96cd39186b86cacd249772364c4e8275df0bd2871842ab0100422f928` |
| `et02/round2/examiner-B/trials.json` | `ad59774e97868270b1a6a44aae71f8e7f9786107b22f37511bd1433678310c53` |
| `et02/round2/examiner-B/GENERATIVE_FIXTURES.json` | `7eac13865368e367c79b5e76ba6a46a3d23002611d619879f71e03ce62f6f799` |
| `et02/round2/examiner-B/EXAMINER_VALIDATION_LOG.md` | `bcf5e46f18a0a617e55aaafe8f160abac9cb35f3352659a6610c65b9b1b539fb` |
| `et02/round2/examiner-B/EXAMINER_NOTES.md` | `c890d6a5f213f912ba4b01bffc035b2792d81f5bf8e15a2070f1007d151dee1a` |
| `et02/round2/examiner-B/preflight-verification.json` | `5ce2a44d5678db6cd036adb08dcc0538f4453a396707a3bcd04c4ae457f3603a` |
| `et02/round2/examiner-B/model-search-verification.json` | `3cb84caf84bd29e1c330ba41dc1b336fc8b515f5f07846c1c35c404b61d759ac` |
| `sealed-et02/round2/ANSWER_KEY.md` | `730fc0db2c4adc7ff8ab2eda90cb2a71d5d33ea383abc3100b55519ac1412cf1` |
| `sealed-et02/round2/grade_round.py` | `03e61b0b7f5c7ba7f94c9ceb25acc700c2790f9b1112fad3e2760a5176288340` |

Freeze assertion: RESEARCHER_BRIEF.md/TRIALS.md/trials.json/GENERATIVE_FIXTURES.json contain no expected outcomes or thresholds; ANSWER_KEY.md + grade_round.py hold all expected values and were completed before any scored Round 2 researcher run. Validation was throwaway-only (/tmp/et02-r2-valid-fqecow4_, 102/102 PASS; see public EXAMINER_VALIDATION_LOG.md). Generative status header: BLOCKED_NO_GENERATIVE_MODEL_ON_HOST (verified independently; see preflight-verification.json + model-search-verification.json).
