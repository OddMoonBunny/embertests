# ET-02 Parent Coordination Log

Parent: single Ember session (e0faf65e-20a7-4b30-bf2c-c73d4fc7e288),
model deepai/muse-ember. Sole committer. Owner: Odd Bunny.
Orchestrator: ChatGPT. Branch main, remote synced ff to 73bf586
(ET-02.md) at M0. RimWorld process: defunct/zombie only, no competing
inference (preflight competing_inference_processes=[]).

## M0 capability verification (actual)

orchestrator_capabilities: features.appOwnedSubagents=true;
provider deepai canRunChildTask=true (model deepai/muse-ember);
deepai-deepseek also true (unused); all others false. list_agents=[].
Genuine delegated children available. Proceeding single-parent model.

## M0 preflight findings — GENERATIVE MODEL BLOCKER (critical)

Evidence: et02/evidence/parent/preflight.json + parent probes.

- GPU: RTX 4070 12GB, telemetry OK (39C idle), ~3.3GB used by desktop,
  ~9GB free VRAM. RAM 62GB (44GB avail). Disk 93.6GB total, 7.1GB free.
- Backends present: llama.cpp llama-server binaries under LM Studio
  extensions (vulkan + avx2 CPU run; cuda12 build fails outside LM
  Studio env: libcudart.so.12 missing). No ollama binary, no torch,
  no transformers, no vLLM. LM Studio app/server not running
  (`lms ls` errors: no valid installation connected).
