"""Private evidence ledger. Checks consistency, never signs visual acceptance."""
from pathlib import Path
import argparse,csv,json,re,hashlib,sys
from ci import REPO,NAMES

K=Path(__file__).resolve().parents[1]
spec=[("CL10","Cases10",32),("CL10","Cases10_1",14),("HOME","HomeR3",18),
      ("HOME","HomeLegacy",20),("D51","Detail051",28),("S81","Swim081",19)]
def ids(f,n):
    x=[s.split("\t")[0] for s in (K/(f+".tsv")).read_text().splitlines()[1:]]
    if len(x)!=n or len(set(x))!=n: raise ValueError(f)
    return x
cases=[a+"/"+s for a,b,n in spec for s in ids("matrix/"+b,n)]
frames=["KEY/"+s for s in ids("frozen/frames",77)]
history=["H09/"+s for s in ids("matrix/History09",266)]
allids=cases+frames+history
if len(set(allids))!=474: raise ValueError("bad ID set")
defer={"CL10/M01","H09/02/T03"}
fields="id scope original head apk_sha256 proof reason".split()
def init(p):
    p.mkdir(mode=0o700,parents=True)
    with (p/"results.tsv").open("x",newline="") as f:
        w=csv.writer(f,delimiter="\t",lineterminator="\n")
        w.writerow(fields)
        for s in allids:
            w.writerow([s,"DEFER" if s in defer else "NOT_RUN","NOT_RUN","","","",""])
    (p/"bind.json").write_text(json.dumps(dict(head="",apk="",installed_base="",artifact_id=0,
        run=0,attempt=0,cert_verified=False,signature_proof="",hardware_proof="",home_report="",chain_report=""),indent=2))
    print("131 checks incl. 38 HOME / 77 keys / 266 historical cross-references")
def digest(f):
    h=hashlib.sha256()
    with f.open("rb") as src:
        for block in iter(lambda:src.read(1024*1024),b""):h.update(block)
    return h.hexdigest()
def audit(p):
    def file(key):
        path=(p/key).resolve()
        if Path(key).is_absolute() or p not in path.parents or not path.is_file() or not path.stat().st_size:
            raise ValueError("missing private proof "+key)
        return path
    b=json.loads(file("bind.json").read_text())
    c=json.loads(file("ci.json").read_text())
    h=b["head"]
    if not re.fullmatch("[a-f0-9]{40}",h) or h!=c["head"] or c["repository"]!=REPO or c["missing"]:
        raise ValueError("CI reference mismatch")
    runs=c["runs"]
    if sorted(x["name"] for x in runs)!=sorted(NAMES):
        raise ValueError("missing or ambiguous runs, inspect attempts")
    for x in runs:
        if [x[k] for k in ("head_sha","head_branch","event","status","conclusion")]!=[h,"main","push","completed","success"]:
            raise ValueError("CI incomplete")
    a=next(x for x in runs if x["name"]=="Android CI")
    if a["id"]!=b["run"] or a["run_attempt"]!=b["attempt"] or not any(
        z["id"]==b["artifact_id"] and z["expired"] is False and "_QA_"+h[:12]+"_" in z["name"]
        for z in a["artifacts"]): raise ValueError("QA artifact")
    apk=file(b["apk"])
    base=file(b["installed_base"])
    sha=digest(apk)
    if apk.samefile(base) or sha!=digest(base) or b["cert_verified"] is not True:
        raise ValueError("installation/signature")
    for key in ("signature_proof","hardware_proof","home_report","chain_report"):file(b[key])
    bad=[]
    seen=set()
    with file("results.tsv").open(newline="") as f:
        reader=csv.DictReader(f,delimiter="\t")
        if reader.fieldnames!=fields: raise ValueError("columns")
        for r in reader:
            s=r["id"]
            if s in seen or s not in allids or None in r or None in r.values():raise ValueError("duplicate/unknown/malformed "+s)
            seen.add(s)
            if s in defer:
                if r["scope"]!="DEFER" or r["original"]=="PASS" or not r["reason"].strip():bad.append(s)
                continue
            if r["scope"]!="PASS" or r["head"]!=h or r["apk_sha256"]!=sha or not r["reason"].strip():
                bad.append(s)
                continue
            if r["original"] not in ("PASS","BLOCKED","FAIL","NOT_RUN") or (r["original"]!="PASS" and
               not r["reason"].startswith(("FishPose/","FishBody3D/","Model/"))):
                bad.append(s)
            file(r["proof"])
    bad+=sorted(set(allids)-seen)
    if bad:raise ValueError(str(len(bad))+" unresolved "+",".join(bad[:25]))
    print("STRUCTURE_ONLY • requires manual review of scope, evidence, provenance and metrics")
if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("action",choices=["init","audit"])
    ap.add_argument("private",type=Path)
    a=ap.parse_args()
    try:
        (init if a.action=="init" else audit)(a.private.resolve())
    except (ValueError,OSError,KeyError,TypeError,csv.Error) as e:
        print("UNVERIFIED",e,file=sys.stderr)
        sys.exit(2)
