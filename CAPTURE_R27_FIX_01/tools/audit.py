"""Offline replay of the *archived* R1 tables. Never assigns a phone route."""
import csv
import hashlib
import io
import re
import sys
from pathlib import Path
from collections import Counter

BLOBS = {
    "measurements.csv": "20c702f586ab216f6a31a9ed63530c2f3f59685f",
    "cohort.csv": "5fcf14581c89816098857d7a4705abec1fb8c47b",
    "paired.csv": "25d2b05cc6b8263969c1b6b00dd1877eff3736f2",
    "geometry.csv": "b1842fec8d9f6088d2116c7afc3f4d09b635e5b7",
}

def require(ok, why):
    if not ok:
        raise SystemExit(why)

def rows(folder, name, key, select):
    raw = (folder/name).read_bytes()
    oid = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    require(oid == BLOBS[name], f"Different archive {name} {oid}. Use git show at pinned SHA.")
    items = [r for r in csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))) if select(r)]
    result = {r[key]: r for r in items}
    require(len(items) == len(result), name+" duplicate key")
    return result

def extract(s, k):
    m = re.search(r"(?:^|\s)"+k+r"=([^\s]+)",s)
    return m[1] if m else ""

def run(path):
    fixed = rows(path, "paired.csv","id",lambda r:r["fixedCohort"]=="1")
    prior = rows(path, "cohort.csv","case",lambda r:True)
    tables = [rows(path, n+".csv","sample",lambda r:r["side"]=="after")
              for n in ("measurements","geometry")]
    require(len(fixed)==13, "cohort")
    counts, routes, blockers, sizes = Counter(), Counter(), Counter(), Counter()
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow("case predeclared base current role prep heading trunk exterior remaining residual mesh motion plan_px logged_layout max_corner_delta_px route_check action_check".split())
    for k,p in fixed.items():
        m,g = [d[k] for d in tables]
        r = m["route"]
        require(p["candidateRoute"] == r == g["route"], k+" route mismatch")
        h = g["direction"]
        delta = ""
        if p["candidateAck"]=="1":
            counts["ack"] += 1
            routes[r]+=1
            counts["same"] += int(p["baseRoute"]==r and p["candidateCondition"]==p["baseCondition"])
            counts["action_blocked"] += int(p["routeCheck"]=="PASS" and p["actionCheck"]=="BLOCKED")
            if m["motion"]=="PHOTO":
                blockers[m["prep"] if m["role"]=="PREPARING" else m["role"]] += 1
            corners = re.findall(r"(?:before|after)=Rect\.fromLTRB\(([^)]*)\)",g["projection"])
            if len(corners)==2:
                a,b = ([float(t) for t in v.split(",")] for v in corners)
                require(len(a)==len(b)==4,k+" rectangle")
                delta = round(max(abs(x-y) for x,y in zip(a,b)),1)
                if delta>1:
                    sizes[extract(g["projection"],"projection")]+=1
            else:
                counts["missing_projection"]+=1
        writer.writerow([k,prior[k]["movementEligible"],p["baseRoute"],r,m["role"],m["prep"],
                         extract(h,"pose"),extract(h,"trunk"),extract(h,"exterior"),
                         extract(g["repair"],"remaining"),extract(h,"residual"),m["mesh"],
                         m["motion"],m["deltaPx"],m["layout"],delta,p["routeCheck"],p["actionCheck"]])
    require(counts==dict(ack=12,same=12,action_blocked=12,missing_projection=3),str(counts))
    require(routes==dict(A=1,E=1,D=7,F_LOCAL=3),str(routes))
    require(blockers==dict(BODY_UNSAFE=5,BODY_PARTIAL=2,BODY_CLIPPED=2,CONTACT_REMAINS=1),str(blockers))
    require(sizes==dict(FILL=5,FRAME=4),str(sizes))
    for v in (counts,routes,blockers,sizes):
        print(dict(v),file=sys.stderr)

if __name__=="__main__":
    run(Path(sys.argv[1]))
