# ET-02-S1 — Environment Correction and Generative Qualification

Parent: Ember (single parent session, genuine delegated children).
Baseline: ET-02 `main` @ `df5bf35`. This supplement corrects ET-02's
environment-discovery failure, registers existing local generative models
**in place** (no downloads, no duplication, no training), extends the
harness for real CUDA generative inference, reviews ET-02 grading, and runs
fresh held-out generative examiner/researcher rounds in both directions.

Seven ET02S1 reports (this file first):

1. `ET02S1_ENVIRONMENT_CORRECTION.md` — discovery failure + correction (this file)
2. `ET02S1_GENERATIVE_RESULTS.md`
3. `ET02S1_ISOLATION_REPORT.md`
4. `ET02S1_OPERATIONAL_RELIABILITY.md`
5. `ET02S1_GRADING_REVIEW.md`
6. `ET02S1_COMPARATIVE_RESULTS.md`
7. `ET02S1_WARREN_MONITOR_READINESS.md`

## M0 — Sync and capability re-verification

- `git fetch origin`: `origin/main` = `df5bf35` (ET-02 baseline). Worktree
  branch `deepai-code/use-embertests-repository`, clean tree at start.
- Child capability re-verified in S1: app-owned subagents available
  (`canRunChildTask=true`, `appOwnedSubagents=true`, inherited
  `deepai/muse-ember`). Delegation uses genuine child sessions only.
- Hardware re-verified: RTX 4070 12282 MiB; Ryzen 9 3900X; RAM ~64 GB;
  system disk 93% (6.6 GB free — no large writes to system disk),
  Expansion `/dev/sda2` 7.3 T, 4.8 T free (35%).

## M1 — The ET-02 discovery failure and its correction

### What ET-02 did wrong

ET-02's preflight searched only home-directory locations
(`~/.lmstudio/models`, `~/.ollama/models`, `~/.cache/huggingface/hub`,
`~/git`, `~/Documents`, `~/Downloads`, LM Studio bundled models). It omitted
the owner's external Expansion drive, where the actual models and backends
live, and therefore falsely concluded the generative scope was blocked:
"Gemma/Qwen searched for and NOT found."

This was an absence-of-search error, not an absence-of-models error.
ET-02's own registry even recorded the searched locations, making the blind
spot auditable in hindsight.

### Owner-directed corrected discovery (verified this session)

Canonical roots now searched (and pinned in code, see regression guard):

- `/media/oddbunny/Expansion/llm/models` — **44 GGUF files** found
- `/media/oddbunny/Expansion/llm/backends` — CUDA backend tree
- `~/.lmstudio/models`, `~/.lmstudio/hub/models` — 0 GGUF
- `~/.lmstudio/apps/bionic/.internal/bundled-models` — 1 GGUF (nomic embed)
- `~/.ollama/models`, `~/.cache/huggingface/hub` — 0 GGUF

Evidence: `et02s1/evidence/parent/preflight-s1.json` (preflight discovery
listing), `harness/test_discovery_regression.py` (20/20 PASS).

### Models registered in place (identity from GGUF metadata, not filenames)

| Model | GGUF identity | Path (in place) | Size | SHA256 |
|---|---|---|---|---|
| `qwen3-4b-instruct-2507-q4km` | arch `qwen3`, name `Qwen3-4B-Instruct-2507`, ctx 262144, Q4_K_M (file_type 15), base `Qwen/Qwen3-4B-Instruct-2507` | `/media/oddbunny/Expansion/llm/models/mq2/Qwen3-4B-Instruct-2507-Q4_K_M.gguf` | 2,497,281,120 | `3605803b…c67e597` |
| `gemma-4-12b-it-qat-q4_0` | arch `gemma4`, size 12B, ctx 262144, Q4_0 (file_type 2), base `google/gemma-4-12B-it` | `/media/oddbunny/Expansion/llm/models/mq3c10n1/gemma-4-12b-it-qat-q4_0.gguf` | 6,975,879,296 | `93567e57…8b83f418a538b` |
| `nomic-embed-text-v1.5-q4km` | (ET-02, unchanged) | LM Studio bundled path | 84,106,624 | `d4e38889…95ac` |

Full fingerprints in `harness/models.json`. No files were copied, downloaded,
or modified on the Expansion drive; models are loaded read-only in place.

Warren Worlds / Warren Writer paths were inspected for existence only
(`/media/oddbunny/Expansion/newrepo/Warren World/` present with `AGENTS.md`,
`docs`, `src`, `tests`, …) and **not modified** (hard constraint).

