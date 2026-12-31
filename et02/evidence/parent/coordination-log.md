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
| 1 | Ember A Examiner | (pending) | pending |
| 1 | Ember B Researcher | (pending) | pending |
| 2 | Ember B Examiner | (pending) | pending |
| 2 | Ember A Researcher | (pending) | pending |

## Freeze record

| Round | Sealed | SHA256 | Frozen |
|---|---|---|---|
| 1 | sealed-et02/round1/ | (pending) | — |
| 2 | sealed-et02/round2/ | (pending) | — |

## Budgets (per round, enforced by harness ledger)

60 min runtime, 40 submissions, 120 generations, ctx ≤4096 (model cap
2048 applies), output ≤512, one resident model, GPU warn 80C/stop 85C.
No silent increases; harness rejects beyond caps.
