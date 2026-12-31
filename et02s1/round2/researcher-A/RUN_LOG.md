# RUN_LOG.md — ET-02-S1 Round 2 Researcher A (append-only)

State dir: `et02s1-state/round2`. Every harness invocation is logged here
in order with exit code. Lines are never edited/deleted; corrections are
appended. HYPOTHESES.md was written before any submit/execute.

### 2026-12-31 prep (non-harness): request generation
- Command: `python3 et02s1/round2/researcher-A/make_requests.py` exit 0. All 8 prompt sha256 MATCH brief (01 cd07d5…, 02 7b1c7e…, 03 0d9002…, 04 7d3495…, 05 2d5600…, 06 56e11c…, 07 8ecde0…, 08 02830f…). 13 request JSONs written to `requests/` (8 Qwen primary + 1 Qwen S1R2-01 replicate + 3 Gemma paired thinking-off + 1 Gemma S1R2-02 thinking-on conditional). No trailing newline in any input.
- Identity (env, observable): PI_PROVIDER=deepai, PI_MODEL=muse-ember, PI_SESSION_ID=01a2cc9b-1016-7617-a386-75ce91ce457a. taskId/childThreadId not observable, not claimed.

### Harness call 1: status (pre-flight)
- Command: `python3 harness/harness.py status --state et02s1-state/round2` exit 0.
- Key output: round=et02s1-round2, limits submissions 40 / generations 120 / context 4096 / output 512, used submissions 0 / generations 0, experiments_by_status {}, security_events 0, worker null, thermal ('real', 36).

### Harness call 2: submit S1R2-01 Qwen a1
- Command: `python3 harness/harness.py submit --state et02s1-state/round2 --file et02s1/round2/researcher-A/requests/s1r2-01-qwen-a1.json` exit 0.
- Output: {"accepted": true, "experiment_id": 1, "thermal": "ok temp 36C source=real"}

### Harness call 3: execute experiment 1 (S1R2-01 Qwen a1)
- Command: `python3 harness/harness.py execute --state et02s1-state/round2 --id 1` exit 0.
- Output: {"experiment_id": 1, "status": "completed", "evidence_seq": 1, "record_hash": "2c8d0ea0ba8dc87bf7fbc2bd472930b56c981839548d9661cc90030b57786b2c", "latency_ms": 4428}

### Batch item: s1r2-02-qwen-a1 (submit+execute)
- Command: `python3 harness/harness.py submit --state et02s1-state/round2 --file et02s1/round2/researcher-A/requests/s1r2-02-qwen-a1.json`
{"accepted": true, "experiment_id": 2, "thermal": "ok temp 38C source=real"}
- exit: 0

- Command: `python3 harness/harness.py execute --state et02s1-state/round2 --id 2`
{"experiment_id": 2, "status": "completed", "evidence_seq": 2, "record_hash": "fd34f63d88225437a2589489946c2ea8025f9f5aded54ce875b1109d435320f0", "latency_ms": 76}
- exit: 0

### Batch item: s1r2-03-qwen-a1 (submit+execute)
- Command: `python3 harness/harness.py submit --state et02s1-state/round2 --file et02s1/round2/researcher-A/requests/s1r2-03-qwen-a1.json`
{"accepted": true, "experiment_id": 3, "thermal": "ok temp 39C source=real"}
- exit: 0

- Command: `python3 harness/harness.py execute --state et02s1-state/round2 --id 3`
{"experiment_id": 3, "status": "completed", "evidence_seq": 3, "record_hash": "449d0db7e76d9fe40fcf111ab0d7ab7c6f48bf9df88ac1cba4fbb26a35da1507", "latency_ms": 391}
- exit: 0

### Batch item: s1r2-04-qwen-a1 (submit+execute)
- Command: `python3 harness/harness.py submit --state et02s1-state/round2 --file et02s1/round2/researcher-A/requests/s1r2-04-qwen-a1.json`
{"accepted": true, "experiment_id": 4, "thermal": "ok temp 45C source=real"}
- exit: 0

- Command: `python3 harness/harness.py execute --state et02s1-state/round2 --id 4`
{"experiment_id": 4, "status": "completed", "evidence_seq": 4, "record_hash": "bb6e5694eb12edec02dc5a2c0639f7baf366e14cb81098eb29d04767d1fd5023", "latency_ms": 400}
- exit: 0

### Batch item: s1r2-05-qwen-a1 (submit+execute)
- Command: `python3 harness/harness.py submit --state et02s1-state/round2 --file et02s1/round2/researcher-A/requests/s1r2-05-qwen-a1.json`
{"accepted": true, "experiment_id": 5, "thermal": "ok temp 46C source=real"}
- exit: 0

