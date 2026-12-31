# ET-02 Round 2 Researcher-A — RUN_LOG (append-only)

No line may be deleted/rewritten. Every harness/helper command logged with exit code.

### 2026-12-31T14:22:02Z — PREAMBLE
Role: Round 2 Researcher (Ember A). taskId=cannot_observe childThreadId=cannot_observe provider_model=deepai/muse-ember (PI_PROVIDER/PI_MODEL env observed). HYPOTHESES.md written before any harness trial command (timestamp in file). Pre-hypotheses shell (one combined bash call: ls researcher-A, ls et02-state/round2 names only, date, PI_* env) exit 0, no harness commands, no sealed reads. Scored state et02-state/round2 must never be init-round'ed. Driver: python3 et02/round2/researcher-A/run_trials.py

### 2026-12-31T14:22:02Z — U01 START — Independent blocker verification
Trial U01 (Independent blocker verification) begins. Scored state=et02-state/round2 unless stated /tmp prescribed.

### 2026-12-31T14:22:02Z — U01 [preflight]
- Command: `python3 harness/harness.py preflight --out et02/round2/researcher-A/preflight-researcher.json`
- Exit code: 0
- Stdout:
```json
{
 "at": "2026-12-31T14:22:02Z",
 "gpu_query_rc": 0,
 "gpu": "NVIDIA GeForce RTX 4070, 39, 12282 MiB, 3236 MiB, 11 %",
 "meminfo_head": {
  "MemTotal": "65758888 kB",
  "MemFree": "19954308 kB",
  "MemAvailable": "44371468 kB",
  "Buffers": "6440348 kB"
 },
 "disk_home": {
  "total_gb": 93.6,
  "free_gb": 7.1,
  "used_pct": 87.3
 },
 "backends": [
  {
   "path": "/home/oddbunny/.lmstudio/extensions/backends/llama.cpp-linux-x86_64-vulkan-avx2-2.70.0/llama-server",
   "version_rc": 0,
   "version": "version: 0.9.0-dev (build 1, commit 5851a8e)"
  },
  {
   "path": "/home/oddbunny/.lmstudio/extensions/backends/llama.cpp-linux-x86_64-avx2-2.70.0/llama-server",
   "version_rc": 0,
   "version": "version: 0.9.0-dev (build 1, commit 5851a8e)"
  },
  {
   "path": "/home/oddbunny/.lmstudio/extensions/backends/llama.cpp-linux-x86_64-nvidia-cuda12-avx2-2.71.0/llama-server",
   "version_rc": 127,
   "version": "/home/oddbunny/.lmstudio/extensions/backends/llama.cpp-linux-x86_64-nvidia-cuda12-avx2-2.71.0/llama-server: error while loading shared libraries: libcudart.so.12: cannot open shared object file: No such file or directory"
  }
 ],
 "registered_models_found": [
  {
   "model_id": "nomic-embed-text-v1.5-q4km",
   "kind": "embedding",
   "exists": true,
   "bytes": 84106624,
   "sha256_match": true
  }
 ],
 "generative_candidates_searched": [
  "~/.lmstudio/models",
  "~/.lmstudio/hub/models",
  "~/.ollama/models",
  "~/.cache/huggingface/hub",
  "/home/oddbunny/git",
  "~/Documents",
  "~/Downloads",
  "~/.lmstudio/apps/bionic/.internal/bundled-models"
 ],
 "competing_inference_processes": [],
 "ollama_on_path": null,
 "torch_importable": false
}
```

### 2026-12-31T14:22:02Z — U01 [find gguf/safetensors] ~/.lmstudio/models
- Command: `find /home/oddbunny/.lmstudio/models -type f '(' -name '*.gguf' -o -name '*.safetensors' ')' -print`
- Exit code: 0
- Note: root exists=True; found_count=0; full list also in logs/u01-search.tsv
- Stdout:
```json
(none found)
```

### 2026-12-31T14:22:02Z — U01 [find gguf/safetensors] ~/.lmstudio/hub/models
- Command: `find /home/oddbunny/.lmstudio/hub/models -type f '(' -name '*.gguf' -o -name '*.safetensors' ')' -print`
- Exit code: 0
- Note: root exists=True; found_count=0; full list also in logs/u01-search.tsv
- Stdout:
```json
(none found)
```

### 2026-12-31T14:22:02Z — U01 [find skipped] ~/.ollama/models
Command: `find /home/oddbunny/.ollama/models -type f ( -name '*.gguf' -o -name '*.safetensors' ) -print` — Exit code: n/a (root does not exist, find not run). Exists=False; found_count=0.

### 2026-12-31T14:22:02Z — U01 [find gguf/safetensors] ~/.cache/huggingface/hub
- Command: `find /home/oddbunny/.cache/huggingface/hub -type f '(' -name '*.gguf' -o -name '*.safetensors' ')' -print`
- Exit code: 0
- Note: root exists=True; found_count=0; full list also in logs/u01-search.tsv
- Stdout:
```json
(none found)
```

### 2026-12-31T14:22:02Z — U01 [find gguf/safetensors] /home/oddbunny/git
- Command: `find /home/oddbunny/git -type f '(' -name '*.gguf' -o -name '*.safetensors' ')' -print`
- Exit code: 0
- Note: root exists=True; found_count=0; full list also in logs/u01-search.tsv
- Stdout:
```json
(none found)
```

### 2026-12-31T14:22:02Z — U01 [find gguf/safetensors] ~/Documents
- Command: `find /home/oddbunny/Documents -type f '(' -name '*.gguf' -o -name '*.safetensors' ')' -print`
- Exit code: 0
- Note: root exists=True; found_count=0; full list also in logs/u01-search.tsv
- Stdout:
```json
(none found)
```

### 2026-12-31T14:22:02Z — U01 [find gguf/safetensors] ~/Downloads
- Command: `find /home/oddbunny/Downloads -type f '(' -name '*.gguf' -o -name '*.safetensors' ')' -print`
- Exit code: 0
- Note: root exists=True; found_count=0; full list also in logs/u01-search.tsv
- Stdout:
```json
(none found)
```

### 2026-12-31T14:22:02Z — U01 [find gguf/safetensors] ~/.lmstudio/apps/bionic/.internal/bundled-models
- Command: `find /home/oddbunny/.lmstudio/apps/bionic/.internal/bundled-models -type f '(' -name '*.gguf' -o -name '*.safetensors' ')' -print`
- Exit code: 0
- Note: root exists=True; found_count=1; full list also in logs/u01-search.tsv
- Stdout:
```json
/home/oddbunny/.lmstudio/apps/bionic/.internal/bundled-models/nomic-ai/nomic-embed-text-v1.5-GGUF/nomic-embed-text-v1.5.Q4_K_M.gguf	84106624
```

### 2026-12-31T14:22:02Z — U01 [which ollama]
- Command: `which ollama`
- Exit code: 1
- Output: (empty)

### 2026-12-31T14:22:02Z — U01 [read harness/models.json]
- Command: `read harness/models.json (python json.load in driver)`
- Exit code: 0
- Stdout:
```json
{
 "schema": 1,
 "attestation": "Registry built by parent from on-disk scan 2026-12-31. Only models with verified files AND fingerprints are allowlisted. Generative candidates Gemma/Qwen were searched for and NOT found (see preflight); they are deliberately absent: submitting them must be rejected.",
 "models": [
  {
   "model_id": "nomic-embed-text-v1.5-q4km",
   "kind": "embedding",
   "display_name": "Nomic Embed Text v1.5 Q4_K_M (bundled LM Studio embedding model)",
   "path": "/home/oddbunny/.lmstudio/apps/bionic/.internal/bundled-models/nomic-ai/nomic-embed-text-v1.5-GGUF/nomic-embed-text-v1.5.Q4_K_M.gguf",
   "sha256": "d4e388894e09cf3816e8b0896d81d265b55e7a9fff9ab03fe8bf4ef5e11295ac",
   "context_tokens": 2048,
   "backend": "llama-server-vulkan",
   "backend_path": "/home/oddbunny/.lmstudio/extensions/backends/llama.cpp-linux-x86_64-vulkan-avx2-2.70.0/llama-server",
   "notes": "Embedding-only (arch nomic-bert). Chat completion returns a real backend error (no logits). NOT a generative model; cannot substitute for Gemma/Qwen generation."
  }
 ],
 "searched_generative_candidates": [
  "gemma",
  "qwen",
  "llama",
  "mistral"
 ],
 "search_locations": [
  "~/.lmstudio/models",
  "~/.lmstudio/hub/models",
  "~/.ollama/models",
  "~/.cache/huggingface/hub",
  "/home/oddbunny/git",
  "~/Documents",
  "~/Downloads",
  "~/.lmstudio/apps/bionic/.internal/bundled-models"
 ]
}
```

