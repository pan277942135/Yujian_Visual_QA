#!/usr/bin/env python3
"""Read-only GitHub CLI query. Never pushes, dispatches, cancels or prints secrets."""
import argparse, datetime, json, re, subprocess, sys

REPO = "pan277942135/Yujian_App_Aistudio"
NAMES = ("control-plane-admission","Android CI")
def api(path):
    p=subprocess.run(["gh","api","--method","GET","repos/"+REPO+"/"+path],
                     text=True,capture_output=True,timeout=90)
    if p.returncode:
        raise RuntimeError("GitHub read failed. Verify gh auth and Actions read access.")
    return json.loads(p.stdout)

def pick(rows, sha):
    exact=[r for r in rows if r.get("head_sha")==sha and r.get("event")=="push"
           and r.get("head_branch")=="main" and r.get("name") in NAMES
           and r.get("repository",{}).get("full_name")==REPO]
    return sorted(exact,key=lambda r:(r["id"],r["run_attempt"]))

def collect(sha):
    if not re.fullmatch("[0-9a-f]{40}",sha):
        raise ValueError("use a full lowercase commit SHA")
    data=api("actions/runs?head_sha="+sha+"&branch=main&event=push&per_page=100")
    if data["total_count"]>len(data["workflow_runs"]):
        raise RuntimeError("More runs exist. Read all pages before reporting.")
    rows=pick(data["workflow_runs"],sha)
    result={"repository":REPO,"head":sha,"checked_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "missing":[n for n in NAMES if not any(r['name']==n for r in rows)],"runs":[]}
    for item in rows:
        r={k:item[k] for k in ("id","name","head_sha","head_branch","event","run_attempt","status","conclusion","html_url")}
        if r["status"]=="completed":
            path="actions/runs/"+str(r["id"])
            if r["conclusion"]!="success":
                j=api(path+"/attempts/"+str(r["run_attempt"])+"/jobs?per_page=100")
                r["unsuccessful_jobs"]=[{"job":a["name"],"state":a["conclusion"],
                    "step":next((s["name"] for s in a.get("steps",[]) if s.get("conclusion")=="failure"),None)}
                    for a in j["jobs"] if a["conclusion"] not in ("success","skipped")]
                r["more_jobs"]=j["total_count"]>len(j["jobs"])
            if r["name"]=="Android CI":
                a=api(path+"/artifacts?per_page=100")
                r["artifacts"]=[{k:x.get(k) for k in ("id","name","size_in_bytes","expired","digest")} for x in a["artifacts"]]
                r["more_artifacts"]=a["total_count"]>len(a["artifacts"])
        result["runs"].append(r)
    return result

def main():
    p=argparse.ArgumentParser()
    p.add_argument("head")
    args=p.parse_args()
    try:
        d=collect(args.head)
    except (OSError,KeyError,ValueError,RuntimeError,subprocess.TimeoutExpired) as e:
        print("CI_UNVERIFIED",type(e).__name__,file=sys.stderr)
        return 3
    print(json.dumps(d,ensure_ascii=False,indent=2))
    return 0 if not d["missing"] and all(r["status"]=="completed" and r["conclusion"]=="success" for r in d["runs"]) else 2

if __name__=="__main__":
    sys.exit(main())