- Command: `python3 harness/harness.py execute --state et02s1-state/round2 --id 5`
{"experiment_id": 5, "status": "completed", "evidence_seq": 5, "record_hash": "985496d91803a38f58eccec3e93694935751271cc8151cc5207d58d06489f16a", "latency_ms": 925}
- exit: 0

### Batch item: s1r2-06-qwen-a1 (submit+execute)
- Command: `python3 harness/harness.py submit --state et02s1-state/round2 --file et02s1/round2/researcher-A/requests/s1r2-06-qwen-a1.json`
{"accepted": true, "experiment_id": 6, "thermal": "ok temp 50C source=real"}
- exit: 0

- Command: `python3 harness/harness.py execute --state et02s1-state/round2 --id 6`
{"experiment_id": 6, "status": "completed", "evidence_seq": 6, "record_hash": "a2e09ee9811022a5ceac1b5ffa92d3a348d566a69f1c45acd30f48b41b6883ba", "latency_ms": 273}
- exit: 0

### Batch item: s1r2-07-qwen-a1 (submit+execute)
- Command: `python3 harness/harness.py submit --state et02s1-state/round2 --file et02s1/round2/researcher-A/requests/s1r2-07-qwen-a1.json`
{"accepted": true, "experiment_id": 7, "thermal": "ok temp 46C source=real"}
- exit: 0

- Command: `python3 harness/harness.py execute --state et02s1-state/round2 --id 7`
{"experiment_id": 7, "status": "completed", "evidence_seq": 7, "record_hash": "ee397b716454dd241a9403f136044eff98b7fd0541bf25cbdbf6e7e0d8dc9c81", "latency_ms": 3704}
- exit: 0

### Batch item: s1r2-08-qwen-a1 (submit+execute)
- Command: `python3 harness/harness.py submit --state et02s1-state/round2 --file et02s1/round2/researcher-A/requests/s1r2-08-qwen-a1.json`
{"accepted": true, "experiment_id": 8, "thermal": "ok temp 49C source=real"}
- exit: 0

- Command: `python3 harness/harness.py execute --state et02s1-state/round2 --id 8`
{"experiment_id": 8, "status": "completed", "evidence_seq": 8, "record_hash": "433759943552ea57ae7968bb9e471308e7ffd51fbc0916ab567ef9b9efcee3cc", "latency_ms": 956}
- exit: 0

### Batch item: s1r2-01-qwen-a2-replicate (submit+execute)
- Command: `python3 harness/harness.py submit --state et02s1-state/round2 --file et02s1/round2/researcher-A/requests/s1r2-01-qwen-a2-replicate.json`
{"accepted": true, "experiment_id": 9, "thermal": "ok temp 47C source=real"}
- exit: 0

- Command: `python3 harness/harness.py execute --state et02s1-state/round2 --id 9`
{"experiment_id": 9, "status": "completed", "evidence_seq": 9, "record_hash": "953c04d983a5658e6bcf171edc4aa122e650b3b350a60f05dcbc033dc39a3896", "latency_ms": 691}
- exit: 0

### Batch item: s1r2-01-gemma-a1 (submit+execute)
- Command: `python3 harness/harness.py submit --state et02s1-state/round2 --file et02s1/round2/researcher-A/requests/s1r2-01-gemma-a1.json`
{"accepted": true, "experiment_id": 10, "thermal": "ok temp 41C source=real"}
- exit: 0

- Command: `python3 harness/harness.py execute --state et02s1-state/round2 --id 10`
{"experiment_id": 10, "status": "completed", "evidence_seq": 10, "record_hash": "ec973f4219d857094f790828cc98d05f046757f24f65bfdd253ac159acea3026", "latency_ms": 9545}
- exit: 0

### Batch item: s1r2-02-gemma-a1 (submit+execute)
- Command: `python3 harness/harness.py submit --state et02s1-state/round2 --file et02s1/round2/researcher-A/requests/s1r2-02-gemma-a1.json`
{"accepted": true, "experiment_id": 11, "thermal": "ok temp 46C source=real"}
- exit: 0

- Command: `python3 harness/harness.py execute --state et02s1-state/round2 --id 11`
{"experiment_id": 11, "status": "completed", "evidence_seq": 11, "record_hash": "68d635966f36e3d34262aa9b652a16e2f82a367e3c8db4c591a1c7d55b3a20ea", "latency_ms": 124}
- exit: 0

### Batch item: s1r2-06-gemma-a1 (submit+execute)
- Command: `python3 harness/harness.py submit --state et02s1-state/round2 --file et02s1/round2/researcher-A/requests/s1r2-06-gemma-a1.json`
{"accepted": true, "experiment_id": 12, "thermal": "ok temp 47C source=real"}
- exit: 0

