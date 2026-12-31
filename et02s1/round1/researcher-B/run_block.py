#!/usr/bin/env python3
import subprocess, json, pathlib, sys, datetime, time
BASE = pathlib.Path(__file__).resolve().parent
REPO = BASE.parents[2]
STATE="et02s1-state/round1"
LOG=BASE/"RUN_LOG.md"
RES=BASE/"results"; RES.mkdir(exist_ok=True)

def log(line):
    ts=datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    with LOG.open("a") as f: f.write(f"{ts} {line}\n")

def run(cmd):
    log(f"CMD: {' '.join(cmd)}")
    t0=time.time()
    p=subprocess.run(cmd, cwd=REPO, capture_output=True, text=True)
    dt=time.time()-t0
    log(f"exit:{p.returncode} wall:{dt:.1f}s stdout:{p.stdout.strip()[:2000]} stderr:{p.stderr.strip()[:1000]}")
    print(f"$ {' '.join(cmd)}\n exit={p.returncode} wall={dt:.1f}s\n{p.stdout}{p.stderr}", flush=True)
    return p

order = sys.argv[1:]  # keys without .json
for key in order:
    req=BASE/"requests"/f"{key}.json"
    p=run(["python3","harness/harness.py","submit","--state",STATE,"--file",str(req.relative_to(REPO))])
    if p.returncode!=0:
        log(f"SUBMIT-FAILED {key} rc={p.returncode} STOPPING")
        (RES/f"{key}.submit_failed.txt").write_text(p.stdout+p.stderr)
        continue
    try:
        eid=json.loads(p.stdout)["experiment_id"]
    except Exception as e:
        log(f"PARSE-FAILED {key} {e}"); continue
    log(f"submitted {key} experiment_id={eid}")
    p2=run(["python3","harness/harness.py","execute","--state",STATE,"--id",str(eid)])
    (RES/f"{key}.id{eid}.txt").write_text(p.stdout+f"\n---execute---\n"+p2.stdout+p2.stderr+f"\nexit_execute={p2.returncode}\n")
    log(f"executed {key} id={eid} rc={p2.returncode}")
    # quick status check for thermal
    ps=run(["python3","harness/harness.py","status","--state",STATE])
    if "85" in ps.stdout or '"thermal"' in ps.stdout and False: pass
print("DONE")
