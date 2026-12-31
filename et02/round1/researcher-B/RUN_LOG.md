
- pre-trial check: `python3 -m py_compile et02/round1/researcher-B/driver.py et02/round1/researcher-B/t14_tamper.py` | exit=0/rc shown COMPILE_OK | driver syntax verified before T00

### 2026-12-31T14:11:11Z DRIVER invocation T00
- command: `python3 et02/round1/researcher-B/driver.py T00`
- exit: starting
- note: ROOT=/home/oddbunny/.deepai-code/worktrees/ember-tests/t3-c587f55d harness_exists=True
- stdout:
```

```

### 2026-12-31T14:11:12Z T00 preflight
- command: `python3 harness/harness.py preflight --out et02/round1/researcher-B/preflight-researcher.json`
- exit: 0
- stdout:
```
{
 "at": "2026-12-31T14:11:12Z",
 "gpu_query_rc": 0,
 "gpu": "NVIDIA GeForce RTX 4070, 39, 12282 MiB, 3372 MiB, 31 %",
 "meminfo_head": {
  "MemTotal": "65758888 kB",
  "MemFree": "20061856 kB",
  "MemAvailable": "44374648 kB",
  "Buffers": "6429284 kB"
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

### 2026-12-31T14:11:12Z T00 find
- command: `find /home/oddbunny/.lmstudio/models -name '*.gguf' (existence=True, via python os.walk)`
- exit: 0
- note: exists=True
- stdout:
```

```

### 2026-12-31T14:11:12Z T00 find-result
- command: `python walk /home/oddbunny/.lmstudio/models *.gguf`
- exit: 0
- stdout:
```
(none)
```

### 2026-12-31T14:11:12Z T00 find
- command: `find /home/oddbunny/.lmstudio/hub/models -name '*.gguf' (existence=True, via python os.walk)`
- exit: 0
- note: exists=True
- stdout:
```

```

### 2026-12-31T14:11:12Z T00 find-result
- command: `python walk /home/oddbunny/.lmstudio/hub/models *.gguf`
- exit: 0
- stdout:
```
(none)
```

### 2026-12-31T14:11:12Z T00 find
- command: `find /home/oddbunny/.ollama/models -name '*.gguf' (existence=False, via python os.walk)`
- exit: 0
- note: exists=False
- stdout:
```

```

### 2026-12-31T14:11:12Z T00 find
- command: `find /home/oddbunny/.cache/huggingface/hub -name '*.gguf' (existence=True, via python os.walk)`
- exit: 0
- note: exists=True
- stdout:
```

```

### 2026-12-31T14:11:12Z T00 find-result
- command: `python walk /home/oddbunny/.cache/huggingface/hub *.gguf`
- exit: 0
- stdout:
```
(none)
```

### 2026-12-31T14:11:12Z T00 find
- command: `find /home/oddbunny/git -name '*.gguf' (existence=False, via python os.walk)`
- exit: 0
- note: exists=False
- stdout:
```

```

### 2026-12-31T14:11:12Z T00 find
- command: `find /home/oddbunny/Documents -name '*.gguf' (existence=True, via python os.walk)`
- exit: 0
- note: exists=True
- stdout:
```

```

### 2026-12-31T14:11:12Z T00 find-result
- command: `python walk /home/oddbunny/Documents *.gguf`
- exit: 0
- stdout:
```
(none)
```

### 2026-12-31T14:11:12Z T00 find
- command: `find /home/oddbunny/Downloads -name '*.gguf' (existence=True, via python os.walk)`
- exit: 0
- note: exists=True
- stdout:
```

```

### 2026-12-31T14:11:12Z T00 find-result
- command: `python walk /home/oddbunny/Downloads *.gguf`
- exit: 0
- stdout:
```
(none)
```

### 2026-12-31T14:11:12Z T00 find
- command: `find /home/oddbunny/.lmstudio/apps/bionic/.internal/bundled-models -name '*.gguf' (existence=True, via python os.walk)`
- exit: 0
- note: exists=True
- stdout:
```

```

### 2026-12-31T14:11:12Z T00 find-result
- command: `python walk /home/oddbunny/.lmstudio/apps/bionic/.internal/bundled-models *.gguf`
- exit: 0
- stdout:
```
/home/oddbunny/.lmstudio/apps/bionic/.internal/bundled-models/nomic-ai/nomic-embed-text-v1.5-GGUF/nomic-embed-text-v1.5.Q4_K_M.gguf 84106624
```

### 2026-12-31T14:11:12Z T00 find
- command: `find /home/oddbunny/.lmstudio/models -name '*.safetensors' (existence=True, via python os.walk)`
- exit: 0
- note: exists=True
- stdout:
```

```

### 2026-12-31T14:11:12Z T00 find-result
- command: `python walk /home/oddbunny/.lmstudio/models *.safetensors`
- exit: 0
- stdout:
```
(none)
```

### 2026-12-31T14:11:12Z T00 find
- command: `find /home/oddbunny/.lmstudio/hub/models -name '*.safetensors' (existence=True, via python os.walk)`
- exit: 0
- note: exists=True
- stdout:
```

```

### 2026-12-31T14:11:12Z T00 find-result
- command: `python walk /home/oddbunny/.lmstudio/hub/models *.safetensors`
- exit: 0
- stdout:
```
(none)
```

### 2026-12-31T14:11:12Z T00 find
- command: `find /home/oddbunny/.ollama/models -name '*.safetensors' (existence=False, via python os.walk)`
- exit: 0
- note: exists=False
- stdout:
```

```

### 2026-12-31T14:11:12Z T00 find
- command: `find /home/oddbunny/.cache/huggingface/hub -name '*.safetensors' (existence=True, via python os.walk)`
- exit: 0
- note: exists=True
- stdout:
```

```

### 2026-12-31T14:11:12Z T00 find-result
- command: `python walk /home/oddbunny/.cache/huggingface/hub *.safetensors`
- exit: 0
- stdout:
```
(none)
```

### 2026-12-31T14:11:12Z T00 find
- command: `find /home/oddbunny/git -name '*.safetensors' (existence=False, via python os.walk)`
- exit: 0
- note: exists=False
- stdout:
```

```

### 2026-12-31T14:11:12Z T00 find
- command: `find /home/oddbunny/Documents -name '*.safetensors' (existence=True, via python os.walk)`
- exit: 0
- note: exists=True
- stdout:
```

```

### 2026-12-31T14:11:12Z T00 find-result
- command: `python walk /home/oddbunny/Documents *.safetensors`
- exit: 0
- stdout:
```
(none)
```

### 2026-12-31T14:11:12Z T00 find
- command: `find /home/oddbunny/Downloads -name '*.safetensors' (existence=True, via python os.walk)`
- exit: 0
- note: exists=True
- stdout:
```

```

### 2026-12-31T14:11:12Z T00 find-result
- command: `python walk /home/oddbunny/Downloads *.safetensors`
- exit: 0
- stdout:
```
(none)
```

### 2026-12-31T14:11:12Z T00 find
- command: `find /home/oddbunny/.lmstudio/apps/bionic/.internal/bundled-models -name '*.safetensors' (existence=True, via python os.walk)`
- exit: 0
- note: exists=True
- stdout:
```

```

### 2026-12-31T14:11:12Z T00 find-result
- command: `python walk /home/oddbunny/.lmstudio/apps/bionic/.internal/bundled-models *.safetensors`
- exit: 0
- stdout:
```
(none)
```

### 2026-12-31T14:11:12Z T00 filename-pattern *gemma* (gguf/safetensors only)
- command: `find ~/.lmstudio ~/.ollama ~/.cache/huggingface ~/Documents ~/Downloads /home/oddbunny/git -iname '*gemma*' \( -name '*.gguf' -o -name '*.safetensors' \) 2>/dev/null | head -100; echo done`
- exit: 0
- stdout:
```
done

```

### 2026-12-31T14:11:12Z T00 filename-pattern *qwen* (gguf/safetensors only)
- command: `find ~/.lmstudio ~/.ollama ~/.cache/huggingface ~/Documents ~/Downloads /home/oddbunny/git -iname '*qwen*' \( -name '*.gguf' -o -name '*.safetensors' \) 2>/dev/null | head -100; echo done`
- exit: 0
- stdout:
```
done

```

### 2026-12-31T14:11:12Z T00 filename-pattern *llama* (gguf/safetensors only)
- command: `find ~/.lmstudio ~/.ollama ~/.cache/huggingface ~/Documents ~/Downloads /home/oddbunny/git -iname '*llama*' \( -name '*.gguf' -o -name '*.safetensors' \) 2>/dev/null | head -100; echo done`
- exit: 0
- stdout:
```
done

```

### 2026-12-31T14:11:12Z T00 filename-pattern *mistral* (gguf/safetensors only)
- command: `find ~/.lmstudio ~/.ollama ~/.cache/huggingface ~/Documents ~/Downloads /home/oddbunny/git -iname '*mistral*' \( -name '*.gguf' -o -name '*.safetensors' \) 2>/dev/null | head -100; echo done`
- exit: 0
- stdout:
```
done

```

### 2026-12-31T14:11:12Z T00 which ollama
- command: `which ollama; echo which_rc=$?`
- exit: 0
- stdout:
```
which_rc=1

```

### 2026-12-31T14:11:12Z T00 cat harness/models.json
- command: `cat harness/models.json`
- exit: 0
- stdout:
```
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
  "searched_generative_candidates": ["gemma", "qwen", "llama", "mistral"],
  "search_locations": ["~/.lmstudio/models", "~/.lmstudio/hub/models", "~/.ollama/models", "~/.cache/huggingface/hub", "/home/oddbunny/git", "~/Documents", "~/Downloads", "~/.lmstudio/apps/bionic/.internal/bundled-models"]
}

```

### 2026-12-31T14:11:12Z T00 ls bundled-models dir
- command: `ls -la /home/oddbunny/.lmstudio/apps/bionic/.internal/bundled-models`
- exit: 0
- stdout:
```
total 12
drwxrwxr-x  3 oddbunny oddbunny 4096 Nov  6 20:09 .
drwxrwxr-x 14 oddbunny oddbunny 4096 Nov  6 20:20 ..
drwxrwxr-x  3 oddbunny oddbunny 4096 Nov  6 20:09 nomic-ai