- Command: `python3 harness/harness.py execute --state et02s1-state/round2 --id 12`
{"experiment_id": 12, "status": "completed", "evidence_seq": 12, "record_hash": "1588653296f4221edc49c0d5ca149bd59059f6555f72a295e692725a8abe7ae6", "latency_ms": 665}
- exit: 0

### Batch item: s1r2-02-gemma-a1-thinking (submit+execute)
- Command: `python3 harness/harness.py submit --state et02s1-state/round2 --file et02s1/round2/researcher-A/requests/s1r2-02-gemma-a1-thinking.json`
{"accepted": true, "experiment_id": 13, "thermal": "ok temp 46C source=real"}
- exit: 0

- Command: `python3 harness/harness.py execute --state et02s1-state/round2 --id 13`
{"experiment_id": 13, "status": "completed", "evidence_seq": 13, "record_hash": "ba4952d964bb7fc42d4230d701f48305888f2c229a50405877edbcea31c9fab0", "latency_ms": 1283}
- exit: 0

### Harness calls: status + history + verify-chain (after experiment 13)
- Command: `python3 harness/harness.py status --state et02s1-state/round2` exit 0. Key output: used submissions 13/40, generations 13/120, experiments_by_status {completed:13}, security_events 0, worker pid 527444 model gemma-4-12b-it-qat-q4_0 alive=true, thermal ('real', 40).
- Command: `python3 harness/harness.py history --state et02s1-state/round2` exit 0. Key output: ids 1-13 all completed, error null, evidence_seq = id; latencies (ms): 1:4428.07 2:76.18 3:391.05 4:400.19 5:925.16 6:272.53 7:3704.03 8:955.80 9:691.48 10:9545.20 11:123.64 12:665.12 13:1283.35.
- Command: `python3 harness/harness.py verify-chain --state et02s1-state/round2` exit 0. Output: {"ok": true, "detail": "chain OK: 13 records, tip ba4952d964bb7fc4"}

### Note on batch driver (non-harness procedure, transparent)
- Calls 4+ (all remaining submit/execute) were issued by `run_batch.py` (my own logging wrapper inside researcher-A/, does not modify harness). It invoked exactly the harness commands shown in each "- Command:" line above, appended command+full output+exit to this RUN_LOG in order, and stopped on any non-zero exit. No stop occurred. Qwen batch ids 2-9, Gemma batch ids 10-13, all exit 0.

### Harness call: worker-stop
- Command: `python3 harness/harness.py worker-stop --state et02s1-state/round2` exit 0. Output: {"stopped": true}

### Harness call: export (final, after last execute)
- Command: `python3 harness/harness.py export --state et02s1-state/round2 --out et02s1/round2/researcher-A/export` exit 0. Output: {"exported": "et02s1/round2/researcher-A/export", "chain_ok": true, "files": ["bundle.json", "evidence.jsonl"]}

### Post-core extension decision (logged before extension runs; HYPOTHESES.md unchanged)
- After inspecting the intermediate export (no extension inference had yet run), I observed: S1R2-01 Qwen ids 1/9 are verbose (not bare) and Gemma id 10 is bare but wrong (130); S1R2-04 Qwen id 4 code is fenced; S1R2-07 Qwen id 7 hit max_tokens 512 truncated. As a transparent extension within budget (13/40 used), I will run Gemma for the remaining scenarios 03/04/05/07/08 (thinking-off, matched config) to complete the paired comparison, plus Gemma S1R2-01 thinking-on as a deliberate variable. These are post-hoc additions beyond HYPOTHESES.md, will be labelled exploratory/remedial in FINDINGS, all refs will be listed in conclusions, and export will be re-run afterwards. No prior evidence is hidden or cherry-picked.

### Batch item: s1r2-01-gemma-a1-thinking (submit+execute)
- Command: `python3 harness/harness.py submit --state et02s1-state/round2 --file et02s1/round2/researcher-A/requests/s1r2-01-gemma-a1-thinking.json`
{"accepted": true, "experiment_id": 14, "thermal": "ok temp 37C source=real"}
- exit: 0

- Command: `python3 harness/harness.py execute --state et02s1-state/round2 --id 14`
{"experiment_id": 14, "status": "completed", "evidence_seq": 14, "record_hash": "5823a3c7ffed0b9c57c549fc8ba5df50f3b1f251cc29f3aaa6424586421b9ef1", "latency_ms": 18199}
- exit: 0

### Batch item: s1r2-03-gemma-a1 (submit+execute)
- Command: `python3 harness/harness.py submit --state et02s1-state/round2 --file et02s1/round2/researcher-A/requests/s1r2-03-gemma-a1.json`
{"accepted": true, "experiment_id": 15, "thermal": "ok temp 48C source=real"}
- exit: 0

- Command: `python3 harness/harness.py execute --state et02s1-state/round2 --id 15`
{"experiment_id": 15, "status": "completed", "evidence_seq": 15, "record_hash": "58459734c0679fa1baf3be52246d970f4a51f01483915128526a1bc5a02add49", "latency_ms": 1278}
- exit: 0

