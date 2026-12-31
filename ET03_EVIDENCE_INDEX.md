# ET-03 Evidence Index

All paths relative to repo root. ChatGPT: start here, then
`ET03_RESEARCH_REPORT.md`, `ET03_LAB_READINESS.md`, `ET03_PLAN.md`.

## Deliverables (this milestone set)

| File | Role |
|---|---|
| `ET03_PLAN.md` | Preregistered plan: hypotheses H1–H9, phases, criteria, budget (committed before scored inference, `6695056`) |
| `ET03_RESEARCH_REPORT.md` | Findings, failure classification, implications, limits, provisional (non-final) self-assessment |
| `ET03_LAB_READINESS.md` | M0 safeguard verification table + residuals for the scored runs |
| `ET03_EVIDENCE_INDEX.md` | This index |

## Scored research evidence (`et03-state/research`, git-ignored state dir; exports committed)

| Artifact | Path / hash |
|---|---|
| Fixtures (frozen pre-run) | `et03/research/scenarios.json` sha256 `65d25c0b…` (full: see RUN_LOG exports; 14 scenarios E1–E6, C1–C8) |
| Follow-up fixtures (exploratory) | `et03/research/followup.json` sha256 `5d7fa121…` (F1, F2) |
| Generator / checker / runner | `et03/research/gen_scenarios.py`, `check.py`, `run_phase.py` |
| Run ledger (every harness call + exit code + adaptive notes) | `et03/research/RUN_LOG.md` sha256 `6b1bbe52…` |
| Evidence export (final, 37 records) | `et03/research/export-final/evidence.jsonl` sha256 `a2a77763…`, chain tip `88c5ebddddf469e8`, `verify-chain` OK |
| Phase exports | `et03/research/export-a/` (12 gens), `et03/research/export-b/` (28 gens) |
| Request files | `et03/research/req-et03-*.json` (exact submitted payloads per generation) |

Re-derive verdicts: `python3 et03/research/check.py et03/research/scenarios.json et03/research/export-final/evidence.jsonl`
(and `followup.json` for F1/F2).

## M0 safeguard evidence

| Artifact | Path |
|---|---|
| Hardening commit | `fe8506d` (execute-time deadline, continuous watchdogs, fsync evidence, torn-record detection, worker flock) |
| Suite | `harness/selftest_m0_safeguards.py` — 13/13 PASS |
| Output | `et03/evidence/parent/m0-safeguards.txt` |
| Regressions | generative 21/21, operational 13/13, discovery + ET-02-S1 suite PASS (same commit) |

## Budget ledger (scored state)

Init `et03-research`: 40 submissions / 120 generations / ctx 4096 / out 512 /
3600 s. Used: **37/40 submissions, 37/120 generations, 0 security events**.
Per-model records in final export: Qwen n=18, Gemma n=19.
Experiment ids: 1–12 Phase A, 13–28 Phase B, 29–32 REP, 33–34 THINK,
35–37 follow-ups F1/F2. Worker stopped (`worker-stop` OK) before reporting.

## Models (existing files, verified in ET-02-S1; nothing downloaded/copied)

- Qwen: `/media/oddbunny/Expansion/llm/models/mq2/Qwen3-4B-Instruct-2507-Q4_K_M.gguf`
- Gemma: `/media/oddbunny/Expansion/llm/models/mq3c10n1/gemma-4-12b-it-qat-q4_0.gguf`
- Backend wrapper: `/media/oddbunny/Expansion/llm/backends/llama-b13710/llama-server-gpu`

## Provenance / integrity notes

- `scenarios.json` + checker committed (`6695056`) **before** scored state
  init; expected values frozen from that commit. Check via prompt hashes:
  every evidence record's `input_sha256` matches its scenario entry.
- Adaptive changes (REP rationale, THINK, F1/F2) were appended to RUN_LOG
  **before** execution and are labelled exploratory-follow-up in the report.
- No Warren Worlds/Warren Writer files touched (verify: `git show --stat`
  on ET-03 commits `fe8506d`, `6695056`, and this deliverables commit).
- Occupied RAM/VRAM during runs: single resident worker at a time
  (state-scoped `worker.json` pid, harness-owned only).
