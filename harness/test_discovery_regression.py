#!/usr/bin/env python3
"""ET-02-S1 discovery regression test.

ET-02's preflight searched only home-directory locations, omitted the
owner's Expansion drive (/media/oddbunny/Expansion/llm/...), and falsely
concluded no local generative models existed. This test FAILS if:

- any canonical discovery root (incl. Expansion models+backends) is missing
  from harness.CANONICAL_DISCOVERY_ROOTS or models.json;
- the registered Qwen3-4B or Gemma 4 12B QAT files are not found on disk;
- their SHA256 fingerprints no longer match the registry;
- GGUF metadata identity (architecture/name) does not match expectations
  (identity is verified from file metadata, not filenames).

Run: python3 harness/test_discovery_regression.py  (exit 0 = pass)
"""
import hashlib, json, struct, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import harness as H  # noqa: E402

FAIL = []

def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        FAIL.append(msg)

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

SZ = {0:1,1:1,2:2,3:2,4:4,5:4,6:4,7:1,10:8,11:8,12:8}
FM = {0:'B',1:'b',2:'H',3:'h',4:'I',5:'i',6:'f',7:'b',10:'Q',11:'q',12:'d'}
def read_str(f):
    n, = struct.unpack('<Q', f.read(8)); return f.read(n).decode(errors='replace')
def read_val(f, vt):
    if vt == 8: return read_str(f)
    if vt == 9:
        et, = struct.unpack('<I', f.read(4)); n, = struct.unpack('<Q', f.read(8))
        if et == 8: return [read_str(f) for _ in range(n)]
        f.read(SZ[et]*n); return f"<array n={n}>"
    return struct.unpack('<'+FM[vt], f.read(SZ[vt]))[0]
def gguf_meta(path):
    with open(path, 'rb') as f:
        assert f.read(4) == b'GGUF'
        struct.unpack('<I', f.read(4)); _tc, kvc = struct.unpack('<QQ', f.read(16))
        out = {}
        for _ in range(kvc):
            key = read_str(f); vt, = struct.unpack('<I', f.read(4))
            val = read_val(f, vt)
            if key.startswith("general.") or key.endswith("context_length"):
                out[key] = val
        return out

REQUIRED_ROOTS = [
    "/media/oddbunny/Expansion/llm/models",
    "/media/oddbunny/Expansion/llm/backends",
]
for r in REQUIRED_ROOTS:
    check(r in H.CANONICAL_DISCOVERY_ROOTS, f"canonical roots include {r}")
    check(Path(r).exists(), f"canonical root exists on disk: {r}")

reg = json.loads((Path(__file__).parent / "models.json").read_text())
reg_roots = reg.get("canonical_discovery_roots", [])
for r in REQUIRED_ROOTS:
    check(r in reg_roots, f"models.json canonical_discovery_roots includes {r}")

# Discovery must actually FIND the generative models under canonical roots.
found = {}
for root in H.CANONICAL_DISCOVERY_ROOTS:
    rp = Path(root)
    if rp.exists():
        for p in rp.rglob("*.gguf"):
            found[p.name] = str(p)
check("Qwen3-4B-Instruct-2507-Q4_K_M.gguf" in found, "discovery finds Qwen3-4B GGUF")
check("gemma-4-12b-it-qat-q4_0.gguf" in found, "discovery finds Gemma 4 12B QAT GGUF")

EXPECT = {
    "qwen3-4b-instruct-2507-q4km": ("qwen3", "Qwen3-4B-Instruct-2507"),
    "gemma-4-12b-it-qat-q4_0": ("gemma4", "Hf"),
}
by_id = {m["model_id"]: m for m in reg["models"]}
for mid, (arch, name) in EXPECT.items():
    m = by_id.get(mid)
    check(m is not None, f"registry contains {mid}")
    if not m: continue
    p = Path(m["path"])
    check(p.exists(), f"{mid} file exists in place: {p}")
    if p.exists():
        check(sha256_file(p) == m["sha256"], f"{mid} fingerprint matches registry")
        meta = gguf_meta(p)
        check(meta.get("general.architecture") == arch, f"{mid} GGUF arch={meta.get('general.architecture')}")
        check(meta.get("general.name") == name, f"{mid} GGUF name={meta.get('general.name')}")
        check(Path(m["backend_path"]).exists(), f"{mid} backend exists: {m['backend_path']}")

print("RESULT", "FAIL" if FAIL else "PASS", f"({len(FAIL)} failures)")
sys.exit(1 if FAIL else 0)