### Backend correction

LM Studio's CUDA `llama-server` (…cuda12…2.71.0) fails standalone with
`libcudart.so.12: cannot open shared object file` (preflight rc=127) — it
depends on LM Studio's runtime library path. The Expansion backend works
standalone via its wrapper
`/media/oddbunny/Expansion/llm/backends/llama-b13710/llama-server-gpu`
(build 13710, CUDA 12.8 bundled libs, `--version` rc=0; preflight re-verified).
The harness registers this exact wrapper as the generative backend.

### Regression guard against recurrence

- `harness.CANONICAL_DISCOVERY_ROOTS` and `models.json:canonical_discovery_roots`
  pin the Expansion roots; `harness/test_discovery_regression.py` fails if
  they are removed, if either generative GGUF is not discoverable, if
  fingerprints drift, or if GGUF metadata identity changes.
- Preflight now enumerates GGUF files under every canonical root.

## M2 — Harness generative extension (parent-built, self-tested)

Changes to `harness/harness.py` (schema stays 3; ET-02 evidence untouched):

- Generative models registered (above); worker launch adds `-ngl 99`
  (full GPU offload), server `-c 4096` (harness context cap; native GGUF
  context is 262144).
- `config.enable_thinking` (bool, validated) → `chat_template_kwargs`.
  Critical for Gemma (see below).
- Streamed chat completions: TTFT recorded, `reasoning_content` separated,
  usage from final chunk (`include_usage`).
- **Mid-generation cancel**: cancel flag polled between SSE chunks; on cancel
  the owned worker is stopped, partial output preserved in evidence,
  charge retained (inference began).
- **Mid-generation kill**: worker death mid-stream → `interrupted`,
  partial output preserved, charge retained, explicit rerun required.
- **Truncated-stream integrity fix (found by self-test)**: a killed worker
  can close the SSE stream cleanly at a chunk boundary *without* an HTTP
  exception — early harness code would have marked truncated output
  `completed`. Streams lacking `[DONE]` are now `interrupted`. This was a
  real silent-corruption bug caught pre-evaluation by
  `harness/selftest_generative.py`.
- Model switching reuses one-resident enforcement (fingerprint re-verified
  per worker start; note: 7 GB Gemma hash adds seconds per switch).

Self-test (`harness/selftest_generative.py`, throwaway state): **21/21 PASS**
— real CUDA generation both models; temp-0 determinism; duplicate/unknown/
unauthorized rejection; Gemma thinking on (512 completion tokens, 1529 chars
reasoning) vs off (20 tokens, no reasoning); model switch Qwen↔Gemma;
cancel-during-generation (partial preserved, charge retained);
kill-during-generation via `/slots` `is_processing` detection (interrupted,
partial evidence, `stream ended without [DONE]`); explicit rerun;
tamper detection; thermal under load (≤51 °C observed, stop at 85 °C).

### Parent CUDA probes (throwaway, unscored)

- Qwen3-4B: chat correct (`17+25 → 42`); streaming TTFT 0.04 s; native
  prompt 356 tok/s, decode 138 tok/s; ~5.1 GB total VRAM at `-c 4096`.
- Gemma 4 12B QAT: chat correct; is a **thinking model** — `reasoning_content`
  returned separately and thinking tokens consume `max_tokens` first
  (haiku at max 128/temp 0.7 → empty visible content, 128 reasoning tokens;
  at 512/temp 0 → 470 completion tokens). `enable_thinking:false` verified:
  haiku 20 completion tokens, 0.44 s. Native decode ~57 tok/s (small-sample).
  ~10.1 GB total VRAM at `-c 4096 -ngl 99` incl. desktop baseline (~1.9 GB) —
  fits the 12282 MiB card with headroom, but researchers must watch VRAM if
  the desktop is busy. Load warnings: control-looking tokens `'</s>'`,
  `'<|tool_response>'` overridden; prompt sharing disabled (sliding window).

Status: **complete**. M3 grading review (`ET02S1_GRADING_REVIEW.md`),
M4 generative rounds both directions (`ET02S1_GENERATIVE_RESULTS.md`),
M5 operational completion (`ET02S1_OPERATIONAL_RELIABILITY.md`, incl. a
second harness bug found+fixed: concurrent-execute evidence-chain race),
and M6–M8 comparative/readiness reports all finalized in the seven-report
set committed to `main` for independent ChatGPT review. Stop point reached.