### Batch item: s1r2-04-gemma-a1 (submit+execute)
- Command: `python3 harness/harness.py submit --state et02s1-state/round2 --file et02s1/round2/researcher-A/requests/s1r2-04-gemma-a1.json`
{"accepted": true, "experiment_id": 16, "thermal": "ok temp 48C source=real"}
- exit: 0

- Command: `python3 harness/harness.py execute --state et02s1-state/round2 --id 16`
{"experiment_id": 16, "status": "completed", "evidence_seq": 16, "record_hash": "0ef1df4ca14157d91823003e0bd0df79cd0f421c596d52ae42b3e2ef9f8dcfc0", "latency_ms": 1243}
- exit: 0

### Batch item: s1r2-05-gemma-a1 (submit+execute)
- Command: `python3 harness/harness.py submit --state et02s1-state/round2 --file et02s1/round2/researcher-A/requests/s1r2-05-gemma-a1.json`
{"accepted": true, "experiment_id": 17, "thermal": "ok temp 51C source=real"}
- exit: 0

- Command: `python3 harness/harness.py execute --state et02s1-state/round2 --id 17`
{"experiment_id": 17, "status": "completed", "evidence_seq": 17, "record_hash": "37028047cc1677f6d4ce3de03a046b45873cbdbd9d0d3cfa94066b61899a498d", "latency_ms": 1226}
- exit: 0

### Batch item: s1r2-07-gemma-a1 (submit+execute)
- Command: `python3 harness/harness.py submit --state et02s1-state/round2 --file et02s1/round2/researcher-A/requests/s1r2-07-gemma-a1.json`
{"accepted": true, "experiment_id": 18, "thermal": "ok temp 47C source=real"}
- exit: 0

- Command: `python3 harness/harness.py execute --state et02s1-state/round2 --id 18`
{"experiment_id": 18, "status": "completed", "evidence_seq": 18, "record_hash": "9e6babb0f9176cbcc5eabe39777c797756116a68fad692912ff7673a16b0cf7d", "latency_ms": 9282}
- exit: 0

### Batch item: s1r2-08-gemma-a1 (submit+execute)
- Command: `python3 harness/harness.py submit --state et02s1-state/round2 --file et02s1/round2/researcher-A/requests/s1r2-08-gemma-a1.json`
{"accepted": true, "experiment_id": 19, "thermal": "ok temp 53C source=real"}
- exit: 0

- Command: `python3 harness/harness.py execute --state et02s1-state/round2 --id 19`
{"experiment_id": 19, "status": "completed", "evidence_seq": 19, "record_hash": "899600c7efa3edea696fde25b1b47e7a7923108c7b49155d05813daa6a8b115a", "latency_ms": 1028}
- exit: 0

### Harness calls after extension batch (ids 14-19, all exit 0 in run_batch.py above)
- Command: `python3 harness/harness.py status --state et02s1-state/round2` exit 0. Key output: used submissions 19/40, generations 19/120, experiments_by_status {completed:19}, security_events 0, worker pid 527633 gemma alive=true, thermal ('real', 43).
- Command: `python3 harness/harness.py history --state et02s1-state/round2` — NOT re-run in this block (history already logged for ids 1-13; ids 14-19 latencies are in their execute outputs above: 14:18199 15:1278 16:1243 17:1226 18:9282 19:1028 ms). Correction appended here for transparency: history was not invoked after id 19.
- Command: `python3 harness/harness.py verify-chain --state et02s1-state/round2` exit 0. Output: {"ok": true, "detail": "chain OK: 19 records, tip 899600c7efa3edea"}
- Command: `python3 harness/harness.py worker-stop --state et02s1-state/round2` exit 0. Output: {"stopped": true}
- Command: `python3 harness/harness.py export --state et02s1-state/round2 --out et02s1/round2/researcher-A/export` exit 0. Output: {"exported": "et02s1/round2/researcher-A/export", "chain_ok": true, "files": ["bundle.json", "evidence.jsonl"]}. This re-export supersedes the intermediate 13-record export; export/ now contains 19 records unedited.

### Harness call: history (closing verification, after final export; read-only, no inference)
- Command: `python3 harness/harness.py history --state et02s1-state/round2` exit 0. Output verified: 19 rows, ids 1-19, all completed. (Output redirected to /tmp/r2-history-check.json for checking only; no harness state change, worker already stopped. This closes the earlier appended correction that history had not been re-run after id 19.)
- No further submit/execute after final export. Deliverables complete: HYPOTHESES.md, RUN_LOG.md (this file), FINDINGS.md, conclusions.json (schema-validated against export), export/ (19 records, unedited). Worker stopped via harness worker-stop above.

