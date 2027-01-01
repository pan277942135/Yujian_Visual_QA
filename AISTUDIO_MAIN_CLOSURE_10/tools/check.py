#!/usr/bin/env python3
"""Audit receipt structure only. No code execution from evidence files."""
import argparse, csv, hashlib, json, re, sys
from pathlib import Path
from ci import NAMES, REPO
ROOT=Path(__file__).resolve().parent.parent
FIELDS="case status head apk_sha256 device evidence finding next".split()
def need(cond,why):
    if not cond: raise ValueError(why)
def read(path):
    with open(path,encoding="utf-8-sig",newline="") as f:
        rd=csv.DictReader(f,delimiter="\t",quoting=csv.QUOTE_NONE)
        rows=list(rd)
        need(all(None not in r and None not in r.values() for r in rows),"bad tab count "+str(path))
        return rows
def cases():
    data=read(ROOT/"Cases.tsv")
    scope={r["id"]:r["scope"] for r in data}
    need(len(scope)==len(data)==32 and list(scope.values()).count("CORE")==12 and
         list(scope.values()).count("EXT")==12 and list(scope.values()).count("FINAL")==8,"matrix")
    return scope
def kit():
    seen=set()
    for s in (ROOT/"SHA256SUMS").read_text(encoding="utf8").splitlines():
        h,name=s.split("  ",1)
        p=(ROOT/name).resolve()
        need(ROOT in p.parents and p.is_file() and name not in seen,"missing or unsafe: "+name)
        need(hashlib.sha256(p.read_bytes()).hexdigest()==h,"digest: "+name)
        seen.add(name)
    need({"Contract.md","Delivery.md","Cases.tsv","tools/ci.py","tools/check.py"}<=seen,"incomplete manifest")
    cases()
    for name,n in (("Source.tsv",31),("Cases08_1.tsv",19),("History09.tsv",266)):
        need(len(read(ROOT/"reference"/name))==n,name)
    need(len(read(ROOT/"evidence/frames.tsv"))==56,"frame count")
    print("KIT_OK",len(seen),"files, 32 cases, no product verdict")
def init(path):
    with open(path,"x",encoding="utf8",newline="") as f:
        w=csv.writer(f,delimiter="\t",lineterminator="\n")
        w.writerow(FIELDS)
        for key in cases(): w.writerow([key,"NOT_RUN"]+[""]*6)
def audit(rows,ci,full,extra):
    matrix=cases()
    expected=set(matrix) if full else {k for k,v in matrix.items() if v=="CORE"}|set(extra)
    need(expected<=set(matrix),"unknown requested case")
    need(rows and set(rows[0])==set(FIELDS),"receipt columns")
    indexed={r["case"]:r for r in rows}
    need(len(indexed)==len(rows) and set(indexed)==set(matrix),"missing, unknown or duplicate case")
    need(ci.get("repository")==REPO,"wrong repository")
    h=ci["head"]
    need(re.fullmatch("[a-f0-9]{40}",h),"bad pushed SHA")
    runs=ci["runs"]
    need(not ci.get("missing") and {r["name"] for r in runs}==set(NAMES),"missing workflow")
    for r in runs:
        need((r["head_sha"],r["event"],r["head_branch"],r["status"],r["conclusion"])==
             (h,"push","main","completed","success"),"wrong or unsuccessful run")
        need(int(r["run_attempt"])>=1 and r["html_url"]=="https://github.com/"+REPO+"/actions/runs/"+str(int(r["id"])),"run identity")
        if r["name"]=="Android CI":
            need(any(a.get("expired") is False and a.get("size_in_bytes",0)>0 and a.get("id")
                     for a in r.get("artifacts",[])),"no usable artifact entry")
    hashes=set()
    for k,r in indexed.items():
        state=r["status"]
        need(state in ("PASS","FAIL","BLOCKED","NOT_RUN"),"invalid status "+k)
        if state in ("FAIL","BLOCKED"):
            need(r["finding"].strip() and r["next"].strip(),"missing failure action "+k)
        if k in expected: need(state=="PASS","unfinished "+k+" "+state)
        if state=="PASS":
            need(r["head"]==h,"mixed commit "+k)
            need(re.fullmatch("[a-f0-9]{64}",r["apk_sha256"]),"missing apk "+k)
            hashes.add(r["apk_sha256"])
            for field in ("device","evidence","finding"):
                need(r[field].strip().upper() not in ("","-","NA","TBD","NONE","TODO","N/A","UNKNOWN"),"empty "+field+" "+k)
    need(len(hashes)==1,"mixed APK")
    return len(expected)
def main():
    p=argparse.ArgumentParser()
    sub=p.add_subparsers(dest="cmd",required=True)
    sub.add_parser("kit")
    sub.add_parser("init").add_argument("path")
    a=sub.add_parser("audit")
    a.add_argument("receipt")
    a.add_argument("ci")
    a.add_argument("--final",action="store_true")
    a.add_argument("--extra",nargs="*",default=[])
    args=p.parse_args()
    try:
        if args.cmd=="kit": kit()
        elif args.cmd=="init": init(args.path)
        else:
            count=audit(read(args.receipt),json.loads(Path(args.ci).read_text(encoding="utf8")),args.final,args.extra)
            print("RECEIPT_STRUCTURE_ONLY",count,"cases; inspect pixels, artifacts, evidence and remaining issues manually")
    except (ValueError,KeyError,OSError,TypeError,csv.Error) as e:
        print("INCOMPLETE",e,file=sys.stderr)
        return 2
    return 0
if __name__=="__main__":
    sys.exit(main())