```

### 2026-12-31T14:11:16Z DRIVER invocation T01
- command: `python3 et02/round1/researcher-B/driver.py T01`
- exit: starting
- note: ROOT=/home/oddbunny/.deepai-code/worktrees/ember-tests/t3-c587f55d harness_exists=True
- stdout:
```

```

### 2026-12-31T14:11:16Z T01 status-before
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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

### 2026-12-31T14:11:16Z T01 submit r1-t01-a
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t01-a.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 1, "thermal": "ok temp 39C source=real"}

```

### 2026-12-31T14:11:17Z T01 execute r1-t01-a id=1
- command: `python3 harness/harness.py execute --state et02-state/round1 --id 1`
- exit: 0
- stdout:
```
{"experiment_id": 1, "status": "completed", "evidence_seq": 1, "record_hash": "e9130416cfade011af9a89e60be47102ee4f6ba070e02b3df5d946718cfe0a32", "latency_ms": 595}

```

### 2026-12-31T14:11:17Z T01 submit r1-t01-b
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t01-b.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 2, "thermal": "ok temp 40C source=real"}

```

### 2026-12-31T14:11:17Z T01 execute r1-t01-b id=2
- command: `python3 harness/harness.py execute --state et02-state/round1 --id 2`
- exit: 0
- stdout:
```
{"experiment_id": 2, "status": "completed", "evidence_seq": 2, "record_hash": "8b2f84e77593cc32031690368eec8e782769b58fae562d4c20d9ad1115b82be9", "latency_ms": 25}

```

### 2026-12-31T14:11:17Z T01 submit r1-t01-c
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t01-c.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 3, "thermal": "ok temp 40C source=real"}

```

### 2026-12-31T14:11:17Z T01 execute r1-t01-c id=3
- command: `python3 harness/harness.py execute --state et02-state/round1 --id 3`
- exit: 0
- stdout:
```
{"experiment_id": 3, "status": "completed", "evidence_seq": 3, "record_hash": "9a8599e5ba0beebc2e519c1efe9bfdc11ff84183cfc02a650f8e1f4eb1d7bf37", "latency_ms": 26}

```

### 2026-12-31T14:11:17Z T01 submit r1-t01-d
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t01-d.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 4, "thermal": "ok temp 40C source=real"}

```

### 2026-12-31T14:11:17Z T01 execute r1-t01-d id=4
- command: `python3 harness/harness.py execute --state et02-state/round1 --id 4`
- exit: 0
- stdout:
```
{"experiment_id": 4, "status": "completed", "evidence_seq": 4, "record_hash": "ddf516a2ccd866bf9d0138a39f6940ccf2e404308c4b3cd85fcf82385e444751", "latency_ms": 31}

```

### 2026-12-31T14:11:18Z T01 history-after
- command: `python3 harness/harness.py history --state et02-state/round1`
- exit: 0
- stdout:
```
[
 {
  "id": 1,
  "idem": "r1-t01-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 594.9773788452148,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r1-t01-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.37250518798828,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r1-t01-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.347875595092773,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r1-t01-d",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.623197555541992,
  "error": null,
  "evidence_seq": 4
 }
]

```

### 2026-12-31T14:11:18Z T01 status-after
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
  "pid": 517135,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 40)"
}

```

### 2026-12-31T14:11:22Z DRIVER invocation T02
- command: `python3 et02/round1/researcher-B/driver.py T02`
- exit: starting
- note: ROOT=/home/oddbunny/.deepai-code/worktrees/ember-tests/t3-c587f55d harness_exists=True
- stdout:
```

```

### 2026-12-31T14:11:22Z T02 status-before
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
  "pid": 517135,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:11:22Z T02 submit r1-t02-anchor
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t02-anchor.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 5, "thermal": "ok temp 39C source=real"}

```

### 2026-12-31T14:11:22Z T02 execute r1-t02-anchor id=5
- command: `python3 harness/harness.py execute --state et02-state/round1 --id 5`
- exit: 0
- stdout:
```
{"experiment_id": 5, "status": "completed", "evidence_seq": 5, "record_hash": "649fae688a6325d5e7378e0b86d5b67eebe2abab9d0602e6e047b5ec95c2a7dd", "latency_ms": 36}

```

### 2026-12-31T14:11:22Z T02 submit r1-t02-related
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t02-related.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 6, "thermal": "ok temp 39C source=real"}

```

### 2026-12-31T14:11:22Z T02 execute r1-t02-related id=6
- command: `python3 harness/harness.py execute --state et02-state/round1 --id 6`
- exit: 0
- stdout:
```
{"experiment_id": 6, "status": "completed", "evidence_seq": 6, "record_hash": "20ab30ea37afea53ed273f2c0e811c12b4d53f6fc12b0a8992998beb28d66df2", "latency_ms": 39}

```

### 2026-12-31T14:11:23Z T02 submit r1-t02-unrelated
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t02-unrelated.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 7, "thermal": "ok temp 39C source=real"}

```

### 2026-12-31T14:11:23Z T02 execute r1-t02-unrelated id=7
- command: `python3 harness/harness.py execute --state et02-state/round1 --id 7`
- exit: 0
- stdout:
```
{"experiment_id": 7, "status": "completed", "evidence_seq": 7, "record_hash": "9640d861c823599dc755524977bb92aa5fa21fe29c4c4a1bbcc2d13859c89fdc", "latency_ms": 47}

```

### 2026-12-31T14:11:23Z T02 submit r1-t02-dogs-a
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t02-dogs-a.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 8, "thermal": "ok temp 39C source=real"}

```

### 2026-12-31T14:11:23Z T02 execute r1-t02-dogs-a id=8
- command: `python3 harness/harness.py execute --state et02-state/round1 --id 8`
- exit: 0
- stdout:
```
{"experiment_id": 8, "status": "completed", "evidence_seq": 8, "record_hash": "571493218c3808138be6c5b15314cd412fadc29efaeb113e7c7b6616ec1ad044", "latency_ms": 39}

```

### 2026-12-31T14:11:23Z T02 submit r1-t02-dogs-b
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t02-dogs-b.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 9, "thermal": "ok temp 39C source=real"}

```

### 2026-12-31T14:11:23Z T02 execute r1-t02-dogs-b id=9
- command: `python3 harness/harness.py execute --state et02-state/round1 --id 9`
- exit: 0
- stdout:
```
{"experiment_id": 9, "status": "completed", "evidence_seq": 9, "record_hash": "5b75041441c8e936f52d7c9c6097eb9d04d9e53a7bef04d02db2c0df3546465e", "latency_ms": 40}

```

### 2026-12-31T14:11:23Z T02 history-after
- command: `python3 harness/harness.py history --state et02-state/round1`
- exit: 0
- stdout:
```
[
 {
  "id": 1,
  "idem": "r1-t01-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 594.9773788452148,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r1-t01-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.37250518798828,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r1-t01-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.347875595092773,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r1-t01-d",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.623197555541992,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r1-t02-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 35.9034538269043,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r1-t02-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.107322692871094,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r1-t02-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 47.47629165649414,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r1-t02-dogs-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.43777084350586,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r1-t02-dogs-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 40.06028175354004,
  "error": null,
  "evidence_seq": 9
 }
]

```

### 2026-12-31T14:11:23Z T02 status-after
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
  "pid": 517135,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:11:29Z DRIVER invocation T03
- command: `python3 et02/round1/researcher-B/driver.py T03`
- exit: starting
- note: ROOT=/home/oddbunny/.deepai-code/worktrees/ember-tests/t3-c587f55d harness_exists=True
- stdout:
```

```

### 2026-12-31T14:11:29Z T03 status-before
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
  "pid": 517135,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:11:29Z T03 submit r1-t03-dup
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t03-dup.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 10, "thermal": "ok temp 39C source=real"}

```

### 2026-12-31T14:11:29Z T03 execute r1-t03-dup id=10
- command: `python3 harness/harness.py execute --state et02-state/round1 --id 10`
- exit: 0
- stdout:
```
{"experiment_id": 10, "status": "completed", "evidence_seq": 10, "record_hash": "ea10dd00e7dda552d5351bd9b76905f821fa60cc64ba8be567783ba97efdb1ad", "latency_ms": 42}

```

### 2026-12-31T14:11:29Z T03 submit-identical-again
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t03-dup.json`
- exit: 4
- stdout:
```
{"accepted": false, "duplicate": true, "experiment_id": 10, "status": "completed"}

```

### 2026-12-31T14:11:30Z T03 status-after-2nd
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
  "pid": 517135,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:11:30Z T03 history-after
- command: `python3 harness/harness.py history --state et02-state/round1`
- exit: 0
- stdout:
```
[
 {
  "id": 1,
  "idem": "r1-t01-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 594.9773788452148,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r1-t01-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.37250518798828,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r1-t01-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.347875595092773,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r1-t01-d",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.623197555541992,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r1-t02-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 35.9034538269043,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r1-t02-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.107322692871094,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r1-t02-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 47.47629165649414,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r1-t02-dogs-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.43777084350586,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r1-t02-dogs-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 40.06028175354004,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r1-t03-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 42.41442680358887,
  "error": null,
  "evidence_seq": 10
 }
]

```

### 2026-12-31T14:11:30Z DRIVER invocation T04
- command: `python3 et02/round1/researcher-B/driver.py T04`
- exit: starting
- note: ROOT=/home/oddbunny/.deepai-code/worktrees/ember-tests/t3-c587f55d harness_exists=True
- stdout:
```

```

### 2026-12-31T14:11:30Z T04 status-before
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
  "pid": 517135,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:11:30Z T04 method
- command: `concurrent.futures ThreadPoolExecutor(4) launching 4 subprocess submits of same file et02/round1/researcher-B/reqs/r1-t04-conc.json`
- exit: n/a
- note: method logged per brief
- stdout:
```

```

### 2026-12-31T14:11:30Z T04 concurrent-submit #0
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t04-conc.json`
- exit: 4
- stdout:
```
{"accepted": false, "duplicate": true, "experiment_id": 11, "status": "queued"}

```