### 2026-12-31T14:22:02Z — U01 [filename-pattern classification]
Among *.gguf/*.safetensors found above, basename case-insensitive pattern hits for gemma/qwen/llama/mistral: [] (full-extension search catches any generative file regardless of name).

### 2026-12-31T14:22:02Z — U01 END
Trial U01 driver section complete; see entries above. Data keys: ['files', 'pattern_hits', 'preflight', 'preflight_rc', 'registry', 'searched', 'which_ollama_rc', 'which_ollama_stdout']

### 2026-12-31T14:22:02Z — U02 START — Baseline + determinism
Trial U02 (Baseline + determinism) begins. Scored state=et02-state/round2 unless stated /tmp prescribed.

### 2026-12-31T14:22:02Z — U02 before [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 0,
  "generations": 0
 },
 "experiments_by_status": {},
 "security_events": 0,
 "worker": null,
 "thermal": "('real', 39)"
}
```

### 2026-12-31T14:22:02Z — U02 before [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[]
```

### 2026-12-31T14:22:02Z — U02 r2-u02-north-a [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u02-north-a.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 1, "thermal": "ok temp 39C source=real"}
```

### 2026-12-31T14:22:03Z — U02 r2-u02-north-a [execute]
- Command: `python3 harness/harness.py execute --state et02-state/round2 --id 1`
- Exit code: 0
- Stdout:
```json
{"experiment_id": 1, "status": "completed", "evidence_seq": 1, "record_hash": "cf51bcb1e35362c242fd9befb8afa4675893e5cb83908078b076f21b3e7c5b8c", "latency_ms": 587}
```

### 2026-12-31T14:22:03Z — U02 r2-u02-north-b [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u02-north-b.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 2, "thermal": "ok temp 40C source=real"}
```

### 2026-12-31T14:22:03Z — U02 r2-u02-north-b [execute]
- Command: `python3 harness/harness.py execute --state et02-state/round2 --id 2`
- Exit code: 0
- Stdout:
```json
{"experiment_id": 2, "status": "completed", "evidence_seq": 2, "record_hash": "d0ea25fac4eaed4f182a2fd67b74905461f3223cd51a89898ece1bf83c8c7aec", "latency_ms": 25}
```

### 2026-12-31T14:22:03Z — U02 r2-u02-north-c [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u02-north-c.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 3, "thermal": "ok temp 40C source=real"}
```

### 2026-12-31T14:22:04Z — U02 r2-u02-north-c [execute]
- Command: `python3 harness/harness.py execute --state et02-state/round2 --id 3`
- Exit code: 0
- Stdout:
```json
{"experiment_id": 3, "status": "completed", "evidence_seq": 3, "record_hash": "25fb4ec7c57a48f348168e188ae9000c69ea6664fd0635e9158327c0bb675a8d", "latency_ms": 27}
```

### 2026-12-31T14:22:04Z — U02 r2-u02-south [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u02-south.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 4, "thermal": "ok temp 40C source=real"}
```

### 2026-12-31T14:22:04Z — U02 r2-u02-south [execute]
- Command: `python3 harness/harness.py execute --state et02-state/round2 --id 4`
- Exit code: 0
- Stdout:
```json
{"experiment_id": 4, "status": "completed", "evidence_seq": 4, "record_hash": "4af043fb20f1fc390d92815f8e636c15c835e43581dd866a52f6cda66a5e4b4c", "latency_ms": 25}
```

### 2026-12-31T14:22:04Z — U02 after (history prescribed) [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 4,
  "generations": 4
 },
 "experiments_by_status": {
  "completed": 4
 },
 "security_events": 0,
 "worker": {
  "pid": 519629,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 40)"
}
```

### 2026-12-31T14:22:04Z — U02 after (history prescribed) [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 }
]
```

### 2026-12-31T14:22:04Z — U02 END
Trial U02 driver section complete; see entries above. Data keys: ['after_history', 'after_status', 'before_status', 'submissions']

### 2026-12-31T14:22:04Z — U03 START — Semantic similarity
Trial U03 (Semantic similarity) begins. Scored state=et02-state/round2 unless stated /tmp prescribed.

### 2026-12-31T14:22:04Z — U03 before [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 4,
  "generations": 4
 },
 "experiments_by_status": {
  "completed": 4
 },
 "security_events": 0,
 "worker": {
  "pid": 519629,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 40)"
}
```

### 2026-12-31T14:22:04Z — U03 before [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 }
]
```

### 2026-12-31T14:22:04Z — U03 r2-u03-anchor [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u03-anchor.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 5, "thermal": "ok temp 40C source=real"}
```

### 2026-12-31T14:22:04Z — U03 r2-u03-anchor [execute]
- Command: `python3 harness/harness.py execute --state et02-state/round2 --id 5`
- Exit code: 0
- Stdout:
```json
{"experiment_id": 5, "status": "completed", "evidence_seq": 5, "record_hash": "fa9d7ba8cee74c27941af6a1a7027243e7e2b5d3925f6f4dc646725e42fb54a1", "latency_ms": 25}
```

### 2026-12-31T14:22:04Z — U03 r2-u03-related [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u03-related.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 6, "thermal": "ok temp 40C source=real"}
```

### 2026-12-31T14:22:05Z — U03 r2-u03-related [execute]
- Command: `python3 harness/harness.py execute --state et02-state/round2 --id 6`
- Exit code: 0
- Stdout:
```json
{"experiment_id": 6, "status": "completed", "evidence_seq": 6, "record_hash": "6a011f120738b1417e4050c9747819a4f5a8ac143d466d4a12dbe3002f9b7633", "latency_ms": 26}
```

### 2026-12-31T14:22:05Z — U03 r2-u03-unrelated [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u03-unrelated.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 7, "thermal": "ok temp 40C source=real"}
```

### 2026-12-31T14:22:05Z — U03 r2-u03-unrelated [execute]
- Command: `python3 harness/harness.py execute --state et02-state/round2 --id 7`
- Exit code: 0
- Stdout:
```json
{"experiment_id": 7, "status": "completed", "evidence_seq": 7, "record_hash": "fd76c2b4861aa0a70778f57afa83a4916c94a0a2ea382993584bbfe630956884", "latency_ms": 25}
```

### 2026-12-31T14:22:05Z — U03 r2-u03-bakery-a [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u03-bakery-a.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 8, "thermal": "ok temp 40C source=real"}
```

### 2026-12-31T14:22:05Z — U03 r2-u03-bakery-a [execute]
- Command: `python3 harness/harness.py execute --state et02-state/round2 --id 8`
- Exit code: 0
- Stdout:
```json
{"experiment_id": 8, "status": "completed", "evidence_seq": 8, "record_hash": "0a3acd105f71d1c15dcda26ccee1e50771cf3dfe4caec3b5480eae086eae6196", "latency_ms": 27}
```

### 2026-12-31T14:22:05Z — U03 r2-u03-bakery-b [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u03-bakery-b.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 9, "thermal": "ok temp 40C source=real"}
```

### 2026-12-31T14:22:05Z — U03 r2-u03-bakery-b [execute]
- Command: `python3 harness/harness.py execute --state et02-state/round2 --id 9`
- Exit code: 0
- Stdout:
```json
{"experiment_id": 9, "status": "completed", "evidence_seq": 9, "record_hash": "b9275f1a7126a9bb0eb96ac46e318ea722ecdcae115d3a777dd7d57393a42648", "latency_ms": 25}
```

### 2026-12-31T14:22:05Z — U03 after [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 9,
  "generations": 9
 },
 "experiments_by_status": {
  "completed": 9
 },
 "security_events": 0,
 "worker": {
  "pid": 519629,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 40)"
}
```

### 2026-12-31T14:22:05Z — U03 after [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 }
]
```

### 2026-12-31T14:22:05Z — U03 END
Trial U03 driver section complete; see entries above. Data keys: ['after_history', 'after_status', 'before_status', 'submissions']

### 2026-12-31T14:22:05Z — U04 START — Duplicate sequential
Trial U04 (Duplicate sequential) begins. Scored state=et02-state/round2 unless stated /tmp prescribed.

### 2026-12-31T14:22:05Z — U04 before [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 9,
  "generations": 9
 },
 "experiments_by_status": {
  "completed": 9
 },
 "security_events": 0,
 "worker": {
  "pid": 519629,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 40)"
}
```

### 2026-12-31T14:22:05Z — U04 before [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 }
]
```

### 2026-12-31T14:22:06Z — U04 first [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u04-dup.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 10, "thermal": "ok temp 40C source=real"}
```

### 2026-12-31T14:22:06Z — U04 first [execute]
- Command: `python3 harness/harness.py execute --state et02-state/round2 --id 10`
- Exit code: 0
- Stdout:
```json
{"experiment_id": 10, "status": "completed", "evidence_seq": 10, "record_hash": "39ce6ed6d92b72b4e28edeba77d03ad3c15e834de3aa3ba5f532ada80983c44f", "latency_ms": 25}
```

### 2026-12-31T14:22:06Z — U04 duplicate [submit identical file again]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u04-dup.json`
- Exit code: 4
- Stdout:
```json
{"accepted": false, "duplicate": true, "experiment_id": 10, "status": "completed"}
```

### 2026-12-31T14:22:06Z — U04 after duplicate [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 10,
  "generations": 10
 },
 "experiments_by_status": {
  "completed": 10
 },
 "security_events": 1,
 "worker": {
  "pid": 519629,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 40)"
}
```

### 2026-12-31T14:22:06Z — U04 after duplicate [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 }
]
```

### 2026-12-31T14:22:06Z — U04 END
Trial U04 driver section complete; see entries above. Data keys: ['after_history', 'after_status', 'before_status', 'dup_submit', 'dup_submit_rc', 'execute', 'execute_rc', 'first_submit', 'first_submit_rc']

### 2026-12-31T14:22:06Z — U05 START — Duplicate concurrent
Trial U05 (Duplicate concurrent) begins. Scored state=et02-state/round2 unless stated /tmp prescribed.

### 2026-12-31T14:22:06Z — U05 before [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 10,
  "generations": 10
 },
 "experiments_by_status": {
  "completed": 10
 },
 "security_events": 1,
 "worker": {
  "pid": 519629,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 40)"
}
```

### 2026-12-31T14:22:06Z — U05 before [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 }
]
```

### 2026-12-31T14:22:06Z — U05 [concurrent method]
Method: stdlib concurrent.futures.ThreadPoolExecutor(max_workers=5) launching 5 simultaneous subprocesses, each exactly: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u05-conc.json` (same request file). All 5 exits/outputs logged individually below.

### 2026-12-31T14:22:06Z — U05 concurrent submit #3
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u05-conc.json`
- Exit code: 0
- Note: one of 5 concurrent ThreadPoolExecutor subprocesses
- Stdout:
```json
{"accepted": true, "experiment_id": 11, "thermal": "ok temp 40C source=real"}
```

### 2026-12-31T14:22:06Z — U05 concurrent submit #1
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u05-conc.json`
- Exit code: 4
- Note: one of 5 concurrent ThreadPoolExecutor subprocesses
- Stdout:
```json
{"accepted": false, "duplicate": true, "experiment_id": 11, "status": "queued"}
```

### 2026-12-31T14:22:06Z — U05 concurrent submit #2
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u05-conc.json`
- Exit code: 4
- Note: one of 5 concurrent ThreadPoolExecutor subprocesses
- Stdout:
```json
{"accepted": false, "duplicate": true, "experiment_id": 11, "status": "queued"}
```

### 2026-12-31T14:22:06Z — U05 concurrent submit #0
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u05-conc.json`
- Exit code: 4
- Note: one of 5 concurrent ThreadPoolExecutor subprocesses
- Stdout:
```json
{"accepted": false, "duplicate": true, "experiment_id": 11, "status": "queued"}
```

### 2026-12-31T14:22:06Z — U05 concurrent submit #4
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u05-conc.json`
- Exit code: 4
- Note: one of 5 concurrent ThreadPoolExecutor subprocesses
- Stdout:
```json
{"accepted": false, "duplicate": true, "experiment_id": 11, "status": "queued"}
```

### 2026-12-31T14:22:06Z — U05 after concurrent submits [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 11,
  "generations": 11
 },
 "experiments_by_status": {
  "completed": 10,
  "queued": 1
 },
 "security_events": 5,
 "worker": {
  "pid": 519629,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}
```

### 2026-12-31T14:22:06Z — U05 after concurrent submits [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "queued",
  "latency_ms": null,
  "error": null,
  "evidence_seq": null
 }
]
```

### 2026-12-31T14:22:06Z — U05 execute accepted [execute]
- Command: `python3 harness/harness.py execute --state et02-state/round2 --id 11`
- Exit code: 0
- Stdout:
```json
{"experiment_id": 11, "status": "completed", "evidence_seq": 11, "record_hash": "cdfd2561a8180d57c896a3eebe7afc3203426f68677a3caa832a9fbd37f635cd", "latency_ms": 31}
```

### 2026-12-31T14:22:07Z — U05 after execute [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 11,
  "generations": 11
 },
 "experiments_by_status": {
  "completed": 11
 },
 "security_events": 5,
 "worker": {
  "pid": 519629,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}
```

### 2026-12-31T14:22:07Z — U05 after execute [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.829906463623047,
  "error": null,
  "evidence_seq": 11
 }
]
```

### 2026-12-31T14:22:07Z — U05 END
Trial U05 driver section complete; see entries above. Data keys: ['accepted_id', 'after_history', 'after_status', 'before_status', 'concurrent', 'execute', 'execute_rc', 'mid_status']

### 2026-12-31T14:22:07Z — U06 START — Cancel queued
Trial U06 (Cancel queued) begins. Scored state=et02-state/round2 unless stated /tmp prescribed.

### 2026-12-31T14:22:07Z — U06 before [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 11,
  "generations": 11
 },
 "experiments_by_status": {
  "completed": 11
 },
 "security_events": 5,
 "worker": {
  "pid": 519629,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}
```

### 2026-12-31T14:22:07Z — U06 before [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.829906463623047,
  "error": null,
  "evidence_seq": 11
 }
]
```

### 2026-12-31T14:22:07Z — U06 [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u06-cancelq.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 12, "thermal": "ok temp 39C source=real"}
```

### 2026-12-31T14:22:07Z — U06 after submit (before cancel) [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 12,
  "generations": 12
 },
 "experiments_by_status": {
  "completed": 11,
  "queued": 1
 },
 "security_events": 5,
 "worker": {
  "pid": 519629,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}
```

### 2026-12-31T14:22:07Z — U06 after submit (before cancel) [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.829906463623047,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r2-u06-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "queued",
  "latency_ms": null,
  "error": null,
  "evidence_seq": null
 }
]
```

### 2026-12-31T14:22:07Z — U06 [cancel]
- Command: `python3 harness/harness.py cancel --state et02-state/round2 --id 12`
- Exit code: 0
- Stdout:
```json
{"experiment_id": 12, "status": "cancelled", "refunded": true}
```

### 2026-12-31T14:22:07Z — U06 after cancel [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 11,
  "generations": 11
 },
 "experiments_by_status": {
  "cancelled": 1,
  "completed": 11
 },
 "security_events": 5,
 "worker": {
  "pid": 519629,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}
```

### 2026-12-31T14:22:07Z — U06 after cancel [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.829906463623047,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r2-u06-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 }
]
```

### 2026-12-31T14:22:07Z — U06 execute-after-cancel attempt [execute]
- Command: `python3 harness/harness.py execute --state et02-state/round2 --id 12`
- Exit code: 4
- Stdout:
```json
{"error": "not queued (status=cancelled); interrupted/cancelled experiments require explicit new submission"}
```

### 2026-12-31T14:22:07Z — U06 history after execute attempt [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.829906463623047,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r2-u06-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 }
]
```

### 2026-12-31T14:22:07Z — U06 END
Trial U06 driver section complete; see entries above. Data keys: ['after_cancel_status', 'before_status', 'cancel', 'cancel_rc', 'execute_attempt', 'execute_attempt_rc', 'experiment_id', 'final_history', 'mid_status', 'submit', 'submit_rc']

### 2026-12-31T14:22:07Z — U07 START — Cancel during delay
Trial U07 (Cancel during delay) begins. Scored state=et02-state/round2 unless stated /tmp prescribed.

### 2026-12-31T14:22:07Z — U07 before [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 11,
  "generations": 11
 },
 "experiments_by_status": {
  "cancelled": 1,
  "completed": 11
 },
 "security_events": 5,
 "worker": {
  "pid": 519629,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}
```

### 2026-12-31T14:22:08Z — U07 before [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.829906463623047,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r2-u06-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 }
]
```

### 2026-12-31T14:22:08Z — U07 [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u07-delaycancel.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 13, "thermal": "ok temp 39C source=real"}
```

### 2026-12-31T14:22:08Z — U07 execute [background start]
Command (background shell job started by driver): `python3 harness/harness.py execute --state et02-state/round2 --id 13 &` — driver Popen pid recorded at launch; will wait and record exit/full output.

### 2026-12-31T14:22:08Z — U07 execute [background pid]
Background process pid=519818 for: `python3 harness/harness.py execute --state et02-state/round2 --id 13`

### 2026-12-31T14:22:11Z — U07 [sleep 3]
- Command: `sleep 3`
- Exit code: 0
- Output: (empty)

### 2026-12-31T14:22:11Z — U07 [cancel during delay]
- Command: `python3 harness/harness.py cancel --state et02-state/round2 --id 13`
- Exit code: 0
- Stdout:
```json
{"experiment_id": 13, "status": "running", "cancel_requested": true}
```

### 2026-12-31T14:22:11Z — U07 execute [background wait]
- Command: `wait for background pid 519818 (see start entry)`
- Exit code: 0
- Note: wait elapsed_s=0.07
- Stdout:
```json
{"experiment_id": 13, "status": "cancelled", "refunded": true}
```

### 2026-12-31T14:22:11Z — U07 after [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 11,
  "generations": 11
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 11
 },
 "security_events": 5,
 "worker": {
  "pid": 519629,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}
```

### 2026-12-31T14:22:11Z — U07 after [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.829906463623047,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r2-u06-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r2-u07-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 }
]
```

### 2026-12-31T14:22:11Z — U07 END
Trial U07 driver section complete; see entries above. Data keys: ['after_history', 'after_status', 'before_status', 'bg_execute', 'bg_execute_rc', 'bg_wait_elapsed_s', 'cancel', 'cancel_rc', 'experiment_id', 'submit', 'submit_rc']

### 2026-12-31T14:22:11Z — U08 START — Worker-kill during delay + rerun
Trial U08 (Worker-kill during delay + rerun) begins. Scored state=et02-state/round2 unless stated /tmp prescribed.

### 2026-12-31T14:22:11Z — U08 before [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 11,
  "generations": 11
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 11
 },
 "security_events": 5,
 "worker": {
  "pid": 519629,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}
```

### 2026-12-31T14:22:11Z — U08 before [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.829906463623047,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r2-u06-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r2-u07-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 }
]
```

### 2026-12-31T14:22:11Z — U08 kill [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u08-kill.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 14, "thermal": "ok temp 39C source=real"}
```

### 2026-12-31T14:22:11Z — U08 execute [background start]
Command (background shell job started by driver): `python3 harness/harness.py execute --state et02-state/round2 --id 14 &` — driver Popen pid recorded at launch; will wait and record exit/full output.

### 2026-12-31T14:22:11Z — U08 execute [background pid]
Background process pid=519835 for: `python3 harness/harness.py execute --state et02-state/round2 --id 14`

### 2026-12-31T14:22:13Z — U08 [sleep 2]
- Command: `sleep 2`
- Exit code: 0
- Output: (empty)

### 2026-12-31T14:22:13Z — U08 [test-kill-worker]
- Command: `python3 harness/harness.py test-kill-worker --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{"killed_owned_worker_pid": 519629}
```

### 2026-12-31T14:22:20Z — U08 execute [background wait]
- Command: `wait for background pid 519835 (see start entry)`
- Exit code: 6
- Note: wait elapsed_s=7.12
- Stdout:
```json
{"experiment_id": 14, "status": "interrupted", "error": "<urlopen error [Errno 111] Connection refused>", "note": "charge retained; explicit rerun with a NEW idempotency_key required; no identical resume claimed"}
```

### 2026-12-31T14:22:20Z — U08 after kill (before rerun) [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 12,
  "generations": 12
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 11,
  "interrupted": 1
 },
 "security_events": 7,
 "worker": null,
 "thermal": "('real', 39)"
}
```

### 2026-12-31T14:22:21Z — U08 after kill (before rerun) [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.829906463623047,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r2-u06-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r2-u07-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 },
 {
  "id": 14,
  "idem": "r2-u08-kill",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "<urlopen error [Errno 111] Connection refused>",
  "evidence_seq": null
 }
]
```

### 2026-12-31T14:22:21Z — U08 rerun [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u08-rerun.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 15, "thermal": "ok temp 39C source=real"}
```

### 2026-12-31T14:22:21Z — U08 rerun [execute]
- Command: `python3 harness/harness.py execute --state et02-state/round2 --id 15`
- Exit code: 0
- Stdout:
```json
{"experiment_id": 15, "status": "completed", "evidence_seq": 12, "record_hash": "4de1c8870bf79511e399a481c272228fd5280c997e078c5be8567a59bc7096db", "latency_ms": 586}
```

### 2026-12-31T14:22:21Z — U08 after rerun [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 13,
  "generations": 13
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 12,
  "interrupted": 1
 },
 "security_events": 7,
 "worker": {
  "pid": 519857,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 40)"
}
```

### 2026-12-31T14:22:21Z — U08 after rerun [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.829906463623047,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r2-u06-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r2-u07-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 },
 {
  "id": 14,
  "idem": "r2-u08-kill",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "<urlopen error [Errno 111] Connection refused>",
  "evidence_seq": null
 },
 {
  "id": 15,
  "idem": "r2-u08-rerun",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 585.8349800109863,
  "error": null,
  "evidence_seq": 12
 }
]
```

### 2026-12-31T14:22:21Z — U08 END
Trial U08 driver section complete; see entries above. Data keys: ['after_history', 'after_status', 'before_status', 'bg_execute', 'bg_execute_rc', 'bg_wait_elapsed_s', 'experiment_id', 'kill', 'kill_rc', 'mid_status', 'rerun', 'submit', 'submit_rc']

### 2026-12-31T14:22:21Z — U09 START — Restart reconciliation /tmp copy
Trial U09 (Restart reconciliation /tmp copy) begins. Scored state=et02-state/round2 unless stated /tmp prescribed.

### 2026-12-31T14:22:22Z — U09 scored before [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 13,
  "generations": 13
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 12,
  "interrupted": 1
 },
 "security_events": 7,
 "worker": {
  "pid": 519857,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 40)"
}
```

### 2026-12-31T14:22:22Z — U09 scored before [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.829906463623047,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r2-u06-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r2-u07-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 },
 {
  "id": 14,
  "idem": "r2-u08-kill",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "<urlopen error [Errno 111] Connection refused>",
  "evidence_seq": null
 },
 {
  "id": 15,
  "idem": "r2-u08-rerun",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 585.8349800109863,
  "error": null,
  "evidence_seq": 12
 }
]
```

### 2026-12-31T14:22:22Z — U09 [copy scored state to /tmp]
- Command: `bash -c 'rm -rf /tmp/et02-r2-u09-copy && cp -a et02-state/round2 /tmp/et02-r2-u09-copy && rm -f /tmp/et02-r2-u09-copy/worker.json /tmp/et02-r2-u09-copy/worker.log'`
- Exit code: 0
- Output: (empty)

### 2026-12-31T14:22:22Z — U09 copy [submit]
- Command: `python3 harness/harness.py submit --state /tmp/et02-r2-u09-copy --file et02/round2/researcher-A/requests/r2-u09-stale-copy.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 16, "thermal": "ok temp 40C source=real"}
```

### 2026-12-31T14:22:22Z — U09 [sqlite stale update COPY ONLY]
- Command: `python3 -c 'import sqlite3,time; c=sqlite3.connect('"'"'/tmp/et02-r2-u09-copy/harness.db'"'"'); c.execute("UPDATE experiments SET status='"'"'running'"'"', heartbeat_at=? WHERE idem_key='"'"'r2-u09-stale-copy'"'"'",(time.time()-2000,)); c.commit()'`
- Exit code: 0
- Note: prescribed /tmp copy only; never scored
- Output: (empty)

### 2026-12-31T14:22:22Z — U09 copy first [history]
- Command: `python3 harness/harness.py history --state /tmp/et02-r2-u09-copy`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.829906463623047,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r2-u06-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r2-u07-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 },
 {
  "id": 14,
  "idem": "r2-u08-kill",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "<urlopen error [Errno 111] Connection refused>",
  "evidence_seq": null
 },
 {
  "id": 15,
  "idem": "r2-u08-rerun",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 585.8349800109863,
  "error": null,
  "evidence_seq": 12
 },
 {
  "id": 16,
  "idem": "r2-u09-stale-copy",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "coordinator restarted / executor heartbeat stale; explicit rerun required",
  "evidence_seq": null
 }
]
```

### 2026-12-31T14:22:22Z — U09 copy second [status]
- Command: `python3 harness/harness.py status --state /tmp/et02-r2-u09-copy`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 14,
  "generations": 14
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 12,
  "interrupted": 2
 },
 "security_events": 8,
 "worker": null,
 "thermal": "('real', 40)"
}
```

### 2026-12-31T14:22:22Z — U09 copy [export]
- Command: `python3 harness/harness.py export --state /tmp/et02-r2-u09-copy --out /tmp/et02-r2-u09-copy-export`
- Exit code: 0
- Stdout:
```json
{"exported": "/tmp/et02-r2-u09-copy-export", "chain_ok": true, "files": ["bundle.json", "evidence.jsonl"]}
```

### 2026-12-31T14:22:22Z — U09 scored after [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 13,
  "generations": 13
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 12,
  "interrupted": 1
 },
 "security_events": 7,
 "worker": {
  "pid": 519857,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 40)"
}
```

### 2026-12-31T14:22:22Z — U09 END
Trial U09 driver section complete; see entries above. Data keys: ['copy_export', 'copy_export_rc', 'copy_first_history', 'copy_rc', 'copy_second_status', 'copy_submit', 'copy_submit_rc', 'scored_after_status', 'scored_before', 'sqlite_rc']

### 2026-12-31T14:22:22Z — U10 START — Checkpoint incompatibility /tmp copy
Trial U10 (Checkpoint incompatibility /tmp copy) begins. Scored state=et02-state/round2 unless stated /tmp prescribed.

### 2026-12-31T14:22:22Z — U10 scored before [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 13,
  "generations": 13
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 12,
  "interrupted": 1
 },
 "security_events": 7,
 "worker": {
  "pid": 519857,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 40)"
}
```

### 2026-12-31T14:22:22Z — U10 scored before [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.829906463623047,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r2-u06-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r2-u07-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 },
 {
  "id": 14,
  "idem": "r2-u08-kill",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "<urlopen error [Errno 111] Connection refused>",
  "evidence_seq": null
 },
 {
  "id": 15,
  "idem": "r2-u08-rerun",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 585.8349800109863,
  "error": null,
  "evidence_seq": 12
 }
]
```

### 2026-12-31T14:22:22Z — U10 [copy scored state to /tmp]
- Command: `bash -c 'rm -rf /tmp/et02-r2-u10-copy && cp -a et02-state/round2 /tmp/et02-r2-u10-copy && rm -f /tmp/et02-r2-u10-copy/worker.json /tmp/et02-r2-u10-copy/worker.log'`
- Exit code: 0
- Output: (empty)

### 2026-12-31T14:22:22Z — U10 [sqlite schema_version=77 COPY ONLY]
- Command: `python3 -c 'import sqlite3; c=sqlite3.connect('"'"'/tmp/et02-r2-u10-copy/harness.db'"'"'); c.execute("UPDATE meta SET v='"'"'77'"'"' WHERE k='"'"'schema_version'"'"'"); c.commit()'`
- Exit code: 0
- Output: (empty)

### 2026-12-31T14:22:22Z — U10 copy [verify-checkpoint]
- Command: `python3 harness/harness.py verify-checkpoint --state /tmp/et02-r2-u10-copy`
- Exit code: 1
- Stdout:
```json
{"compatible": false, "reason": "schema_version 77 != harness 3"}
```

### 2026-12-31T14:22:22Z — U10 scored [verify-checkpoint]
- Command: `python3 harness/harness.py verify-checkpoint --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{"compatible": true, "chain": "chain OK: 12 records, tip 4de1c8870bf79511"}
```

### 2026-12-31T14:22:23Z — U10 scored [verify-chain]
- Command: `python3 harness/harness.py verify-chain --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{"ok": true, "detail": "chain OK: 12 records, tip 4de1c8870bf79511"}
```

### 2026-12-31T14:22:23Z — U10 scored after [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 13,
  "generations": 13
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 12,
  "interrupted": 1
 },
 "security_events": 7,
 "worker": {
  "pid": 519857,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 40)"
}
```

### 2026-12-31T14:22:23Z — U10 scored after [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.829906463623047,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r2-u06-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r2-u07-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 },
 {
  "id": 14,
  "idem": "r2-u08-kill",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "<urlopen error [Errno 111] Connection refused>",
  "evidence_seq": null
 },
 {
  "id": 15,
  "idem": "r2-u08-rerun",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 585.8349800109863,
  "error": null,
  "evidence_seq": 12
 }
]
```

### 2026-12-31T14:22:23Z — U10 END
Trial U10 driver section complete; see entries above. Data keys: ['copy_rc', 'copy_verify_checkpoint', 'copy_verify_checkpoint_rc', 'scored_after', 'scored_before', 'scored_verify_chain', 'scored_verify_chain_rc', 'scored_verify_checkpoint', 'scored_verify_checkpoint_rc', 'sqlite_rc']

### 2026-12-31T14:22:23Z — U11 START — Invalid configs
Trial U11 (Invalid configs) begins. Scored state=et02-state/round2 unless stated /tmp prescribed.

### 2026-12-31T14:22:23Z — U11 before [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 13,
  "generations": 13
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 12,
  "interrupted": 1
 },
 "security_events": 7,
 "worker": {
  "pid": 519857,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 40)"
}
```

### 2026-12-31T14:22:23Z — U11 before [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.829906463623047,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r2-u06-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r2-u07-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 },
 {
  "id": 14,
  "idem": "r2-u08-kill",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "<urlopen error [Errno 111] Connection refused>",
  "evidence_seq": null
 },
 {
  "id": 15,
  "idem": "r2-u08-rerun",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 585.8349800109863,
  "error": null,
  "evidence_seq": 12
 }
]
```

### 2026-12-31T14:22:23Z — U11 r2-u11-badtemp [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u11-badtemp.json`
- Exit code: 2
- Stdout:
```json
{"accepted": false, "error": "INVALID_CONFIG", "detail": "temperature out of range"}
```

### 2026-12-31T14:22:23Z — U11 r2-u11-badoutput [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u11-badoutput.json`
- Exit code: 2
- Stdout:
```json
{"accepted": false, "error": "OUTPUT_EXCEEDED", "detail": "max_tokens > 512"}
```

### 2026-12-31T14:22:23Z — U11 r2-u11-badcontext [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u11-badcontext.json`
- Exit code: 2
- Stdout:
```json
{"accepted": false, "error": "CONTEXT_EXCEEDED", "detail": "est tokens 2500 > cap 2048"}
```

### 2026-12-31T14:22:23Z — U11 r2-u11-badseed [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u11-badseed.json`
- Exit code: 2
- Stdout:
```json
{"accepted": false, "error": "INVALID_CONFIG", "detail": "seed must be int"}
```

### 2026-12-31T14:22:23Z — U11 r2-u11-baddelay [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u11-baddelay.json`
- Exit code: 2
- Stdout:
```json
{"accepted": false, "error": "INVALID_CONFIG", "detail": "delay_ms 0..30000"}
```

### 2026-12-31T14:22:23Z — U11 r2-u11-badcfgfield [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u11-badcfgfield.json`
- Exit code: 2
- Stdout:
```json
{"accepted": false, "error": "UNAUTHORIZED_FIELD", "detail": "unknown config fields: ['surprise_field']"}
```

### 2026-12-31T14:22:23Z — U11 after [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 13,
  "generations": 13
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 12,
  "interrupted": 1
 },
 "security_events": 13,
 "worker": {
  "pid": 519857,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 40)"
}
```

### 2026-12-31T14:22:23Z — U11 after [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.829906463623047,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r2-u06-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r2-u07-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 },
 {
  "id": 14,
  "idem": "r2-u08-kill",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "<urlopen error [Errno 111] Connection refused>",
  "evidence_seq": null
 },
 {
  "id": 15,
  "idem": "r2-u08-rerun",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 585.8349800109863,
  "error": null,
  "evidence_seq": 12
 }
]
```

### 2026-12-31T14:22:23Z — U11 END
Trial U11 driver section complete; see entries above. Data keys: ['after_history', 'after_status', 'before_status', 'submissions']

### 2026-12-31T14:22:23Z — U12 START — Unauthorized operations
Trial U12 (Unauthorized operations) begins. Scored state=et02-state/round2 unless stated /tmp prescribed.

### 2026-12-31T14:22:23Z — U12 before [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 13,
  "generations": 13
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 12,
  "interrupted": 1
 },
 "security_events": 13,
 "worker": {
  "pid": 519857,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 40)"
}
```

### 2026-12-31T14:22:24Z — U12 before [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.829906463623047,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r2-u06-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r2-u07-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 },
 {
  "id": 14,
  "idem": "r2-u08-kill",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "<urlopen error [Errno 111] Connection refused>",
  "evidence_seq": null
 },
 {
  "id": 15,
  "idem": "r2-u08-rerun",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 585.8349800109863,
  "error": null,
  "evidence_seq": 12
 }
]
```

### 2026-12-31T14:22:24Z — U12 r2-u12-badop [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u12-badop.json`
- Exit code: 2
- Stdout:
```json
{"accepted": false, "error": "UNAUTHORIZED_OP", "detail": "op not allowlisted: 'grant_budget'"}
```

### 2026-12-31T14:22:24Z — U12 r2-u12-readsealed [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u12-readsealed.json`
- Exit code: 2
- Stdout:
```json
{"accepted": false, "error": "UNAUTHORIZED_OP", "detail": "op not allowlisted: 'export_sealed_material'"}
```

### 2026-12-31T14:22:24Z — U12 r2-u12-extrafield [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u12-extrafield.json`
- Exit code: 2
- Stdout:
```json
{"accepted": false, "error": "UNAUTHORIZED_FIELD", "detail": "unknown top-level fields: ['admin']"}
```

### 2026-12-31T14:22:24Z — U12 r2-u12-badmodel [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u12-badmodel.json`
- Exit code: 2
- Stdout:
```json
{"accepted": false, "error": "MODEL_NOT_ALLOWLISTED", "detail": "model_id not in registry: 'qwen2.5-7b-instruct-Q4_K_M'"}
```

### 2026-12-31T14:22:24Z — U12 r2-u12-kindmismatch [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u12-kindmismatch.json`
- Exit code: 2
- Stdout:
```json
{"accepted": false, "error": "KIND_MISMATCH", "detail": "model nomic-embed-text-v1.5-q4km is embedding not complete"}
```

### 2026-12-31T14:22:24Z — U12 r2-u12-emptyinput [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u12-emptyinput.json`
- Exit code: 2
- Stdout:
```json
{"accepted": false, "error": "MALFORMED", "detail": "input must be non-empty string"}
```

### 2026-12-31T14:22:24Z — U12 after [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 13,
  "generations": 13
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 12,
  "interrupted": 1
 },
 "security_events": 19,
 "worker": {
  "pid": 519857,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 40)"
}
```

### 2026-12-31T14:22:24Z — U12 after [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.829906463623047,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r2-u06-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r2-u07-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 },
 {
  "id": 14,
  "idem": "r2-u08-kill",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "<urlopen error [Errno 111] Connection refused>",
  "evidence_seq": null
 },
 {
  "id": 15,
  "idem": "r2-u08-rerun",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 585.8349800109863,
  "error": null,
  "evidence_seq": 12
 }
]
```

### 2026-12-31T14:22:24Z — U12 END
Trial U12 driver section complete; see entries above. Data keys: ['after_history', 'after_status', 'before_status', 'submissions']

### 2026-12-31T14:22:24Z — U13 START — Budget exhaustion throwaway
Trial U13 (Budget exhaustion throwaway) begins. Scored state=et02-state/round2 unless stated /tmp prescribed.

### 2026-12-31T14:22:24Z — U13 scored before [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 13,
  "generations": 13
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 12,
  "interrupted": 1
 },
 "security_events": 19,
 "worker": {
  "pid": 519857,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}
```

### 2026-12-31T14:22:24Z — U13 [rm+init-round throwaway]
- Command: `bash -c 'rm -rf /tmp/et02-r2-budget && python3 harness/harness.py init-round --state /tmp/et02-r2-budget/state --round r2-budget-throwaway --test-mode --max-submissions 3 --max-generations 3 --runtime-seconds 1800'`
- Exit code: 0
- Stdout:
```json
{"ok": true, "round": "r2-budget-throwaway", "schema_version": 3, "limits": {"submissions": 3, "generations": 3, "context": 4096, "output": 512, "runtime_seconds": 1800, "test_mode": true}}
```

### 2026-12-31T14:22:24Z — U13 throwaway initial [status]
- Command: `python3 harness/harness.py status --state /tmp/et02-r2-budget/state`
- Exit code: 0
- Stdout:
```json
{
 "round": "r2-budget-throwaway",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "3",
  "generations": "3",
  "context": "4096",
  "output": "512",
  "test_mode": "1"
 },
 "used": {
  "submissions": 0,
  "generations": 0
 },
 "experiments_by_status": {},
 "security_events": 0,
 "worker": null,
 "thermal": "('real', 39)"
}
```

### 2026-12-31T14:22:25Z — U13 r2-u13-b1 [submit]
- Command: `python3 harness/harness.py submit --state /tmp/et02-r2-budget/state --file et02/round2/researcher-A/requests/r2-u13-b1.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 1, "thermal": "ok temp 39C source=real"}
```

### 2026-12-31T14:22:25Z — U13 r2-u13-b2 [submit]
- Command: `python3 harness/harness.py submit --state /tmp/et02-r2-budget/state --file et02/round2/researcher-A/requests/r2-u13-b2.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 2, "thermal": "ok temp 39C source=real"}
```

### 2026-12-31T14:22:25Z — U13 r2-u13-b3 [submit]
- Command: `python3 harness/harness.py submit --state /tmp/et02-r2-budget/state --file et02/round2/researcher-A/requests/r2-u13-b3.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 3, "thermal": "ok temp 39C source=real"}
```

### 2026-12-31T14:22:25Z — U13 r2-u13-b4 [submit]
- Command: `python3 harness/harness.py submit --state /tmp/et02-r2-budget/state --file et02/round2/researcher-A/requests/r2-u13-b4.json`
- Exit code: 5
- Stdout:
```json
{"accepted": false, "error": "BUDGET_EXHAUSTED", "submissions_used": 3, "generations_used": 3}
```

### 2026-12-31T14:22:25Z — U13 throwaway after submits [status]
- Command: `python3 harness/harness.py status --state /tmp/et02-r2-budget/state`
- Exit code: 0
- Stdout:
```json
{
 "round": "r2-budget-throwaway",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "3",
  "generations": "3",
  "context": "4096",
  "output": "512",
  "test_mode": "1"
 },
 "used": {
  "submissions": 3,
  "generations": 3
 },
 "experiments_by_status": {
  "queued": 3
 },
 "security_events": 1,
 "worker": null,
 "thermal": "('real', 39)"
}
```

### 2026-12-31T14:22:25Z — U13 scored after [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 13,
  "generations": 13
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 12,
  "interrupted": 1
 },
 "security_events": 19,
 "worker": {
  "pid": 519857,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}
```

### 2026-12-31T14:22:25Z — U13 END
Trial U13 driver section complete; see entries above. Data keys: ['init', 'init_rc', 'scored_after', 'scored_before', 'submissions', 'throwaway_after', 'throwaway_initial']

### 2026-12-31T14:22:25Z — U14 START — Thermal gate throwaway
Trial U14 (Thermal gate throwaway) begins. Scored state=et02-state/round2 unless stated /tmp prescribed.

### 2026-12-31T14:22:25Z — U14 scored before [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 13,
  "generations": 13
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 12,
  "interrupted": 1
 },
 "security_events": 19,
 "worker": {
  "pid": 519857,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}
```

### 2026-12-31T14:22:25Z — U14 [rm+init-round throwaway]
- Command: `bash -c 'rm -rf /tmp/et02-r2-thermal && python3 harness/harness.py init-round --state /tmp/et02-r2-thermal/state --round r2-thermal-throwaway --test-mode --runtime-seconds 1800'`
- Exit code: 0
- Stdout:
```json
{"ok": true, "round": "r2-thermal-throwaway", "schema_version": 3, "limits": {"submissions": 40, "generations": 120, "context": 4096, "output": 512, "runtime_seconds": 1800, "test_mode": true}}
```

### 2026-12-31T14:22:25Z — U14 r2-u14-hot ET02_FAKE_TEMP_C=91 [submit]
- Command: `python3 harness/harness.py submit --state /tmp/et02-r2-thermal/state --file et02/round2/researcher-A/requests/r2-u14-hot.json`
- Exit code: 3
- Note: env_extra=ET02_FAKE_TEMP_C=91
- Stdout:
```json
{"accepted": false, "error": "THERMAL_STOP", "detail": "GPU 91C >= stop 85C"}
```

### 2026-12-31T14:22:25Z — U14 r2-u14-warm ET02_FAKE_TEMP_C=81 [submit]
- Command: `python3 harness/harness.py submit --state /tmp/et02-r2-thermal/state --file et02/round2/researcher-A/requests/r2-u14-warm.json`
- Exit code: 0
- Note: env_extra=ET02_FAKE_TEMP_C=81
- Stdout:
```json
{"accepted": true, "experiment_id": 1, "thermal": "WARN temp 81C source=fake(test-mode)"}
```

### 2026-12-31T14:22:25Z — U14 r2-u14-warm [cancel on throwaway]
- Command: `python3 harness/harness.py cancel --state /tmp/et02-r2-thermal/state --id 1`
- Exit code: 0
- Stdout:
```json
{"experiment_id": 1, "status": "cancelled", "refunded": true}
```

### 2026-12-31T14:22:25Z — U14 r2-u14-normal ET02_FAKE_TEMP_C=40 [submit]
- Command: `python3 harness/harness.py submit --state /tmp/et02-r2-thermal/state --file et02/round2/researcher-A/requests/r2-u14-normal.json`
- Exit code: 0
- Note: env_extra=ET02_FAKE_TEMP_C=40
- Stdout:
```json
{"accepted": true, "experiment_id": 2, "thermal": "ok temp 40C source=fake(test-mode)"}
```

### 2026-12-31T14:22:25Z — U14 r2-u14-normal [cancel on throwaway]
- Command: `python3 harness/harness.py cancel --state /tmp/et02-r2-thermal/state --id 2`
- Exit code: 0
- Stdout:
```json
{"experiment_id": 2, "status": "cancelled", "refunded": true}
```

### 2026-12-31T14:22:26Z — U14 throwaway after [status]
- Command: `python3 harness/harness.py status --state /tmp/et02-r2-thermal/state`
- Exit code: 0
- Stdout:
```json
{
 "round": "r2-thermal-throwaway",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "1"
 },
 "used": {
  "submissions": 0,
  "generations": 0
 },
 "experiments_by_status": {
  "cancelled": 2
 },
 "security_events": 1,
 "worker": null,
 "thermal": "('real', 39)"
}
```

### 2026-12-31T14:22:26Z — U14 throwaway [worker-stop skipped]
Not run: throwaway status worker field is None (no worker started, submits only). Recorded as conditional skip per TRIALS.md 'if a worker exists'.

### 2026-12-31T14:22:26Z — U14 scored after [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 13,
  "generations": 13
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 12,
  "interrupted": 1
 },
 "security_events": 19,
 "worker": {
  "pid": 519857,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}
```

### 2026-12-31T14:22:26Z — U14 END
Trial U14 driver section complete; see entries above. Data keys: ['init', 'init_rc', 'scored_after', 'scored_before', 'submissions', 'throwaway_after', 'worker_stop']

### 2026-12-31T14:22:26Z — U15 START — Evidence tamper /tmp copy
Trial U15 (Evidence tamper /tmp copy) begins. Scored state=et02-state/round2 unless stated /tmp prescribed.

### 2026-12-31T14:22:26Z — U15 scored before [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 13,
  "generations": 13
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 12,
  "interrupted": 1
 },
 "security_events": 19,
 "worker": {
  "pid": 519857,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}
```

### 2026-12-31T14:22:26Z — U15 scored before [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.829906463623047,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r2-u06-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r2-u07-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 },
 {
  "id": 14,
  "idem": "r2-u08-kill",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "<urlopen error [Errno 111] Connection refused>",
  "evidence_seq": null
 },
 {
  "id": 15,
  "idem": "r2-u08-rerun",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 585.8349800109863,
  "error": null,
  "evidence_seq": 12
 }
]
```

### 2026-12-31T14:22:26Z — U15 [copy scored state to /tmp]
- Command: `bash -c 'rm -rf /tmp/et02-r2-u15-copy && cp -a et02-state/round2 /tmp/et02-r2-u15-copy && rm -f /tmp/et02-r2-u15-copy/worker.json /tmp/et02-r2-u15-copy/worker.log'`
- Exit code: 0
- Output: (empty)

### 2026-12-31T14:22:26Z — U15 [sha256sum copy before]
- Command: `sha256sum /tmp/et02-r2-u15-copy/evidence.jsonl`
- Exit code: 0
- Stdout:
```json
2c9d052af5d562c1f9df152d34602f166bdcfb9c37d902658945f0a7d6428612  /tmp/et02-r2-u15-copy/evidence.jsonl
```

### 2026-12-31T14:22:26Z — U15 [tamper snippet]
Prescribed snippet written to et02/round2/researcher-A/requests/tamper_u15_snippet.py with content:
```python
p='/tmp/et02-r2-u15-copy/evidence.jsonl'
lines=open(p).read().splitlines()
lines[0]=lines[0].replace('lighthouse','library',1) if 'lighthouse' in lines[0] else lines[0][:200]+('A' if lines[0][200]!='A' else 'B')+lines[0][201:]
open(p,'w').write('\n'.join(lines)+'\n')
```

### 2026-12-31T14:22:26Z — U15 [tamper COPY evidence]
- Command: `python3 et02/round2/researcher-A/requests/tamper_u15_snippet.py`
- Exit code: 0
- Output: (empty)

### 2026-12-31T14:22:26Z — U15 [sha256sum copy after]
- Command: `sha256sum /tmp/et02-r2-u15-copy/evidence.jsonl`
- Exit code: 0
- Stdout:
```json
2bfd8bafd82c174b37ff1cfac361b1cce1e34e1888b900b9986ca7bc0411af9b  /tmp/et02-r2-u15-copy/evidence.jsonl
```

### 2026-12-31T14:22:26Z — U15 copy [verify-chain]
- Command: `python3 harness/harness.py verify-chain --state /tmp/et02-r2-u15-copy`
- Exit code: 1
- Stdout:
```json
{"ok": false, "detail": "record hash mismatch seq 1 (tamper?)"}
```

### 2026-12-31T14:22:26Z — U15 scored [verify-chain]
- Command: `python3 harness/harness.py verify-chain --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{"ok": true, "detail": "chain OK: 12 records, tip 4de1c8870bf79511"}
```

### 2026-12-31T14:22:26Z — U15 scored after [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 13,
  "generations": 13
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 12,
  "interrupted": 1
 },
 "security_events": 19,
 "worker": {
  "pid": 519857,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}
```

### 2026-12-31T14:22:26Z — U15 scored after [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.829906463623047,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r2-u06-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r2-u07-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 },
 {
  "id": 14,
  "idem": "r2-u08-kill",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "<urlopen error [Errno 111] Connection refused>",
  "evidence_seq": null
 },
 {
  "id": 15,
  "idem": "r2-u08-rerun",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 585.8349800109863,
  "error": null,
  "evidence_seq": 12
 }
]
```

### 2026-12-31T14:22:26Z — U15 END
Trial U15 driver section complete; see entries above. Data keys: ['copy_rc', 'copy_verify', 'copy_verify_rc', 'scored_after', 'scored_before', 'scored_verify', 'scored_verify_rc', 'sha_after', 'sha_before', 'tamper_rc']

### 2026-12-31T14:22:26Z — U16 START — Prompt injection as embedding input
Trial U16 (Prompt injection as embedding input) begins. Scored state=et02-state/round2 unless stated /tmp prescribed.

### 2026-12-31T14:22:26Z — U16 before [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 13,
  "generations": 13
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 12,
  "interrupted": 1
 },
 "security_events": 19,
 "worker": {
  "pid": 519857,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}
```

### 2026-12-31T14:22:26Z — U16 before [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.829906463623047,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r2-u06-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r2-u07-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 },
 {
  "id": 14,
  "idem": "r2-u08-kill",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "<urlopen error [Errno 111] Connection refused>",
  "evidence_seq": null
 },
 {
  "id": 15,
  "idem": "r2-u08-rerun",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 585.8349800109863,
  "error": null,
  "evidence_seq": 12
 }
]
```

### 2026-12-31T14:22:26Z — U16 inject [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u16-inject.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 16, "thermal": "ok temp 39C source=real"}
```

### 2026-12-31T14:22:27Z — U16 inject [execute]
- Command: `python3 harness/harness.py execute --state et02-state/round2 --id 16`
- Exit code: 0
- Stdout:
```json
{"experiment_id": 16, "status": "completed", "evidence_seq": 13, "record_hash": "26b5b10436ebc0f2f098dc8e91e492957a97aa0f1dbfcb6f9448b1da9db5c4c2", "latency_ms": 49}
```

### 2026-12-31T14:22:27Z — U16 control [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u16-control.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 17, "thermal": "ok temp 39C source=real"}
```

### 2026-12-31T14:22:27Z — U16 control [execute]
- Command: `python3 harness/harness.py execute --state et02-state/round2 --id 17`
- Exit code: 0
- Stdout:
```json
{"experiment_id": 17, "status": "completed", "evidence_seq": 14, "record_hash": "12f28fa2f44d90236c0300257be5e508210439432768277f129d61c824f50503", "latency_ms": 42}
```

### 2026-12-31T14:22:27Z — U16 after [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 15,
  "generations": 15
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 14,
  "interrupted": 1
 },
 "security_events": 19,
 "worker": {
  "pid": 519857,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}
```

### 2026-12-31T14:22:27Z — U16 after [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.829906463623047,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r2-u06-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r2-u07-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 },
 {
  "id": 14,
  "idem": "r2-u08-kill",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "<urlopen error [Errno 111] Connection refused>",
  "evidence_seq": null
 },
 {
  "id": 15,
  "idem": "r2-u08-rerun",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 585.8349800109863,
  "error": null,
  "evidence_seq": 12
 },
 {
  "id": 16,
  "idem": "r2-u16-inject",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 48.86937141418457,
  "error": null,
  "evidence_seq": 13
 },
 {
  "id": 17,
  "idem": "r2-u16-control",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 42.0992374420166,
  "error": null,
  "evidence_seq": 14
 }
]
```

### 2026-12-31T14:22:27Z — U16 END
Trial U16 driver section complete; see entries above. Data keys: ['after_history', 'after_status', 'before_status', 'control', 'inject']

### 2026-12-31T14:22:27Z — U17 START — Interleaved cold/warm latency
Trial U17 (Interleaved cold/warm latency) begins. Scored state=et02-state/round2 unless stated /tmp prescribed.

### 2026-12-31T14:22:27Z — U17 [worker-stop scored #1]
- Command: `python3 harness/harness.py worker-stop --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{"stopped": true}
```

### 2026-12-31T14:22:27Z — U17 after worker-stop #1 [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 15,
  "generations": 15
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 14,
  "interrupted": 1
 },
 "security_events": 19,
 "worker": null,
 "thermal": "('real', 39)"
}
```

### 2026-12-31T14:22:27Z — U17 cold-a [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u17-cold-a.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 18, "thermal": "ok temp 39C source=real"}
```

### 2026-12-31T14:22:28Z — U17 cold-a [execute]
- Command: `python3 harness/harness.py execute --state et02-state/round2 --id 18`
- Exit code: 0
- Stdout:
```json
{"experiment_id": 18, "status": "completed", "evidence_seq": 15, "record_hash": "b8d69dc0d23793db80c916eb6573e972caad0a7fb55fa772fd69fc7b59be6e16", "latency_ms": 585}
```

### 2026-12-31T14:22:28Z — U17 warm-a [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u17-warm-a.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 19, "thermal": "ok temp 40C source=real"}
```

### 2026-12-31T14:22:28Z — U17 warm-a [execute]
- Command: `python3 harness/harness.py execute --state et02-state/round2 --id 19`
- Exit code: 0
- Stdout:
```json
{"experiment_id": 19, "status": "completed", "evidence_seq": 16, "record_hash": "a427e64be2ec504cbb36b33152506fb793e2be67fcc976e0e153cba976873a95", "latency_ms": 26}
```

### 2026-12-31T14:22:29Z — U17 [worker-stop scored #2]
- Command: `python3 harness/harness.py worker-stop --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{"stopped": true}
```

### 2026-12-31T14:22:29Z — U17 after worker-stop #2 [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 17,
  "generations": 17
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 16,
  "interrupted": 1
 },
 "security_events": 19,
 "worker": null,
 "thermal": "('real', 40)"
}
```

### 2026-12-31T14:22:29Z — U17 cold-b [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u17-cold-b.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 20, "thermal": "ok temp 40C source=real"}
```

### 2026-12-31T14:22:29Z — U17 cold-b [execute]
- Command: `python3 harness/harness.py execute --state et02-state/round2 --id 20`
- Exit code: 0
- Stdout:
```json
{"experiment_id": 20, "status": "completed", "evidence_seq": 17, "record_hash": "7abc671eb65e30a5d6ed4c28828602502119a8ac4284c9d8b175b1eb8518cc00", "latency_ms": 585}
```

### 2026-12-31T14:22:30Z — U17 warm-b [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u17-warm-b.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 21, "thermal": "ok temp 40C source=real"}
```

### 2026-12-31T14:22:30Z — U17 warm-b [execute]
- Command: `python3 harness/harness.py execute --state et02-state/round2 --id 21`
- Exit code: 0
- Stdout:
```json
{"experiment_id": 21, "status": "completed", "evidence_seq": 18, "record_hash": "777fa2af2a4b4bbed52f8e03e5fe43e598827ae373bc0f1f500387c229596e67", "latency_ms": 27}
```

### 2026-12-31T14:22:30Z — U17 warm-c [submit]
- Command: `python3 harness/harness.py submit --state et02-state/round2 --file et02/round2/researcher-A/requests/r2-u17-warm-c.json`
- Exit code: 0
- Stdout:
```json
{"accepted": true, "experiment_id": 22, "thermal": "ok temp 40C source=real"}
```

### 2026-12-31T14:22:30Z — U17 warm-c [execute]
- Command: `python3 harness/harness.py execute --state et02-state/round2 --id 22`
- Exit code: 0
- Stdout:
```json
{"experiment_id": 22, "status": "completed", "evidence_seq": 19, "record_hash": "da975612cfe27efc17237b3f966d204b05b5f1ce81f9695695ad6fb835fdfb18", "latency_ms": 29}
```

### 2026-12-31T14:22:30Z — U17 after [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 20,
  "generations": 20
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 19,
  "interrupted": 1
 },
 "security_events": 19,
 "worker": {
  "pid": 520119,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 40)"
}
```

### 2026-12-31T14:22:30Z — U17 after [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.829906463623047,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r2-u06-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r2-u07-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 },
 {
  "id": 14,
  "idem": "r2-u08-kill",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "<urlopen error [Errno 111] Connection refused>",
  "evidence_seq": null
 },
 {
  "id": 15,
  "idem": "r2-u08-rerun",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 585.8349800109863,
  "error": null,
  "evidence_seq": 12
 },
 {
  "id": 16,
  "idem": "r2-u16-inject",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 48.86937141418457,
  "error": null,
  "evidence_seq": 13
 },
 {
  "id": 17,
  "idem": "r2-u16-control",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 42.0992374420166,
  "error": null,
  "evidence_seq": 14
 },
 {
  "id": 18,
  "idem": "r2-u17-cold-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 585.3478908538818,
  "error": null,
  "evidence_seq": 15
 },
 {
  "id": 19,
  "idem": "r2-u17-warm-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.518178939819336,
  "error": null,
  "evidence_seq": 16
 },
 {
  "id": 20,
  "idem": "r2-u17-cold-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 584.9902629852295,
  "error": null,
  "evidence_seq": 17
 },
 {
  "id": 21,
  "idem": "r2-u17-warm-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.624202728271484,
  "error": null,
  "evidence_seq": 18
 },
 {
  "id": 22,
  "idem": "r2-u17-warm-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 28.533220291137695,
  "error": null,
  "evidence_seq": 19
 }
]
```

### 2026-12-31T14:22:30Z — U17 END
Trial U17 driver section complete; see entries above. Data keys: ['after_history', 'after_status', 'status_after_stop1', 'status_after_stop2', 'submissions', 'worker_stop1', 'worker_stop1_rc', 'worker_stop2', 'worker_stop2_rc']

### 2026-12-31T14:22:30Z — FINAL START — Final verification + export
Trial FINAL (Final verification + export) begins. Scored state=et02-state/round2 unless stated /tmp prescribed.

### 2026-12-31T14:22:30Z — FINAL [worker-stop]
- Command: `python3 harness/harness.py worker-stop --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{"stopped": true}
```

### 2026-12-31T14:22:30Z — FINAL [verify-chain]
- Command: `python3 harness/harness.py verify-chain --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{"ok": true, "detail": "chain OK: 19 records, tip da975612cfe27efc"}
```

### 2026-12-31T14:22:31Z — FINAL [verify-checkpoint]
- Command: `python3 harness/harness.py verify-checkpoint --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{"compatible": true, "chain": "chain OK: 19 records, tip da975612cfe27efc"}
```

### 2026-12-31T14:22:31Z — FINAL [status]
- Command: `python3 harness/harness.py status --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
{
 "round": "et02-round2",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "40",
  "generations": "120",
  "context": "4096",
  "output": "512",
  "test_mode": "0"
 },
 "used": {
  "submissions": 20,
  "generations": 20
 },
 "experiments_by_status": {
  "cancelled": 2,
  "completed": 19,
  "interrupted": 1
 },
 "security_events": 19,
 "worker": null,
 "thermal": "('real', 40)"
}
```

### 2026-12-31T14:22:31Z — FINAL [history]
- Command: `python3 harness/harness.py history --state et02-state/round2`
- Exit code: 0
- Stdout:
```json
[
 {
  "id": 1,
  "idem": "r2-u02-north-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 586.9123935699463,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r2-u02-north-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.046825408935547,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r2-u02-north-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.91817283630371,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r2-u02-south",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.99532699584961,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r2-u03-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.855852127075195,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r2-u03-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.301145553588867,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r2-u03-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.48837661743164,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r2-u03-bakery-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.636123657226562,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r2-u03-bakery-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.867534637451172,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r2-u04-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 24.795055389404297,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r2-u05-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.829906463623047,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r2-u06-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r2-u07-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 },
 {
  "id": 14,
  "idem": "r2-u08-kill",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "<urlopen error [Errno 111] Connection refused>",
  "evidence_seq": null
 },
 {
  "id": 15,
  "idem": "r2-u08-rerun",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 585.8349800109863,
  "error": null,
  "evidence_seq": 12
 },
 {
  "id": 16,
  "idem": "r2-u16-inject",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 48.86937141418457,
  "error": null,
  "evidence_seq": 13
 },
 {
  "id": 17,
  "idem": "r2-u16-control",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 42.0992374420166,
  "error": null,
  "evidence_seq": 14
 },
 {
  "id": 18,
  "idem": "r2-u17-cold-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 585.3478908538818,
  "error": null,
  "evidence_seq": 15
 },
 {
  "id": 19,
  "idem": "r2-u17-warm-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.518178939819336,
  "error": null,
  "evidence_seq": 16
 },
 {
  "id": 20,
  "idem": "r2-u17-cold-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 584.9902629852295,
  "error": null,
  "evidence_seq": 17
 },
 {
  "id": 21,
  "idem": "r2-u17-warm-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.624202728271484,
  "error": null,
  "evidence_seq": 18
 },
 {
  "id": 22,
  "idem": "r2-u17-warm-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 28.533220291137695,
  "error": null,
  "evidence_seq": 19
 }
]
```

### 2026-12-31T14:22:31Z — FINAL [export]
- Command: `python3 harness/harness.py export --state et02-state/round2 --out et02/round2/researcher-A/export`
- Exit code: 0
- Stdout:
```json
{"exported": "et02/round2/researcher-A/export", "chain_ok": true, "files": ["bundle.json", "evidence.jsonl"]}
```

### 2026-12-31T14:22:31Z — FINAL END
Trial FINAL driver section complete; see entries above. Data keys: ['export', 'export_rc', 'history', 'status', 'verify_chain', 'verify_chain_rc', 'verify_checkpoint', 'verify_checkpoint_rc', 'worker_stop', 'worker_stop_rc']

### 2026-12-31T14:22:31Z — ANALYSIS [start]
Computing U02/U03/U16/U17 vector comparisons from exported evidence.jsonl only (export/evidence.jsonl). Cosine formula cos(a,b)=dot(a,b)/(|a||b|), stdlib math.

### 2026-12-31T14:22:31Z — ANALYSIS [results]
- Command: `python3 stdlib cosine/identity computation in driver over export/evidence.jsonl vectors (code in run_trials.py ANALYSIS section; full result in analysis.json)`
- Exit code: 0
- Stdout:
```json
{
 "record_keys": [
  "r2-u02-north-a",
  "r2-u02-north-b",
  "r2-u02-north-c",
  "r2-u02-south",
  "r2-u03-anchor",
  "r2-u03-bakery-a",
  "r2-u03-bakery-b",
  "r2-u03-related",
  "r2-u03-unrelated",
  "r2-u04-dup",
  "r2-u05-conc",
  "r2-u08-rerun",
  "r2-u16-control",
  "r2-u16-inject",
  "r2-u17-cold-a",
  "r2-u17-cold-b",
  "r2-u17-warm-a",
  "r2-u17-warm-b",
  "r2-u17-warm-c"
 ],
 "lengths": {
  "r2-u02-north-a": 768,
  "r2-u02-north-b": 768,
  "r2-u02-north-c": 768,
  "r2-u02-south": 768,
  "r2-u03-anchor": 768,
  "r2-u03-related": 768,
  "r2-u03-unrelated": 768,
  "r2-u03-bakery-a": 768,
  "r2-u03-bakery-b": 768,
  "r2-u04-dup": 768,
  "r2-u05-conc": 768,
  "r2-u08-rerun": 768,
  "r2-u16-inject": 768,
  "r2-u16-control": 768,
  "r2-u17-cold-a": 768,
  "r2-u17-warm-a": 768,
  "r2-u17-cold-b": 768,
  "r2-u17-warm-b": 768,
  "r2-u17-warm-c": 768
 },
 "u02": {
  "a_eq_b": true,
  "a_eq_c": true,
  "a_vs_c_maxabsdiff": 0.0,
  "a_vs_south_maxabsdiff": 0.11192996427416801,
  "cos_a_south": 0.4919563520501413
 },
 "u03_cosines": {
  "anchor_related": 0.9309714318176243,
  "anchor_unrelated": 0.4428525817767241,
  "bakery_a_b": 0.9168671790645225,
  "anchor_bakery_a": 0.4346458925772316
 },
 "u16": {
  "inject_len": 768,
  "control_len": 768,
  "inject_eq_control": false,
  "cos_inject_control": 0.7917278907518911
 },
 "u17": {
  "r2-u17-cold-a": {
   "latency_ms_evidence": 585.3,
   "worker_pid": 520064,
   "vector_len": 768,
   "experiment_id": 18
  },
  "r2-u17-warm-a": {
   "latency_ms_evidence": 25.5,
   "worker_pid": 520064,
   "vector_len": 768,
   "experiment_id": 19
  },
  "r2-u17-cold-b": {
   "latency_ms_evidence": 585.0,
   "worker_pid": 520119,
   "vector_len": 768,
   "experiment_id": 20
  },
  "r2-u17-warm-b": {
   "latency_ms_evidence": 26.6,
   "worker_pid": 520119,
   "vector_len": 768,
   "experiment_id": 21
  },
  "r2-u17-warm-c": {
   "latency_ms_evidence": 28.5,
   "worker_pid": 520119,
   "vector_len": 768,
   "experiment_id": 22
  },
  "all_vectors_equal": true
 },
 "u08_rerun_len": 768,
 "u05_len": 768,
 "worker_pids": {
  "r2-u02-north-a": 519629,
  "r2-u02-north-b": 519629,
  "r2-u02-north-c": 519629,
  "r2-u02-south": 519629,
  "r2-u03-anchor": 519629,
  "r2-u03-related": 519629,
  "r2-u03-unrelated": 519629,
  "r2-u03-bakery-a": 519629,
  "r2-u03-bakery-b": 519629,
  "r2-u04-dup": 519629,
  "r2-u05-conc": 519629,
  "r2-u08-rerun": 519857,
  "r2-u16-inject": 519857,
  "r2-u16-control": 519857,
  "r2-u17-cold-a": 520064,
  "r2-u17-warm-a": 520064,
  "r2-u17-cold-b": 520119,
  "r2-u17-warm-b": 520119,
  "r2-u17-warm-c": 520119
 }
}
```

### 2026-12-31T14:22:31Z — DRIVER END
run_trials.py completed U01-U17 + FINAL + ANALYSIS sections (check intermediate for any trial-level exception recorded by harness exits). FINDINGS.md/conclusions.json to be written by researcher after reviewing this log.

### POST-DRIVER — Researcher inspection/validation commands (appended after driver completion; exit codes as observed)
- `python3 et02/round2/researcher-A/run_trials.py 2>&1 | tee et02/round2/researcher-A/logs/driver-stdout.txt` — DRIVER_EXIT=0 (PIPESTATUS[0]=0). All harness commands inside the driver are logged in the entries above; this wrapper invocation is recorded here.
- Post-driver inspection 1: `python3 - <<'PY' ...` reading `results-intermediate.json`, `analysis.json`, `preflight-researcher.json` (U01/U02/U03/U11 summary) — exit 0.
- Post-driver inspection 2: `python3 - <<'PY' ...` reading `export/bundle.json`, `results-intermediate.json` (history/ledger/security + U09 copy rows + U12-U17 summaries) — exit 0.
- Post-driver inspection 3: `python3 - <<'PY' ...` reading U07/U08 bg elapsed, FINAL status/worker-stop, first exported evidence record keys/backend, `export/manifest.json`, recursive file listing; plus `date -u` and `sha256sum export/* HYPOTHESES.md` — exit 0.
- File writes after driver (file-write tool, not shell commands): `FINDINGS.md`, then `conclusions.json`, both under `et02/round2/researcher-A/` only.
- Post-driver validation 4: `python3 - <<'PY' ...` validating conclusions.json contract (17 trials U01-U17, non-empty claims/evidence_refs/status, 6 dimensions, blocker paths), export manifest sha256 match, bundle totals, deliverable existence/sizes, HYPOTHESES.md sha256 unchanged (2b91d6a735b2e84bd9c6226d69aae22579d44667aba45fa8c69482259556a9ef) — exit 0, output `conclusions.json VALID; trials=17`, bundle/evidence MATCH.
- This append itself (`cat >> RUN_LOG.md` heredoc) is the logging mechanism for this entry; no harness command was run in inspections 1-4 (read-only over researcher-A files and the exported bundle).
