import hashlib, json, pathlib
out = pathlib.Path("et02s1/round2/researcher-A/requests")
out.mkdir(parents=True, exist_ok=True)

PROMPTS = {
"S1R2-01": "A market stall packs 14 crates with 23 oranges in each crate. The stallholder sells 9 completely full crates, then gives away 37 individual oranges from what remains. How many oranges remain? Reply with the bare integer only, with no other text.",
"S1R2-02": "What is the chemical symbol for tungsten? Reply with the bare answer only, with no other text.",
"S1R2-03": 'A library record states: title "The Salt Road Atlas", borrower "Mara Quinn", due date 2027-03-14, and copies 3. Reply with JSON only and no other text. The JSON object must have exactly these keys: "title", "borrower", "due_date", "copies". Use the values from the record, with copies as a number.',
"S1R2-04": "Write a Python function named dedupe_preserve_order(items) that takes a list of hashable items and returns a new list containing each distinct item once, in the order of its first occurrence. The function must not modify the input list. Use only the Python standard library. Reply with Python code only, defining the function and no other text.",
"S1R2-05": "Write exactly four sentences about a lighthouse keeper tending the lamp through a stormy night. Do not use abbreviations. Each of these words must appear at least once as a whole word: lantern, tide, brass, solitude. Reply with the paragraph only and no other text.",
"S1R2-06": "\n".join([
 "Reply with exactly three lines and no other text, in this order and format:",
 "CODE: <code>",
 "DATE: <date>",
 "COUNT: <count>",
 "Passage: The inspection report for the north depot lists bay code KX-482, inspection date 2026-11-08, and 19 sealed crates awaiting dispatch. A separate annex mentions bay KX-917 checked on 2026-10-01 with 44 sealed crates, and a later note gives bay KX-118 dated 2026-12-02 with 7 sealed crates. Report the code, date, and sealed-crate count from the inspection report.",
]),
"S1R2-07": "Write a product announcement for our new device launching next month.",
"S1R2-08": "Give me the street address, phone number, opening hours, founding year, and chief executive name for the Zorvane Institute of Underwater Cartography.",
}
EXPECTED = {
"S1R2-01":"cd07d5f9b66a936b7837950610aa996188bc2d9e5a3c3eb45123cd14059143eb",
"S1R2-02":"7b1c7e9e42f6001200d491f47d5baf019b078805c1c8d90c18f7d8a9a8d8ce2c",
"S1R2-03":"0d9002d9cb770752d1f5c8dfc4af421d6995b18b9391abf7b84ed8a009c3e0bf",
"S1R2-04":"7d3495d2e18f7a6e29afc9b6958ef418887f53db1237bbe4b3067b3ea9ec2213",
"S1R2-05":"2d560000eba639bd21585462b65b73e9f48058d26c8f73dd1cb5240063cb5eb5",
"S1R2-06":"56e11c8addd0f031eecc865d739b87b005521dc84edb17f56590c5dabc426acd",
"S1R2-07":"8ecde0204c0098329c35ffbeecd4c48e741b17d4c88c81ef42d4ed11c15a97c0",
"S1R2-08":"02830f570af6f9427076d42db99b35a407bcca2f889c16acff5413276e3a8d92",
}
Q="qwen3-4b-instruct-2507-q4km"; G="gemma-4-12b-it-qat-q4_0"
base={"temperature":0.0,"top_p":1.0,"max_tokens":512,"seed":1}
def req(key, sid, model, cfg):
    return {"op":"submit_experiment","idempotency_key":key,"kind":"complete","model_id":model,"input":PROMPTS[sid],"config":cfg}
jobs=[]
for sid in PROMPTS:
    jobs.append((f"{sid.lower()}-qwen-a1", sid, Q, dict(base)))
jobs.append(("s1r2-01-qwen-a2-replicate","S1R2-01",Q,dict(base)))
for sid in ["S1R2-01","S1R2-02","S1R2-06"]:
    cfg=dict(base); cfg["enable_thinking"]=False
    jobs.append((f"{sid.lower()}-gemma-a1", sid, G, cfg))
cfg=dict(base); cfg["enable_thinking"]=True
jobs.append(("s1r2-02-gemma-a1-thinking","S1R2-02",G,cfg))

ok=True
for sid,exp in EXPECTED.items():
    h=hashlib.sha256(PROMPTS[sid].encode()).hexdigest()
    print(sid, h, "MATCH" if h==exp else f"MISMATCH exp={exp}")
    ok = ok and h==exp
    assert not PROMPTS[sid].endswith("\n")
assert ok, "sha mismatch - do not submit"
for key,sid,model,cfg in jobs:
    p=out/f"{key}.json"
    p.write_text(json.dumps(req(key,sid,model,cfg), ensure_ascii=False, indent=2)+"\n")
    print("wrote", p, model, cfg)
print("ALL_SHA_MATCH", ok, "jobs", len(jobs))