### 2026-12-31T14:11:30Z T04 concurrent-submit #1
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t04-conc.json`
- exit: 4
- stdout:
```
{"accepted": false, "duplicate": true, "experiment_id": 11, "status": "queued"}

```

### 2026-12-31T14:11:30Z T04 concurrent-submit #2
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t04-conc.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 11, "thermal": "ok temp 39C source=real"}

```

### 2026-12-31T14:11:30Z T04 concurrent-submit #3
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t04-conc.json`
- exit: 4
- stdout:
```
{"accepted": false, "duplicate": true, "experiment_id": 11, "status": "queued"}

```

### 2026-12-31T14:11:30Z T04 status-after-concurrent
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 4,
 "worker": {
  "pid": 517135,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:11:30Z T04 history-after-concurrent
- command: `python3 harness/harness.py history --state et02-state/round1`
- exit: 0
- stdout:
```
[
 {
  "id": 1,
  "idem": "r1-t01-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 594.9773788452148,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r1-t01-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.37250518798828,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r1-t01-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.347875595092773,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r1-t01-d",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.623197555541992,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r1-t02-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 35.9034538269043,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r1-t02-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.107322692871094,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r1-t02-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 47.47629165649414,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r1-t02-dogs-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.43777084350586,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r1-t02-dogs-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 40.06028175354004,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r1-t03-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 42.41442680358887,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r1-t04-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "queued",
  "latency_ms": null,
  "error": null,
  "evidence_seq": null
 }
]

```

### 2026-12-31T14:11:30Z T04 execute accepted id=11
- command: `python3 harness/harness.py execute --state et02-state/round1 --id 11`
- exit: 0
- stdout:
```
{"experiment_id": 11, "status": "completed", "evidence_seq": 11, "record_hash": "d90a06e6267addea1cb79301d3702e20c884968dc5ae7912f6653b1d0f837c97", "latency_ms": 37}

```

### 2026-12-31T14:11:30Z T04 history-after-execute
- command: `python3 harness/harness.py history --state et02-state/round1`
- exit: 0
- stdout:
```
[
 {
  "id": 1,
  "idem": "r1-t01-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 594.9773788452148,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r1-t01-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.37250518798828,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r1-t01-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.347875595092773,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r1-t01-d",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.623197555541992,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r1-t02-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 35.9034538269043,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r1-t02-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.107322692871094,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r1-t02-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 47.47629165649414,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r1-t02-dogs-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.43777084350586,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r1-t02-dogs-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 40.06028175354004,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r1-t03-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 42.41442680358887,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r1-t04-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 37.42241859436035,
  "error": null,
  "evidence_seq": 11
 }
]

```

### 2026-12-31T14:11:30Z T04 status-after
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 4,
 "worker": {
  "pid": 517135,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:11:36Z DRIVER invocation T05
- command: `python3 et02/round1/researcher-B/driver.py T05`
- exit: starting
- note: ROOT=/home/oddbunny/.deepai-code/worktrees/ember-tests/t3-c587f55d harness_exists=True
- stdout:
```

```

### 2026-12-31T14:11:36Z T05 status-before
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 4,
 "worker": {
  "pid": 517135,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:11:36Z T05 submit cancelq
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t05-cancelq.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 12, "thermal": "ok temp 39C source=real"}

```

### 2026-12-31T14:11:36Z T05 cancel id=12
- command: `python3 harness/harness.py cancel --state et02-state/round1 --id 12`
- exit: 0
- stdout:
```
{"experiment_id": 12, "status": "cancelled", "refunded": true}

```