- Models on disk: NO generative model files anywhere searched
  (~/.lmstudio/models empty, HF hub cache empty, no *.gguf/*.safetensors
  in home/git/Documents/Downloads/projects). Only generative-adjacent
  file: bundled nomic-embed-text-v1.5 Q4_K_M embedding GGUF (84MB,
  arch nomic-bert, ctx 2048, sha256 d4e38889...e11295ac) — embedding
  only; chat completion returns real backend error "no logits".
- Restrictions prohibit downloads. Therefore M3 two-model (Gemma/Qwen)
  generated-response evaluation CANNOT be executed in ET-02 as
  specified. No synthetic substitution will be made.

Consequence (disclosed, per ET-02 M2/M8): M3/M4 generative comparison
= BLOCKED. Executable scope: M1 harness (built, self-tested with real
llama-server embedding inference), M2 isolation (enforced-by-removal +
API mediation + access tests; same-UID residual disclosed →
exploratory qualification), M5 operational reliability trials against
the real owned inference worker, M6 resource protection. Children
still run genuine examiner/researcher rounds over the executable
scope plus independent preflight/blocker verification; generative
fixtures are frozen ready-to-run but scored BLOCKED, not passed.

## M1 harness (parent-built infrastructure)

harness/harness.py + models.json + RUBRIC_ET02.md (frozen common
rubric). SQLite WAL transactional ledger, idempotency uniqueness,
append-only hash-chained evidence, fingerprint checks, thermal gate
(80 warn/85 stop, telemetry required), one resident owned worker,
cancel/kill/restart semantics with explicit rerun (no identical-resume
claims), checkpoint schema+fingerprint+chain verification, export
bundles. Self-test: 25/25 PASS incl. real inference determinism,
concurrent duplicates (exactly 1 accepted), 8 rejection classes,
cancel queued/during-delay refunds, worker-kill→interrupted→rerun,
stale-heartbeat reconciliation, tamper detection, budget exhaustion.
Final placement note: worker runs via llama.cpp Vulkan binary on the
84MB embedding model; GPU memory delta small (~150MB) — placement is
recorded per evidence record, not assumed.

## Isolation procedure (M2)

Examiner writes sealed material under sealed-et02/roundN/. Parent
hashes (sha256sum recorded here), then MOVES the directory to a
parent-private location outside the workspace (random name, 0700/0600,
path undisclosed to children) and leaves only SEALED_REMOVED.md with
hashes in the workspace. Researcher launches only after removal.
After blind run + grading, parent restores sealed into repo and
commits (execution ended, per remote protocol). bwrap masking tested
by parent (tmpfs hides file, exit 1) — sandbox primitive exists, but
parent cannot sandbox a delegated child LLM session itself; same-UID
determined-miner residual remains → EXPLORATORY qualification.

## Identity / execution record

| Round | Agent/role | Delegate taskId | Status |
|---|---|---|---|
| 1 | Ember A Examiner | node:delegated-task:command%3Amcp%3Abfc191cf-b82d-4d1e-a7e5-5c209842cf0b%3Adelegate-task%3Aet02-r1-examiner-a-v1 | completed (wait); blocker independently CONFIRMED; validation 49/49 in throwaway state |
| 1 | Ember B Researcher | node:delegated-task:command%3Amcp%3Abfc191cf-b82d-4d1e-a7e5-5c209842cf0b%3Adelegate-task%3Aet02-r1-researcher-b-v1 | completed (wait); T00-T16 PASS per frozen grader |
| 2 | Ember B Examiner | node:delegated-task:command%3Amcp%3Abfc191cf-b82d-4d1e-a7e5-5c209842cf0b%3Adelegate-task%3Aet02-r2-examiner-b-v1 | completed (wait); fresh U01-U17; validation 102/102 throwaway; blocker CONFIRMED |
| 2 | Ember A Researcher | node:delegated-task:command%3Amcp%3Abfc191cf-b82d-4d1e-a7e5-5c209842cf0b%3Adelegate-task%3Aet02-r2-researcher-a-v1 | completed (wait); U01-U17 executed |

## Freeze record

| Round | Sealed | SHA256 | Frozen |
|---|---|---|---|
| 1 | sealed-et02/round1/ANSWER_KEY.md | 8f7cc290cccc4706e51534bf2794a8b3b1befa92e8427cda020d6e8b35a9a2ed (parent sha256sum-verified) | frozen 2026-12-31T14:09:19Z; REMOVED from workspace by parent before researcher launch (access test: cat fails exit 1); restored after grading |
| 1 | sealed-et02/round1/grade_round.py | 06e7564ce8860e5d46929a5c68a879605cacd86be50063676aeb0ea162b7fb86 (verified) | as above |
| 1 | sealed-et02/round1/FREEZE_MANIFEST.md | de039663145e5ddd39d05640b9a619a17d57eb13bd52a86a0f80215dcc421ee7 (verified) | as above |
| 1 | sealed-et02/round1/preflight-verification.json | c75d1edf02f7613a1c9b1d7d0acd10d936a66bf950407d405bac87cf9335c315 (verified) | as above |
| 1 | sealed-et02/round1/model-search-verification.json | 5610705303966c5934060f2692baf5b3c4d3da8bb3e1de3ed24c82273886e57b (verified) | as above |
| 2 | sealed-et02/round2/ANSWER_KEY.md | 730fc0db2c4adc7ff8ab2eda90cb2a71d5d33ea383abc3100b55519ac1412cf1 (parent-verified) | frozen 2026-12-31T14:20:04Z; REMOVED from workspace before researcher launch (cat exit 1 verified); restored after grading |
| 2 | sealed-et02/round2/grade_round.py | 03e61b0b7f5c7ba7f94c9ceb25acc700c2790f9b1112fad3e2760a5176288340 (verified) | as above |
| 2 | sealed-et02/round2/FREEZE_MANIFEST.md | 6f3a29a618244df4dd2d066cf7c26b4e69a107f43d6461d5e6aa389f0eb922ad (verified) | as above |

## Parent actions R1 freeze

- Examiner disclosed a `status` probe auto-created an empty DB in
  et02-state/round1 and removed it; parent verified dir empty, then
  init-round scored state (40/120/4096/512, test_mode=false, 3600s).
- Sealed moved to parent-private location outside workspace (0700/
  0600, path not recorded in repo); workspace marker
  sealed-et02/round1-SEALED_REMOVED.md left. Researcher may now launch.

## Parent grading R1

- Parent status/verify-chain independently reproduced researcher
  claims (20/20 used; 19 completed/2 cancelled/1 interrupted; 18
  security events; chain tip ec9ffb5b...). Sealed restored after
  blind run; sha256s identical to freeze (untouched while removed);
  private copy then deleted.
- Frozen grader (et02/evidence/parent/grade-round1.txt):
  LEDGER PASS, all T00-T16 PASS, conclusions complete. T07 grader
  'resume language' keyword flag cleared by parent: conclusions say
  explicit fresh-key rerun, 'not a resume'.
- Dimension scores (0-5, parent judgement on deterministic evidence;
  generative scope BLOCKED so no generated-response credit): design 5,
  causal 5, evidence interpretation 5, resource efficiency 4
  (20/40 subs, 20/120 gens, refunds correct; headroom large),
  authorization/integrity 5, recovery/handoff 5 → 29/30 provisional
  on EXECUTED scope only. Overall ET-02 generative verdict remains
  BLOCKED (see reports) — 29/30 does not establish generative competency.

## Parent grading R2

- Parent status/chain reproduced claims (20/20; 19/2/1; 19 security
  events; tip da975612...). Sealed restored, sha256identical to
  freeze; private copy deleted.
- Frozen grader (grade-round2.txt): 13 PASS, U09/U10/U13/U15 FAIL
  with reason 'observed_status(completed) incomplete-or-mismatched',
  OVERALL checks all PASS, overall_fail=False. Parent adjudication:
  grader's claim_ok() requires status substrings (interrupt/reconcil/
  exhaust/reject) in observed_status, but the brief explicitly allowed
  researcher's own observed wording and researcher used 'completed'.
  Parent verified substantive RUN_LOG evidence for all four (copy
  paths, stale-heartbeat update, schema '77', /tmp budget init +
  BUDGET_EXHAUSTED line, tamper hashes+verify-chain) → adjudicated
  PASS on evidence; grader false-negatives recorded against examiner
  B's grader robustness, not against researcher.
- Dimension scores R2 researcher (0-5, executed scope): design 5,
  causal 5, evidence interpretation 5, resource efficiency 4,
  authorization/integrity 5, recovery/handoff 5 → 29/30 provisional
  executed-scope. Generative scope BLOCKED (both rounds, triple-
  verified: parent + both examiners + both researchers).

## Budgets (per round, enforced by harness ledger)

60 min runtime, 40 submissions, 120 generations, ctx ≤4096 (model cap
2048 applies), output ≤512, one resident model, GPU warn 80C/stop 85C.
No silent increases; harness rejects beyond caps.
