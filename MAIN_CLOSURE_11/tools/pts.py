"""List presented video frame timestamps without sampling or interpolation."""
import subprocess, argparse, json, csv, sys
from decimal import Decimal as D

p=argparse.ArgumentParser()
p.add_argument("video")
p.add_argument("t0_ms",type=D,help="absolute PTS of a real event, in ms")
p.add_argument("--max-gap",type=D,default=D("33.4"))
a=p.parse_args()
r=json.loads(subprocess.check_output(["ffprobe","-loglevel","error","-select_streams","v:0",
    "-show_frames","-show_entries","frame=pts_time,best_effort_timestamp_time","-of","json",a.video]))
w=csv.writer(sys.stdout,delimiter="\t",lineterminator="\n")
w.writerow(["n","pts_ms","relative_ms","gap_ms","flag"])
prev=None
missing=False
if not r["frames"]:
    raise SystemExit("no frames")
for i,row in enumerate(r["frames"]):
    if "pts_time" not in row:
        w.writerow([i,row.get("best_effort_timestamp_time","NA")+"s","","","NO_PTS"])
        missing=True
        continue
    t=D(row["pts_time"])*1000
    d=t-prev if prev is not None else None
    flag="START" if d is None else "NON_MONOTONIC" if d<=0 else "GAP" if d>a.max_gap else ""
    w.writerow([i,t,t-a.t0_ms,"" if d is None else d,flag])
    prev=t
    missing |= flag in ("NON_MONOTONIC","GAP")
sys.exit(2 if missing else 0)