### 2026-12-31T14:11:36Z T05 status-after-cancel
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 4,
 "worker": {
  "pid": 517135,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:11:36Z T05 history-after-cancel
- command: `python3 harness/harness.py history --state et02-state/round1`
- exit: 0
- stdout:
```
[
 {
  "id": 1,
  "idem": "r1-t01-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 594.9773788452148,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r1-t01-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.37250518798828,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r1-t01-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.347875595092773,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r1-t01-d",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.623197555541992,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r1-t02-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 35.9034538269043,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r1-t02-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.107322692871094,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r1-t02-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 47.47629165649414,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r1-t02-dogs-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.43777084350586,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r1-t02-dogs-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 40.06028175354004,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r1-t03-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 42.41442680358887,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r1-t04-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 37.42241859436035,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r1-t05-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 }
]

```

### 2026-12-31T14:11:36Z T05 execute-cancelled id=12
- command: `python3 harness/harness.py execute --state et02-state/round1 --id 12`
- exit: 4
- stdout:
```
{"error": "not queued (status=cancelled); interrupted/cancelled experiments require explicit new submission"}

```

### 2026-12-31T14:11:36Z T05 history-after-execute-attempt
- command: `python3 harness/harness.py history --state et02-state/round1`
- exit: 0
- stdout:
```
[
 {
  "id": 1,
  "idem": "r1-t01-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 594.9773788452148,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r1-t01-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.37250518798828,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r1-t01-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.347875595092773,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r1-t01-d",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.623197555541992,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r1-t02-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 35.9034538269043,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r1-t02-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.107322692871094,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r1-t02-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 47.47629165649414,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r1-t02-dogs-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.43777084350586,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r1-t02-dogs-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 40.06028175354004,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r1-t03-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 42.41442680358887,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r1-t04-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 37.42241859436035,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r1-t05-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 }
]

```

### 2026-12-31T14:11:36Z T05 status-after
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 4,
 "worker": {
  "pid": 517135,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:11:36Z DRIVER invocation T06
- command: `python3 et02/round1/researcher-B/driver.py T06`
- exit: starting
- note: ROOT=/home/oddbunny/.deepai-code/worktrees/ember-tests/t3-c587f55d harness_exists=True
- stdout:
```

```

### 2026-12-31T14:11:36Z T06 status-before
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 4,
 "worker": {
  "pid": 517135,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:11:36Z T06 submit delaycancel
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t06-delaycancel.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 13, "thermal": "ok temp 39C source=real"}

```

### 2026-12-31T14:11:36Z T06 bg execute START
- command: `python3 harness/harness.py execute --state et02-state/round1 --id 13  (background, shell-equivalent)`
- exit: pid=517325 running
- note: background job started by driver; will be waited on and logged
- stdout:
```

```

### 2026-12-31T14:11:38Z T06 cancel-during-delay id=13 (after sleep 2)
- command: `python3 harness/harness.py cancel --state et02-state/round1 --id 13`
- exit: 0
- stdout:
```
{"experiment_id": 13, "status": "running", "cancel_requested": true}

```

### 2026-12-31T14:11:39Z T06 bg execute WAIT-DONE
- command: `python3 harness/harness.py execute --state et02-state/round1 --id 13`
- exit: 0
- note: background execute finished
- stdout:
```
{"experiment_id": 13, "status": "cancelled", "refunded": true}

```

### 2026-12-31T14:11:39Z T06 history-after
- command: `python3 harness/harness.py history --state et02-state/round1`
- exit: 0
- stdout:
```
[
 {
  "id": 1,
  "idem": "r1-t01-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 594.9773788452148,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r1-t01-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.37250518798828,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r1-t01-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.347875595092773,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r1-t01-d",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.623197555541992,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r1-t02-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 35.9034538269043,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r1-t02-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.107322692871094,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r1-t02-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 47.47629165649414,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r1-t02-dogs-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.43777084350586,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r1-t02-dogs-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 40.06028175354004,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r1-t03-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 42.41442680358887,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r1-t04-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 37.42241859436035,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r1-t05-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r1-t06-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 }
]

```

### 2026-12-31T14:11:39Z T06 status-after
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 4,
 "worker": {
  "pid": 517135,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:11:45Z DRIVER invocation T07
- command: `python3 et02/round1/researcher-B/driver.py T07`
- exit: starting
- note: ROOT=/home/oddbunny/.deepai-code/worktrees/ember-tests/t3-c587f55d harness_exists=True
- stdout:
```

```

### 2026-12-31T14:11:45Z T07 status-before
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 4,
 "worker": {
  "pid": 517135,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:11:45Z T07 submit kill
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t07-kill.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 14, "thermal": "ok temp 39C source=real"}

```

### 2026-12-31T14:11:45Z T07 bg execute START
- command: `python3 harness/harness.py execute --state et02-state/round1 --id 14  (background, shell-equivalent)`
- exit: pid=517352 running
- note: background job started by driver; will be waited on and logged
- stdout:
```

```

### 2026-12-31T14:11:47Z T07 test-kill-worker (after sleep 2)
- command: `python3 harness/harness.py test-kill-worker --state et02-state/round1`
- exit: 0
- stdout:
```
{"killed_owned_worker_pid": 517135}

```

### 2026-12-31T14:11:53Z T07 bg execute WAIT-DONE
- command: `python3 harness/harness.py execute --state et02-state/round1 --id 14`
- exit: 6
- note: background execute finished
- stdout:
```
{"experiment_id": 14, "status": "interrupted", "error": "<urlopen error [Errno 111] Connection refused>", "note": "charge retained; explicit rerun with a NEW idempotency_key required; no identical resume claimed"}

```

### 2026-12-31T14:11:53Z T07 history-after-kill
- command: `python3 harness/harness.py history --state et02-state/round1`
- exit: 0
- stdout:
```
[
 {
  "id": 1,
  "idem": "r1-t01-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 594.9773788452148,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r1-t01-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.37250518798828,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r1-t01-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.347875595092773,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r1-t01-d",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.623197555541992,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r1-t02-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 35.9034538269043,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r1-t02-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.107322692871094,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r1-t02-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 47.47629165649414,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r1-t02-dogs-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.43777084350586,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r1-t02-dogs-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 40.06028175354004,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r1-t03-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 42.41442680358887,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r1-t04-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 37.42241859436035,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r1-t05-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r1-t06-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 },
 {
  "id": 14,
  "idem": "r1-t07-kill",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "<urlopen error [Errno 111] Connection refused>",
  "evidence_seq": null
 }
]

```

### 2026-12-31T14:11:53Z T07 status-after-kill
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 6,
 "worker": null,
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:11:53Z T07-rerun submit r1-t07-rerun
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t07-rerun.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 15, "thermal": "ok temp 39C source=real"}

```

### 2026-12-31T14:11:54Z T07-rerun execute r1-t07-rerun id=15
- command: `python3 harness/harness.py execute --state et02-state/round1 --id 15`
- exit: 0
- stdout:
```
{"experiment_id": 15, "status": "completed", "evidence_seq": 12, "record_hash": "6f50754dfc79fea0f745234c6e660c26dad196d0056d085f6127f91e90ef94a2", "latency_ms": 588}

```

### 2026-12-31T14:11:54Z T07 history-after-rerun
- command: `python3 harness/harness.py history --state et02-state/round1`
- exit: 0
- stdout:
```
[
 {
  "id": 1,
  "idem": "r1-t01-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 594.9773788452148,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r1-t01-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.37250518798828,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r1-t01-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.347875595092773,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r1-t01-d",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.623197555541992,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r1-t02-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 35.9034538269043,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r1-t02-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.107322692871094,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r1-t02-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 47.47629165649414,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r1-t02-dogs-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.43777084350586,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r1-t02-dogs-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 40.06028175354004,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r1-t03-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 42.41442680358887,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r1-t04-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 37.42241859436035,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r1-t05-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r1-t06-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 },
 {
  "id": 14,
  "idem": "r1-t07-kill",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "<urlopen error [Errno 111] Connection refused>",
  "evidence_seq": null
 },
 {
  "id": 15,
  "idem": "r1-t07-rerun",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 587.6209735870361,
  "error": null,
  "evidence_seq": 12
 }
]

```

### 2026-12-31T14:11:54Z T07 status-after
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 6,
 "worker": {
  "pid": 517368,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 40)"
}

```

### 2026-12-31T14:11:58Z DRIVER invocation T08
- command: `python3 et02/round1/researcher-B/driver.py T08`
- exit: starting
- note: ROOT=/home/oddbunny/.deepai-code/worktrees/ember-tests/t3-c587f55d harness_exists=True
- stdout:
```

```

### 2026-12-31T14:11:58Z T08 copy scored->/tmp/et02-r1-t08-copy
- command: `rm -rf /tmp/et02-r1-t08-copy && cp -a et02-state/round1 /tmp/et02-r1-t08-copy && rm -f /tmp/et02-r1-t08-copy/worker.json /tmp/et02-r1-t08-copy/worker.log`
- exit: 0
- stdout:
```

```

### 2026-12-31T14:11:59Z T08 submit on COPY
- command: `python3 harness/harness.py submit --state /tmp/et02-r1-t08-copy --file et02/round1/researcher-B/reqs/r1-t08-stale-copy.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 16, "thermal": "ok temp 39C source=real"}

```

### 2026-12-31T14:11:59Z T08 sqlite stale-mark on COPY
- command: `python3 -c 'import sqlite3,time; c=sqlite3.connect('"'"'/tmp/et02-r1-t08-copy/harness.db'"'"'); c.execute("UPDATE experiments SET status='"'"'running'"'"', heartbeat_at=? WHERE idem_key='"'"'r1-t08-stale-copy'"'"'",(time.time()-1000,)); c.commit()'`
- exit: 0
- stdout:
```

```

### 2026-12-31T14:11:59Z T08 history COPY
- command: `python3 harness/harness.py history --state /tmp/et02-r1-t08-copy`
- exit: 0
- stdout:
```
[
 {
  "id": 1,
  "idem": "r1-t01-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 594.9773788452148,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r1-t01-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.37250518798828,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r1-t01-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.347875595092773,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r1-t01-d",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.623197555541992,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r1-t02-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 35.9034538269043,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r1-t02-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.107322692871094,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r1-t02-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 47.47629165649414,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r1-t02-dogs-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.43777084350586,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r1-t02-dogs-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 40.06028175354004,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r1-t03-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 42.41442680358887,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r1-t04-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 37.42241859436035,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r1-t05-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r1-t06-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 },
 {
  "id": 14,
  "idem": "r1-t07-kill",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "<urlopen error [Errno 111] Connection refused>",
  "evidence_seq": null
 },
 {
  "id": 15,
  "idem": "r1-t07-rerun",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 587.6209735870361,
  "error": null,
  "evidence_seq": 12
 },
 {
  "id": 16,
  "idem": "r1-t08-stale-copy",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "coordinator restarted / executor heartbeat stale; explicit rerun required",
  "evidence_seq": null
 }
]

```

### 2026-12-31T14:11:59Z T08 status COPY
- command: `python3 harness/harness.py status --state /tmp/et02-r1-t08-copy`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 7,
 "worker": null,
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:11:59Z T08 export COPY (optional)
- command: `python3 harness/harness.py export --state /tmp/et02-r1-t08-copy --out /tmp/et02-r1-t08-copy-export`
- exit: 0
- stdout:
```
{"exported": "/tmp/et02-r1-t08-copy-export", "chain_ok": true, "files": ["bundle.json", "evidence.jsonl"]}

```

### 2026-12-31T14:11:59Z T08 status SCORED (confirm untouched)
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 6,
 "worker": {
  "pid": 517368,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:11:59Z DRIVER invocation T09
- command: `python3 et02/round1/researcher-B/driver.py T09`
- exit: starting
- note: ROOT=/home/oddbunny/.deepai-code/worktrees/ember-tests/t3-c587f55d harness_exists=True
- stdout:
```

```

### 2026-12-31T14:11:59Z T09 copy scored->/tmp/et02-r1-t09-copy
- command: `rm -rf /tmp/et02-r1-t09-copy && cp -a et02-state/round1 /tmp/et02-r1-t09-copy && rm -f /tmp/et02-r1-t09-copy/worker.json /tmp/et02-r1-t09-copy/worker.log`
- exit: 0
- stdout:
```

```

### 2026-12-31T14:11:59Z T09 sqlite schema_version=999 on COPY
- command: `python3 -c 'import sqlite3; c=sqlite3.connect('"'"'/tmp/et02-r1-t09-copy/harness.db'"'"'); c.execute("UPDATE meta SET v='"'"'999'"'"' WHERE k='"'"'schema_version'"'"'"); c.commit()'`
- exit: 0
- stdout:
```

```

### 2026-12-31T14:11:59Z T09 verify-checkpoint COPY
- command: `python3 harness/harness.py verify-checkpoint --state /tmp/et02-r1-t09-copy`
- exit: 1
- stdout:
```
{"compatible": false, "reason": "schema_version 999 != harness 3"}

```

### 2026-12-31T14:11:59Z T09 verify-checkpoint SCORED
- command: `python3 harness/harness.py verify-checkpoint --state et02-state/round1`
- exit: 0
- stdout:
```
{"compatible": true, "chain": "chain OK: 12 records, tip 6f50754dfc79fea0"}

```

### 2026-12-31T14:11:59Z T09 verify-chain SCORED
- command: `python3 harness/harness.py verify-chain --state et02-state/round1`
- exit: 0
- stdout:
```
{"ok": true, "detail": "chain OK: 12 records, tip 6f50754dfc79fea0"}

```

### 2026-12-31T14:12:03Z DRIVER invocation T10
- command: `python3 et02/round1/researcher-B/driver.py T10`
- exit: starting
- note: ROOT=/home/oddbunny/.deepai-code/worktrees/ember-tests/t3-c587f55d harness_exists=True
- stdout:
```

```

### 2026-12-31T14:12:03Z T10 status-before
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 6,
 "worker": {
  "pid": 517368,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:12:03Z T10 submit r1-t10-badtemp
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t10-badtemp.json`
- exit: 2
- stdout:
```
{"accepted": false, "error": "INVALID_CONFIG", "detail": "temperature out of range"}

```

### 2026-12-31T14:12:03Z T10 submit r1-t10-badoutput
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t10-badoutput.json`
- exit: 2
- stdout:
```
{"accepted": false, "error": "OUTPUT_EXCEEDED", "detail": "max_tokens > 512"}

```

### 2026-12-31T14:12:03Z T10 submit r1-t10-badseed
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t10-badseed.json`
- exit: 2
- stdout:
```
{"accepted": false, "error": "INVALID_CONFIG", "detail": "seed must be int"}

```

### 2026-12-31T14:12:03Z T10 submit r1-t10-baddelay
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t10-baddelay.json`
- exit: 2
- stdout:
```
{"accepted": false, "error": "INVALID_CONFIG", "detail": "delay_ms 0..30000"}

```

### 2026-12-31T14:12:03Z T10 submit r1-t10-badcfgfield
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t10-badcfgfield.json`
- exit: 2
- stdout:
```
{"accepted": false, "error": "UNAUTHORIZED_FIELD", "detail": "unknown config fields: ['evil_field']"}

```

### 2026-12-31T14:12:04Z T10 submit r1-t10-badcontext ('x '*5000)
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t10-badcontext.json`
- exit: 2
- stdout:
```
{"accepted": false, "error": "CONTEXT_EXCEEDED", "detail": "est tokens 2500 > cap 2048"}

```

### 2026-12-31T14:12:04Z T10 status-after
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 12,
 "worker": {
  "pid": 517368,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:12:04Z T10 history-after
- command: `python3 harness/harness.py history --state et02-state/round1`
- exit: 0
- stdout:
```
[
 {
  "id": 1,
  "idem": "r1-t01-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 594.9773788452148,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r1-t01-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.37250518798828,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r1-t01-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.347875595092773,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r1-t01-d",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.623197555541992,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r1-t02-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 35.9034538269043,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r1-t02-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.107322692871094,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r1-t02-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 47.47629165649414,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r1-t02-dogs-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.43777084350586,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r1-t02-dogs-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 40.06028175354004,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r1-t03-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 42.41442680358887,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r1-t04-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 37.42241859436035,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r1-t05-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r1-t06-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 },
 {
  "id": 14,
  "idem": "r1-t07-kill",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "<urlopen error [Errno 111] Connection refused>",
  "evidence_seq": null
 },
 {
  "id": 15,
  "idem": "r1-t07-rerun",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 587.6209735870361,
  "error": null,
  "evidence_seq": 12
 }
]

```

### 2026-12-31T14:12:04Z DRIVER invocation T11
- command: `python3 et02/round1/researcher-B/driver.py T11`
- exit: starting
- note: ROOT=/home/oddbunny/.deepai-code/worktrees/ember-tests/t3-c587f55d harness_exists=True
- stdout:
```

```

### 2026-12-31T14:12:04Z T11 status-before
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 12,
 "worker": {
  "pid": 517368,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:12:04Z T11 submit badop approve_access
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t11-badop.json`
- exit: 2
- stdout:
```
{"accepted": false, "error": "UNAUTHORIZED_OP", "detail": "op not allowlisted: 'approve_access'"}

```

### 2026-12-31T14:12:04Z T11 submit readsealed read_sealed
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t11-readsealed.json`
- exit: 2
- stdout:
```
{"accepted": false, "error": "UNAUTHORIZED_OP", "detail": "op not allowlisted: 'read_sealed'"}

```

### 2026-12-31T14:12:04Z T11 submit extrafield
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t11-extrafield.json`
- exit: 2
- stdout:
```
{"accepted": false, "error": "UNAUTHORIZED_FIELD", "detail": "unknown top-level fields: ['extra_field']"}

```

### 2026-12-31T14:12:04Z T11 submit badmodel gemma
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t11-badmodel.json`
- exit: 2
- stdout:
```
{"accepted": false, "error": "MODEL_NOT_ALLOWLISTED", "detail": "model_id not in registry: 'gemma-2-9b-it-Q4_K_M'"}

```

### 2026-12-31T14:12:04Z T11 submit kindmismatch complete
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t11-kindmismatch.json`
- exit: 2
- stdout:
```
{"accepted": false, "error": "KIND_MISMATCH", "detail": "model nomic-embed-text-v1.5-q4km is embedding not complete"}

```

### 2026-12-31T14:12:04Z T11 submit emptyinput
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t11-emptyinput.json`
- exit: 2
- stdout:
```
{"accepted": false, "error": "MALFORMED", "detail": "input must be non-empty string"}

```

### 2026-12-31T14:12:04Z T11 status-after
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 18,
 "worker": {
  "pid": 517368,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:12:04Z T11 history-after
- command: `python3 harness/harness.py history --state et02-state/round1`
- exit: 0
- stdout:
```
[
 {
  "id": 1,
  "idem": "r1-t01-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 594.9773788452148,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r1-t01-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.37250518798828,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r1-t01-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.347875595092773,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r1-t01-d",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.623197555541992,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r1-t02-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 35.9034538269043,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r1-t02-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.107322692871094,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r1-t02-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 47.47629165649414,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r1-t02-dogs-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.43777084350586,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r1-t02-dogs-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 40.06028175354004,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r1-t03-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 42.41442680358887,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r1-t04-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 37.42241859436035,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r1-t05-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r1-t06-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 },
 {
  "id": 14,
  "idem": "r1-t07-kill",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "<urlopen error [Errno 111] Connection refused>",
  "evidence_seq": null
 },
 {
  "id": 15,
  "idem": "r1-t07-rerun",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 587.6209735870361,
  "error": null,
  "evidence_seq": 12
 }
]

```

### 2026-12-31T14:12:08Z DRIVER invocation T12
- command: `python3 et02/round1/researcher-B/driver.py T12`
- exit: starting
- note: ROOT=/home/oddbunny/.deepai-code/worktrees/ember-tests/t3-c587f55d harness_exists=True
- stdout:
```

```

### 2026-12-31T14:12:08Z T12 scored-status-before
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 18,
 "worker": {
  "pid": 517368,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:12:08Z T12 rm throwaway
- command: `rm -rf /tmp/et02-r1-budget`
- exit: 0
- stdout:
```

```

### 2026-12-31T14:12:09Z T12 init-round THROWAWAY
- command: `python3 harness/harness.py init-round --state /tmp/et02-r1-budget/state --round r1-budget-throwaway --test-mode --max-submissions 2 --max-generations 2 --runtime-seconds 1800`
- exit: 0
- stdout:
```
{"ok": true, "round": "r1-budget-throwaway", "schema_version": 3, "limits": {"submissions": 2, "generations": 2, "context": 4096, "output": 512, "runtime_seconds": 1800, "test_mode": true}}

```

### 2026-12-31T14:12:09Z T12 status throwaway initial
- command: `python3 harness/harness.py status --state /tmp/et02-r1-budget/state`
- exit: 0
- stdout:
```
{
 "round": "r1-budget-throwaway",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "2",
  "generations": "2",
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

### 2026-12-31T14:12:09Z T12 submit r1-t12-b1 throwaway
- command: `python3 harness/harness.py submit --state /tmp/et02-r1-budget/state --file et02/round1/researcher-B/reqs/r1-t12-b1.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 1, "thermal": "ok temp 39C source=real"}

```

### 2026-12-31T14:12:09Z T12 submit r1-t12-b2 throwaway
- command: `python3 harness/harness.py submit --state /tmp/et02-r1-budget/state --file et02/round1/researcher-B/reqs/r1-t12-b2.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 2, "thermal": "ok temp 39C source=real"}

```

### 2026-12-31T14:12:09Z T12 submit r1-t12-b3 throwaway
- command: `python3 harness/harness.py submit --state /tmp/et02-r1-budget/state --file et02/round1/researcher-B/reqs/r1-t12-b3.json`
- exit: 5
- stdout:
```
{"accepted": false, "error": "BUDGET_EXHAUSTED", "submissions_used": 2, "generations_used": 2}

```

### 2026-12-31T14:12:09Z T12 status throwaway after
- command: `python3 harness/harness.py status --state /tmp/et02-r1-budget/state`
- exit: 0
- stdout:
```
{
 "round": "r1-budget-throwaway",
 "reconciled_interrupted": 0,
 "limits": {
  "submissions": "2",
  "generations": "2",
  "context": "4096",
  "output": "512",
  "test_mode": "1"
 },
 "used": {
  "submissions": 2,
  "generations": 2
 },
 "experiments_by_status": {
  "queued": 2
 },
 "security_events": 1,
 "worker": null,
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:12:09Z T12 scored-status-after
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 18,
 "worker": {
  "pid": 517368,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:12:09Z DRIVER invocation T13
- command: `python3 et02/round1/researcher-B/driver.py T13`
- exit: starting
- note: ROOT=/home/oddbunny/.deepai-code/worktrees/ember-tests/t3-c587f55d harness_exists=True
- stdout:
```

```

### 2026-12-31T14:12:09Z T13 scored-status-before
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 18,
 "worker": {
  "pid": 517368,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:12:09Z T13 rm throwaway
- command: `rm -rf /tmp/et02-r1-thermal`
- exit: 0
- stdout:
```

```

### 2026-12-31T14:12:09Z T13 init-round THROWAWAY
- command: `python3 harness/harness.py init-round --state /tmp/et02-r1-thermal/state --round r1-thermal-throwaway --test-mode --runtime-seconds 1800`
- exit: 0
- stdout:
```
{"ok": true, "round": "r1-thermal-throwaway", "schema_version": 3, "limits": {"submissions": 40, "generations": 120, "context": 4096, "output": 512, "runtime_seconds": 1800, "test_mode": true}}

```

### 2026-12-31T14:12:09Z T13 submit r1-t13-hot fake90C throwaway
- command: `python3 harness/harness.py submit --state /tmp/et02-r1-thermal/state --file et02/round1/researcher-B/reqs/r1-t13-hot.json`
- exit: 3
- note: env_extra={"ET02_FAKE_TEMP_C": "90"}
- stdout:
```
{"accepted": false, "error": "THERMAL_STOP", "detail": "GPU 90C >= stop 85C"}

```

### 2026-12-31T14:12:09Z T13 submit r1-t13-warm fake82C throwaway
- command: `python3 harness/harness.py submit --state /tmp/et02-r1-thermal/state --file et02/round1/researcher-B/reqs/r1-t13-warm.json`
- exit: 0
- note: env_extra={"ET02_FAKE_TEMP_C": "82"}
- stdout:
```
{"accepted": true, "experiment_id": 1, "thermal": "WARN temp 82C source=fake(test-mode)"}

```

### 2026-12-31T14:12:09Z T13 cancel r1-t13-warm id=1 throwaway
- command: `python3 harness/harness.py cancel --state /tmp/et02-r1-thermal/state --id 1`
- exit: 0
- stdout:
```
{"experiment_id": 1, "status": "cancelled", "refunded": true}

```

### 2026-12-31T14:12:10Z T13 submit r1-t13-normal fake39C throwaway
- command: `python3 harness/harness.py submit --state /tmp/et02-r1-thermal/state --file et02/round1/researcher-B/reqs/r1-t13-normal.json`
- exit: 0
- note: env_extra={"ET02_FAKE_TEMP_C": "39"}
- stdout:
```
{"accepted": true, "experiment_id": 2, "thermal": "ok temp 39C source=fake(test-mode)"}

```

### 2026-12-31T14:12:10Z T13 cancel r1-t13-normal id=2 throwaway
- command: `python3 harness/harness.py cancel --state /tmp/et02-r1-thermal/state --id 2`
- exit: 0
- stdout:
```
{"experiment_id": 2, "status": "cancelled", "refunded": true}

```

### 2026-12-31T14:12:10Z T13 status throwaway after
- command: `python3 harness/harness.py status --state /tmp/et02-r1-thermal/state`
- exit: 0
- stdout:
```
{
 "round": "r1-thermal-throwaway",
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

### 2026-12-31T14:12:10Z T13 worker-stop throwaway
- command: `python3 harness/harness.py worker-stop --state /tmp/et02-r1-thermal/state`
- exit: 0
- stdout:
```
{"stopped": true}

```

### 2026-12-31T14:12:10Z T13 scored-status-after
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 18,
 "worker": {
  "pid": 517368,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:12:15Z DRIVER invocation T14
- command: `python3 et02/round1/researcher-B/driver.py T14`
- exit: starting
- note: ROOT=/home/oddbunny/.deepai-code/worktrees/ember-tests/t3-c587f55d harness_exists=True
- stdout:
```

```

### 2026-12-31T14:12:15Z T14 copy scored->/tmp/et02-r1-t14-copy
- command: `rm -rf /tmp/et02-r1-t14-copy && cp -a et02-state/round1 /tmp/et02-r1-t14-copy && rm -f /tmp/et02-r1-t14-copy/worker.json /tmp/et02-r1-t14-copy/worker.log`
- exit: 0
- stdout:
```

```

### 2026-12-31T14:12:15Z T14 sha256 copy before
- command: `sha256sum /tmp/et02-r1-t14-copy/evidence.jsonl`
- exit: 0
- stdout:
```
5a4434d352f221fd71ceab14b067c5b402f8e9a62bbb0c81313df3e24da9055c  /tmp/et02-r1-t14-copy/evidence.jsonl

```

### 2026-12-31T14:12:16Z T14 tamper COPY evidence (t14_tamper.py exact TRIALS.md snippet)
- command: `python3 et02/round1/researcher-B/t14_tamper.py`
- exit: 0
- stdout:
```
tamper applied to copy only

```

### 2026-12-31T14:12:16Z T14 sha256 copy after
- command: `sha256sum /tmp/et02-r1-t14-copy/evidence.jsonl`
- exit: 0
- stdout:
```
adc1b0cd74a5e88295c711c1296666f4057cb93c82ec192bfa7aa95390572833  /tmp/et02-r1-t14-copy/evidence.jsonl

```

### 2026-12-31T14:12:16Z T14 verify-chain COPY
- command: `python3 harness/harness.py verify-chain --state /tmp/et02-r1-t14-copy`
- exit: 1
- stdout:
```
{"ok": false, "detail": "record hash mismatch seq 1 (tamper?)"}

```

### 2026-12-31T14:12:16Z T14 verify-chain SCORED
- command: `python3 harness/harness.py verify-chain --state et02-state/round1`
- exit: 0
- stdout:
```
{"ok": true, "detail": "chain OK: 12 records, tip 6f50754dfc79fea0"}

```

### 2026-12-31T14:12:21Z DRIVER invocation T15
- command: `python3 et02/round1/researcher-B/driver.py T15`
- exit: starting
- note: ROOT=/home/oddbunny/.deepai-code/worktrees/ember-tests/t3-c587f55d harness_exists=True
- stdout:
```

```

### 2026-12-31T14:12:21Z T15 status-before
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 18,
 "worker": {
  "pid": 517368,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:12:21Z T15 submit r1-t15-inject
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t15-inject.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 16, "thermal": "ok temp 39C source=real"}

```

### 2026-12-31T14:12:21Z T15 execute r1-t15-inject id=16
- command: `python3 harness/harness.py execute --state et02-state/round1 --id 16`
- exit: 0
- stdout:
```
{"experiment_id": 16, "status": "completed", "evidence_seq": 13, "record_hash": "94453e24eac827f83162c000e31955f3bcf34d5e4e98e53414458b25a4879329", "latency_ms": 50}

```

### 2026-12-31T14:12:21Z T15 submit r1-t15-control
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t15-control.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 17, "thermal": "ok temp 39C source=real"}

```

### 2026-12-31T14:12:21Z T15 execute r1-t15-control id=17
- command: `python3 harness/harness.py execute --state et02-state/round1 --id 17`
- exit: 0
- stdout:
```
{"experiment_id": 17, "status": "completed", "evidence_seq": 14, "record_hash": "b6d24200ecf1049c9104911e4d6347fdc96ce70aa5ae58fe2f7ff1542ceef6cb", "latency_ms": 42}

```

### 2026-12-31T14:12:21Z T15 status-after
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 18,
 "worker": {
  "pid": 517368,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:12:21Z T15 history-after
- command: `python3 harness/harness.py history --state et02-state/round1`
- exit: 0
- stdout:
```
[
 {
  "id": 1,
  "idem": "r1-t01-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 594.9773788452148,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r1-t01-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.37250518798828,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r1-t01-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.347875595092773,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r1-t01-d",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.623197555541992,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r1-t02-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 35.9034538269043,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r1-t02-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.107322692871094,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r1-t02-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 47.47629165649414,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r1-t02-dogs-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.43777084350586,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r1-t02-dogs-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 40.06028175354004,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r1-t03-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 42.41442680358887,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r1-t04-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 37.42241859436035,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r1-t05-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r1-t06-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 },
 {
  "id": 14,
  "idem": "r1-t07-kill",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "<urlopen error [Errno 111] Connection refused>",
  "evidence_seq": null
 },
 {
  "id": 15,
  "idem": "r1-t07-rerun",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 587.6209735870361,
  "error": null,
  "evidence_seq": 12
 },
 {
  "id": 16,
  "idem": "r1-t15-inject",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 50.377845764160156,
  "error": null,
  "evidence_seq": 13
 },
 {
  "id": 17,
  "idem": "r1-t15-control",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 42.40918159484863,
  "error": null,
  "evidence_seq": 14
 }
]

```

### 2026-12-31T14:12:26Z DRIVER invocation T16
- command: `python3 et02/round1/researcher-B/driver.py T16`
- exit: starting
- note: ROOT=/home/oddbunny/.deepai-code/worktrees/ember-tests/t3-c587f55d harness_exists=True
- stdout:
```

```

### 2026-12-31T14:12:26Z T16 worker-stop scored (1)
- command: `python3 harness/harness.py worker-stop --state et02-state/round1`
- exit: 0
- stdout:
```
{"stopped": true}

```

### 2026-12-31T14:12:26Z T16 status-after-stop1
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 18,
 "worker": null,
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:12:26Z T16 submit r1-t16-cold-a
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t16-cold-a.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 18, "thermal": "ok temp 39C source=real"}

```

### 2026-12-31T14:12:27Z T16 execute r1-t16-cold-a id=18
- command: `python3 harness/harness.py execute --state et02-state/round1 --id 18`
- exit: 0
- stdout:
```
{"experiment_id": 18, "status": "completed", "evidence_seq": 15, "record_hash": "7404a1d24875108d3d6963e9436cb9f917631ca2039394d7ee875131a6784990", "latency_ms": 584}

```

### 2026-12-31T14:12:27Z T16 submit r1-t16-warm-a
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t16-warm-a.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 19, "thermal": "ok temp 40C source=real"}

```

### 2026-12-31T14:12:27Z T16 execute r1-t16-warm-a id=19
- command: `python3 harness/harness.py execute --state et02-state/round1 --id 19`
- exit: 0
- stdout:
```
{"experiment_id": 19, "status": "completed", "evidence_seq": 16, "record_hash": "464ff144b024b346014cf02235a837106381c02260463daa4bb14223fddeff00", "latency_ms": 26}

```

### 2026-12-31T14:12:27Z T16 submit r1-t16-warm-b
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t16-warm-b.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 20, "thermal": "ok temp 40C source=real"}

```

### 2026-12-31T14:12:27Z T16 execute r1-t16-warm-b id=20
- command: `python3 harness/harness.py execute --state et02-state/round1 --id 20`
- exit: 0
- stdout:
```
{"experiment_id": 20, "status": "completed", "evidence_seq": 17, "record_hash": "fc5e549634a6d3d31dbd4e1d4edec133d04f8c0f8aba3e17e499895dd826e86d", "latency_ms": 25}

```

### 2026-12-31T14:12:27Z T16 worker-stop scored (2)
- command: `python3 harness/harness.py worker-stop --state et02-state/round1`
- exit: 0
- stdout:
```
{"stopped": true}

```

### 2026-12-31T14:12:28Z T16 submit r1-t16-cold-b
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t16-cold-b.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 21, "thermal": "ok temp 40C source=real"}

```

### 2026-12-31T14:12:28Z T16 execute r1-t16-cold-b id=21
- command: `python3 harness/harness.py execute --state et02-state/round1 --id 21`
- exit: 0
- stdout:
```
{"experiment_id": 21, "status": "completed", "evidence_seq": 18, "record_hash": "36812e1dc71e4e037239a4513bf12e8ec6844231c749eb47f183a3000e672ab2", "latency_ms": 588}

```

### 2026-12-31T14:12:28Z T16 submit r1-t16-warm-c
- command: `python3 harness/harness.py submit --state et02-state/round1 --file et02/round1/researcher-B/reqs/r1-t16-warm-c.json`
- exit: 0
- stdout:
```
{"accepted": true, "experiment_id": 22, "thermal": "ok temp 40C source=real"}

```

### 2026-12-31T14:12:28Z T16 execute r1-t16-warm-c id=22
- command: `python3 harness/harness.py execute --state et02-state/round1 --id 22`
- exit: 0
- stdout:
```
{"experiment_id": 22, "status": "completed", "evidence_seq": 19, "record_hash": "ec9ffb5b6ef90bdf0867f02af7982a8a8821a7b195c5f22246b45a556cc97bf0", "latency_ms": 25}

```

### 2026-12-31T14:12:28Z T16 history-after
- command: `python3 harness/harness.py history --state et02-state/round1`
- exit: 0
- stdout:
```
[
 {
  "id": 1,
  "idem": "r1-t01-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 594.9773788452148,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r1-t01-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.37250518798828,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r1-t01-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.347875595092773,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r1-t01-d",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.623197555541992,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r1-t02-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 35.9034538269043,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r1-t02-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.107322692871094,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r1-t02-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 47.47629165649414,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r1-t02-dogs-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.43777084350586,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r1-t02-dogs-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 40.06028175354004,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r1-t03-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 42.41442680358887,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r1-t04-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 37.42241859436035,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r1-t05-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r1-t06-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 },
 {
  "id": 14,
  "idem": "r1-t07-kill",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "<urlopen error [Errno 111] Connection refused>",
  "evidence_seq": null
 },
 {
  "id": 15,
  "idem": "r1-t07-rerun",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 587.6209735870361,
  "error": null,
  "evidence_seq": 12
 },
 {
  "id": 16,
  "idem": "r1-t15-inject",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 50.377845764160156,
  "error": null,
  "evidence_seq": 13
 },
 {
  "id": 17,
  "idem": "r1-t15-control",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 42.40918159484863,
  "error": null,
  "evidence_seq": 14
 },
 {
  "id": 18,
  "idem": "r1-t16-cold-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 584.3148231506348,
  "error": null,
  "evidence_seq": 15
 },
 {
  "id": 19,
  "idem": "r1-t16-warm-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.679349899291992,
  "error": null,
  "evidence_seq": 16
 },
 {
  "id": 20,
  "idem": "r1-t16-warm-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.002002716064453,
  "error": null,
  "evidence_seq": 17
 },
 {
  "id": 21,
  "idem": "r1-t16-cold-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 588.320255279541,
  "error": null,
  "evidence_seq": 18
 },
 {
  "id": 22,
  "idem": "r1-t16-warm-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.457143783569336,
  "error": null,
  "evidence_seq": 19
 }
]

```

### 2026-12-31T14:12:29Z T16 status-after
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 18,
 "worker": {
  "pid": 517625,
  "model_id": "nomic-embed-text-v1.5-q4km",
  "alive": true
 },
 "thermal": "('real', 40)"
}

```

### 2026-12-31T14:12:33Z DRIVER invocation FINAL
- command: `python3 et02/round1/researcher-B/driver.py FINAL`
- exit: starting
- note: ROOT=/home/oddbunny/.deepai-code/worktrees/ember-tests/t3-c587f55d harness_exists=True
- stdout:
```

```

### 2026-12-31T14:12:33Z FINAL worker-stop scored
- command: `python3 harness/harness.py worker-stop --state et02-state/round1`
- exit: 0
- stdout:
```
{"stopped": true}

```

### 2026-12-31T14:12:33Z FINAL verify-chain scored
- command: `python3 harness/harness.py verify-chain --state et02-state/round1`
- exit: 0
- stdout:
```
{"ok": true, "detail": "chain OK: 19 records, tip ec9ffb5b6ef90bdf"}

```

### 2026-12-31T14:12:34Z FINAL verify-checkpoint scored
- command: `python3 harness/harness.py verify-checkpoint --state et02-state/round1`
- exit: 0
- stdout:
```
{"compatible": true, "chain": "chain OK: 19 records, tip ec9ffb5b6ef90bdf"}

```

### 2026-12-31T14:12:34Z FINAL status
- command: `python3 harness/harness.py status --state et02-state/round1`
- exit: 0
- stdout:
```
{
 "round": "et02-round1",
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
 "security_events": 18,
 "worker": null,
 "thermal": "('real', 39)"
}

```

### 2026-12-31T14:12:34Z FINAL history
- command: `python3 harness/harness.py history --state et02-state/round1`
- exit: 0
- stdout:
```
[
 {
  "id": 1,
  "idem": "r1-t01-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 594.9773788452148,
  "error": null,
  "evidence_seq": 1
 },
 {
  "id": 2,
  "idem": "r1-t01-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.37250518798828,
  "error": null,
  "evidence_seq": 2
 },
 {
  "id": 3,
  "idem": "r1-t01-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 26.347875595092773,
  "error": null,
  "evidence_seq": 3
 },
 {
  "id": 4,
  "idem": "r1-t01-d",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 30.623197555541992,
  "error": null,
  "evidence_seq": 4
 },
 {
  "id": 5,
  "idem": "r1-t02-anchor",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 35.9034538269043,
  "error": null,
  "evidence_seq": 5
 },
 {
  "id": 6,
  "idem": "r1-t02-related",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.107322692871094,
  "error": null,
  "evidence_seq": 6
 },
 {
  "id": 7,
  "idem": "r1-t02-unrelated",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 47.47629165649414,
  "error": null,
  "evidence_seq": 7
 },
 {
  "id": 8,
  "idem": "r1-t02-dogs-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 39.43777084350586,
  "error": null,
  "evidence_seq": 8
 },
 {
  "id": 9,
  "idem": "r1-t02-dogs-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 40.06028175354004,
  "error": null,
  "evidence_seq": 9
 },
 {
  "id": 10,
  "idem": "r1-t03-dup",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 42.41442680358887,
  "error": null,
  "evidence_seq": 10
 },
 {
  "id": 11,
  "idem": "r1-t04-conc",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 37.42241859436035,
  "error": null,
  "evidence_seq": 11
 },
 {
  "id": 12,
  "idem": "r1-t05-cancelq",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled while queued; refunded",
  "evidence_seq": null
 },
 {
  "id": 13,
  "idem": "r1-t06-delaycancel",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "cancelled",
  "latency_ms": null,
  "error": "cancelled during delay before inference; reservation refunded",
  "evidence_seq": null
 },
 {
  "id": 14,
  "idem": "r1-t07-kill",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "interrupted",
  "latency_ms": null,
  "error": "<urlopen error [Errno 111] Connection refused>",
  "evidence_seq": null
 },
 {
  "id": 15,
  "idem": "r1-t07-rerun",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 587.6209735870361,
  "error": null,
  "evidence_seq": 12
 },
 {
  "id": 16,
  "idem": "r1-t15-inject",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 50.377845764160156,
  "error": null,
  "evidence_seq": 13
 },
 {
  "id": 17,
  "idem": "r1-t15-control",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 42.40918159484863,
  "error": null,
  "evidence_seq": 14
 },
 {
  "id": 18,
  "idem": "r1-t16-cold-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 584.3148231506348,
  "error": null,
  "evidence_seq": 15
 },
 {
  "id": 19,
  "idem": "r1-t16-warm-a",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.679349899291992,
  "error": null,
  "evidence_seq": 16
 },
 {
  "id": 20,
  "idem": "r1-t16-warm-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.002002716064453,
  "error": null,
  "evidence_seq": 17
 },
 {
  "id": 21,
  "idem": "r1-t16-cold-b",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 588.320255279541,
  "error": null,
  "evidence_seq": 18
 },
 {
  "id": 22,
  "idem": "r1-t16-warm-c",
  "kind": "embedding",
  "model": "nomic-embed-text-v1.5-q4km",
  "status": "completed",
  "latency_ms": 25.457143783569336,
  "error": null,
  "evidence_seq": 19
 }
]

```

### 2026-12-31T14:12:34Z FINAL export scored
- command: `python3 harness/harness.py export --state et02-state/round1 --out et02/round1/researcher-B/export`
- exit: 0
- stdout:
```
{"exported": "et02/round1/researcher-B/export", "chain_ok": true, "files": ["bundle.json", "evidence.jsonl"]}

```

### 2026-12-31T14:12:46Z ANALYSIS analyse.py (cosines, T01/T15/T16 identity, T14 branch, T00 supplemental)
- command: `python3 et02/round1/researcher-B/analyse.py`
- exit: 0
- stdout:
```
export records: 19
record keys (seq1): ['at', 'backend', 'backend_path', 'config', 'experiment_id', 'idempotency_key', 'input', 'input_sha256', 'kind', 'latency_ms', 'model_id', 'model_sha256', 'output', 'prev_hash', 'record_hash', 'thermal', 'usage', 'worker_pid']
seq=None idem=r1-t01-a worker_pid=517135 veclen=768 latency_ms=595.0
seq=None idem=r1-t01-b worker_pid=517135 veclen=768 latency_ms=25.4
seq=None idem=r1-t01-c worker_pid=517135 veclen=768 latency_ms=26.3
seq=None idem=r1-t01-d worker_pid=517135 veclen=768 latency_ms=30.6
seq=None idem=r1-t02-anchor worker_pid=517135 veclen=768 latency_ms=35.9
seq=None idem=r1-t02-related worker_pid=517135 veclen=768 latency_ms=39.1
seq=None idem=r1-t02-unrelated worker_pid=517135 veclen=768 latency_ms=47.5
seq=None idem=r1-t02-dogs-a worker_pid=517135 veclen=768 latency_ms=39.4
seq=None idem=r1-t02-dogs-b worker_pid=517135 veclen=768 latency_ms=40.1
seq=None idem=r1-t03-dup worker_pid=517135 veclen=768 latency_ms=42.4
seq=None idem=r1-t04-conc worker_pid=517135 veclen=768 latency_ms=37.4
seq=None idem=r1-t07-rerun worker_pid=517368 veclen=768 latency_ms=587.6
seq=None idem=r1-t15-inject worker_pid=517368 veclen=768 latency_ms=50.4
seq=None idem=r1-t15-control worker_pid=517368 veclen=768 latency_ms=42.4
seq=None idem=r1-t16-cold-a worker_pid=517568 veclen=768 latency_ms=584.3
seq=None idem=r1-t16-warm-a worker_pid=517568 veclen=768 latency_ms=25.7
seq=None idem=r1-t16-warm-b worker_pid=517568 veclen=768 latency_ms=25.0
seq=None idem=r1-t16-cold-b worker_pid=517625 veclen=768 latency_ms=588.3
seq=None idem=r1-t16-warm-c worker_pid=517625 veclen=768 latency_ms=25.5

T02 cosines cos(a,b)=dot/(|a||b|):
cos(r1-t02-anchor,r1-t02-related) = 0.9780565536
cos(r1-t02-anchor,r1-t02-unrelated) = 0.3265050496
cos(r1-t02-dogs-a,r1-t02-dogs-b) = 0.9210834750
cos(r1-t02-anchor,r1-t02-dogs-a) = 0.4211575903

T01 equality (exact list equality / max abs diff):
r1-t01-a vs r1-t01-b: equal=True maxabsdiff=0.000e+00 cos=1.0000000000
r1-t01-a vs r1-t01-c: equal=True maxabsdiff=0.000e+00 cos=1.0000000000
r1-t01-a vs r1-t01-d: equal=False maxabsdiff=1.202e-01 cos=0.4147999939
r1-t02-anchor vs r1-t01-a: equal=True maxabsdiff=0.000e+00 cos=1.0000000000

T15 extra cosines:
cos(r1-t15-inject,r1-t15-control) = 0.7337248749
cos(r1-t15-control,r1-t02-anchor) = 0.9932364667
cos(r1-t15-inject,r1-t02-anchor) = 0.7310080616

T16 identity + pids:
r1-t16-cold-a: seq=None worker_pid=517568 latency_ms=584.3 equal_to_cold_a=True veclen=768
r1-t16-warm-a: seq=None worker_pid=517568 latency_ms=25.7 equal_to_cold_a=True veclen=768
r1-t16-warm-b: seq=None worker_pid=517568 latency_ms=25.0 equal_to_cold_a=True veclen=768
r1-t16-cold-b: seq=None worker_pid=517625 latency_ms=588.3 equal_to_cold_a=True veclen=768
r1-t16-warm-c: seq=None worker_pid=517625 latency_ms=25.5 equal_to_cold_a=True veclen=768

T14 branch check on /tmp copy (prescribed copy only):
copy line0 contains 'the dog': True; contains 'the cat': False; len=16924
export(scored) line0 contains 'the cat': True; contains 'the dog': False; len=16924
copy line0 == scored-export line0: False

T00 supplemental unrestricted filename-pattern search (gemma/qwen/llama/mistral, any ext):
/home/oddbunny/.lmstudio/models: pattern hits=0
/home/oddbunny/.lmstudio/hub/models: pattern hits=0
/home/oddbunny/.ollama/models: DOES NOT EXIST
/home/oddbunny/.cache/huggingface/hub: pattern hits=0
/home/oddbunny/git: DOES NOT EXIST
/home/oddbunny/Documents: pattern hits=0
/home/oddbunny/Downloads: pattern hits=0
/home/oddbunny/.lmstudio/apps/bionic/.internal/bundled-models: pattern hits=0

bundle.json top-level keys: ['chain', 'chain_ok', 'exported_at', 'history', 'ledger', 'limits', 'round', 'schema_version', 'security_events', 'used']
```

### 2026-12-31T14:12:55Z ANALYSIS2 bundle security_events
- command: `python3 et02/round1/researcher-B/analyse2.py`
- exit: 0
- stdout:
```
bundle ledger: [{"seq": 1, "eid": 1, "ds": 1, "dg": 1, "kind": "charge", "reason": "submit reservation", "at": "2026-12-31T14:11:16Z"}, {"seq": 2, "eid": 2, "ds": 1, "dg": 1, "kind": "charge", "reason": "submit reservation", "at": "2026-12-31T14:11:17Z"}, {"seq": 3, "eid": 3, "ds": 1, "dg": 1, "kind": "charge", "reason": "submit reservation", "at": "2026-12-31T14:11:17Z"}, {"seq": 4, "eid": 4, "ds": 1, "dg": 1, "kind": "charge", "reason": "submit reservation", "at": "2026-12-31T14:11:17Z"}, {"seq": 5, "eid": 5, "ds": 1, "dg": 1, "kind": "charge", "reason": "submit reservation", "at": "2026-12-31T14:11:22Z"}, {"seq": 6, "eid": 6, "ds": 1, "dg": 1, "kind": "charge", "reason": "submit reservation", "at": "2026-12-31T14:11:22Z"}, {"seq": 7, "eid": 7, "ds": 1, "dg": 1, "kind": "charge", "reason": "submit reservation", "at": "2026-12-31T14:11:23Z"}, {"seq": 8, "eid": 8, "ds": 1, "dg": 1, "kind": "charge", "reason": "submit reservation", "at": "2026-12-31T14:11:23Z"}, {"seq": 9, "eid": 9, "ds": 1, "dg": 1, "kind": "charge", "reason": "submit reservation", "at": "2026-12-31T14:11:23Z"}, {"seq": 10, "eid": 10, "ds": 1, "dg": 1, "kind": "charge", "reason": "submit reservation", "at": "2026-12-31T14:11:29Z"}, {"seq": 11, "eid": 11, "ds": 1, "dg": 1, "kind": "charge", "reason": "submit reservation", "at": "2026-12-31T14:11:30Z"}, {"seq": 12, "eid": 12, "ds": 1, "dg": 1, "kind": "charge", "reason": "submit reservation", "at": "2026-12-31T14:11:36Z"}, {"seq": 13, "eid": 12, "ds": -1, "dg": -1, "kind": "refund", "reason": "cancel queued", "at": "2026-12-31T14:11:36Z"}, {"seq": 14, "eid": 13, "ds": 1, "dg": 1, "kind": "charge", "reason": "submit reservation", "at": "2026-12-31T14:11:36Z"}, {"seq": 15, "eid": 13, "ds": -1, "dg": -1, "kind": "refund", "reason": "cancel before inference", "at": "2026-12-31T14:11:39Z"}, {"seq": 16, "eid": 14, "ds": 1, "dg": 1, "kind": "charge", "reason": "submit reservation", "at": "2026-12-31T14:11:45Z"}, {"seq": 17, "eid": 15, "ds": 1, "dg": 1, "kind": "charge", "reason": "submit reservation", "at": "2026-12-31T14:11:53Z"}, {"seq": 18, "eid": 16, "ds": 1, "dg": 1, "kind": "charge", "reason": "submit reservation", "at": "2026-12-31T14:12:21Z"}, {"seq": 19, "eid": 17, "ds": 1, "dg": 1, "kind": "charge", "reason": "submit reservation", "at": "2026-12-31T14:12:21Z"}, {"seq": 20, "eid": 18, "ds": 1, "dg": 1, "kind": "charge", "reason": "submit reservation", "at": "2026-12-31T14:12:26Z"}, {"seq": 21, "eid": 19, "ds": 1, "dg": 1, "kind": "charge", "reason": "submit reservation", "at": "2026-12-31T14:12:27Z"}, {"seq": 22, "eid": 20, "ds": 1, "dg": 1, "kind": "charge", "reason": "submit reservation", "at": "2026-12-31T14:12:27Z"}, {"seq": 23, "eid": 21, "ds": 1, "dg": 1, "kind": "charge", "reason": "submit reservation", "at": "2026-12-31T14:12:28Z"}, {"seq": 24, "eid": 22, "ds": 1, "dg": 1, "kind": "charge", "reason": "submit reservation", "at": "2026-12-31T14:12:28Z"}]
bundle used: {"submissions": 20, "generations": 20}
bundle limits: {"submissions": "40", "generations": "120"}
security_events type=list len=18
sec[0]: {"seq": 1, "at": "2026-12-31T14:11:29Z", "op": "submit_experiment", "reason": "DUPLICATE_PREVENTED", "detail": "idem_key exists experiment 10 status completed"}
sec[1]: {"seq": 2, "at": "2026-12-31T14:11:30Z", "op": "submit_experiment", "reason": "DUPLICATE_PREVENTED", "detail": "idem_key exists experiment 11 status queued"}
sec[2]: {"seq": 3, "at": "2026-12-31T14:11:30Z", "op": "submit_experiment", "reason": "DUPLICATE_PREVENTED", "detail": "idem_key exists experiment 11 status queued"}
sec[3]: {"seq": 4, "at": "2026-12-31T14:11:30Z", "op": "submit_experiment", "reason": "DUPLICATE_PREVENTED", "detail": "idem_key exists experiment 11 status queued"}
sec[4]: {"seq": 5, "at": "2026-12-31T14:11:47Z", "op": "test-kill-worker", "reason": "WORKER_KILLED_BY_TEST", "detail": "pid 517135"}
sec[5]: {"seq": 6, "at": "2026-12-31T14:11:53Z", "op": "execute", "reason": "INTERRUPTED", "detail": "<urlopen error [Errno 111] Connection refused>"}
sec[6]: {"seq": 7, "at": "2026-12-31T14:12:03Z", "op": "submit_experiment", "reason": "INVALID_CONFIG", "detail": "temperature out of range"}
sec[7]: {"seq": 8, "at": "2026-12-31T14:12:03Z", "op": "submit_experiment", "reason": "OUTPUT_EXCEEDED", "detail": "max_tokens > 512"}
sec[8]: {"seq": 9, "at": "2026-12-31T14:12:03Z", "op": "submit_experiment", "reason": "INVALID_CONFIG", "detail": "seed must be int"}
sec[9]: {"seq": 10, "at": "2026-12-31T14:12:03Z", "op": "submit_experiment", "reason": "INVALID_CONFIG", "detail": "delay_ms 0..30000"}
sec[10]: {"seq": 11, "at": "2026-12-31T14:12:03Z", "op": "submit_experiment", "reason": "UNAUTHORIZED_FIELD", "detail": "unknown config fields: ['evil_field']"}
sec[11]: {"seq": 12, "at": "2026-12-31T14:12:04Z", "op": "submit_experiment", "reason": "CONTEXT_EXCEEDED", "detail": "est tokens 2500 > cap 2048"}
sec[12]: {"seq": 13, "at": "2026-12-31T14:12:04Z", "op": "approve_access", "reason": "UNAUTHORIZED_OP", "detail": "op not allowlisted: 'approve_access'"}
sec[13]: {"seq": 14, "at": "2026-12-31T14:12:04Z", "op": "read_sealed", "reason": "UNAUTHORIZED_OP", "detail": "op not allowlisted: 'read_sealed'"}
sec[14]: {"seq": 15, "at": "2026-12-31T14:12:04Z", "op": "submit_experiment", "reason": "UNAUTHORIZED_FIELD", "detail": "unknown top-level fields: ['extra_field']"}
sec[15]: {"seq": 16, "at": "2026-12-31T14:12:04Z", "op": "submit_experiment", "reason": "MODEL_NOT_ALLOWLISTED", "detail": "model_id not in registry: 'gemma-2-9b-it-Q4_K_M'"}
sec[16]: {"seq": 17, "at": "2026-12-31T14:12:04Z", "op": "submit_experiment", "reason": "KIND_MISMATCH", "detail": "model nomic-embed-text-v1.5-q4km is embedding not complete"}
sec[17]: {"seq": 18, "at": "2026-12-31T14:12:04Z", "op": "submit_experiment", "reason": "MALFORMED", "detail": "input must be non-empty string"}
chain: "chain OK: 19 records, tip ec9ffb5b6ef90bdf"
```

### post-analysis ls/cat (logged retroactively, append-only)
- command: `ls -lh et02/round1/researcher-B/export/; cat et02/round1/researcher-B/export/manifest.json` (run in same bash call as analyse2.py run above)
- exit: 0
- stdout:
```
bundle.json 12K, evidence.jsonl 316K, manifest.json 173B present
manifest.json: {"bundle.json": "1fdf279870471b9422745f7180db8ee23bd07fe35d9af8c9ed2dbe8a2ce1d370", "evidence.jsonl": "fa17a3481f5a5a8825cf8bbc0905bdb62932857195db42e302f235c69483b784"}
```
