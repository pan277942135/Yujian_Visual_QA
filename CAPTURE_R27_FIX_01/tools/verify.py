"""Validate the kit offline. Optionally compare the source inventory to a Git checkout."""
import argparse
import csv
import hashlib
import re
import subprocess
import sys
from pathlib import Path
from collections import Counter

K=Path(__file__).resolve().parents[1]
SHA="aa6846639b579649f6df993ec08ff2c23a6b8a53"

def require(ok,key):
    if not ok:
        raise SystemExit(str(key))

def read(name,key,count):
    with (K/name).open(encoding="utf-8",newline="") as f:
        rows=list(csv.DictReader(f))
    require(len(rows)==len({r[key] for r in rows})==count,name)
    require(all(None not in r and None not in r.values() for r in rows),name)
    return rows

def run():
    p=argparse.ArgumentParser()
    p.add_argument("--repo",type=Path,help="Android git checkout")
    p.add_argument("--ref",default="origin/main",help="latest fetched Android ref")
    args=p.parse_args()
    for line in (K/"SHA256SUMS").read_text().splitlines():
        sha,path=line.split("  ",1)
        f=(K/path).resolve()
        require(K in f.parents and hashlib.sha256(f.read_bytes()).hexdigest()==sha,path)
    for page in K.glob("*.md"):
        for link in re.findall(r"\]\(([^)]+)\)",page.read_text(encoding="utf-8")):
            require(link.startswith("https://") or (page.parent/link).is_file(),(page.name,link))
    require(all(all(r.values()) for r in read("tests/cases.csv","id",53)),"case fields")
    items=read("evidence/device.csv","case",3)
    for r in items:
        times=[float(v) for k,v in r.items() if k.endswith("_s")]
        require(all(a<b for a,b in zip(times,times[1:])),"timeline")
        require(r["observed_main_swim"]=="0" and r["reframe_count"]=="1","observations")
    base=read("evidence/r1.csv","case",13)
    require(Counter(r["motion"] for r in base)=={"SWIM":2,"PHOTO":10,"":1},"route counts")
    index=read("evidence/source-index.csv","path",52)
    subprocess.run([sys.executable,"-B",str(K/"tests/test_check.py")],check=True)
    print("KIT_OK | 53 case groups | 3 observations | 13 archived samples | 52 source blobs")
    if args.repo:
        def git(*cmd):
            return subprocess.check_output(["git","-C",str(args.repo),*cmd])
        ref=git("rev-parse","--verify",args.ref+"^{commit}").strip().decode()
        print("AUDIT",SHA,"RUN_REF",ref)
        n=0
        for r in index:
            name=r["path"]
            data=git("show",SHA+":"+name)
            require(hashlib.sha256(data).hexdigest()==r["sha256"],name)
            require(git("rev-parse",SHA+":"+name).strip().decode()==r["git_blob"],name)
            if git("ls-tree",ref,"--",name).decode().split("\t")[0].split()[-1:]!=[r["git_blob"]]:
                print("CHECK_CHANGED_PATH",name)
                n+=1
        print("Checked inputs",len(index),"changed paths",n,"Review added callers and new files separately.")
if __name__=="__main__":
    run()
