import subprocess, sys, json, pathlib
STATE="et02s1-state/round2"
LOG=pathlib.Path("et02s1/round2/researcher-A/RUN_LOG.md")
REQDIR="et02s1/round2/researcher-A/requests"
def log(*lines):
    with LOG.open("a") as f:
        for l in lines: f.write(l+"\n")
    print("\n".join(lines), flush=True)
def run(args, label):
    cmd=["python3","harness/harness.py"]+args+["--state",STATE] if args[0] in ("submit","execute","cancel","status","history","verify-chain","export","worker-stop") else ["python3","harness/harness.py"]+args
    # build explicit for readability below instead
    return cmd
def harness(args):
    # args after harness.py, --state inserted at call sites explicitly
    cmd=["python3","harness/harness.py"]+args
    shown=" ".join(cmd)
    log(f"- Command: `{shown}`")
    p=subprocess.run(cmd, capture_output=True, text=True, timeout=900)
    out=(p.stdout+p.stderr).strip()
    log(out)
    log(f"- exit: {p.returncode}")
    log("")
    return p.returncode, out

keys=sys.argv[1:]
for key in keys:
    log(f"### Batch item: {key} (submit+execute)")
    rc,out=harness(["submit","--state",STATE,"--file",f"{REQDIR}/{key}.json"])
    if rc!=0:
        log(f"STOP: submit failed rc={rc} for {key} (possible thermal/budget refusal; not retrying)")
        print("STOP_SUBMIT",key,rc,out); sys.exit(2)
    try:
        eid=json.loads(out)["experiment_id"]
    except Exception as e:
        log(f"STOP: could not parse experiment_id from submit output: {e}")
        print("STOP_PARSE",key,out); sys.exit(3)
    rc,out=harness(["execute","--state",STATE,"--id",str(eid)])
    if rc!=0:
        log(f"STOP: execute failed rc={rc} for {key} id={eid}")
        print("STOP_EXEC",key,eid,rc,out); sys.exit(4)
    print("DONE",key,"id",eid,out, flush=True)
print("BATCH_COMPLETE", keys)
