"""Read-only structural checks. No network, device, product, ledger or test operations."""
import csv
import hashlib
import itertools
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def require(ok, label):
    if not ok:
        raise SystemExit("INVALID KIT: " + str(label))

def load(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as f:
        lines = list(csv.reader(f))
    require(lines and len(lines[0]) > 1, name)
    require(all(len(row) == len(lines[0]) for row in lines[1:]), name)
    return lines[1:]

manifest = {}
for raw in (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
    digest, name = raw.split("  ", 1)
    require(re.fullmatch(r"[a-zA-Z0-9_.-]+", name) and name not in manifest, name)
    require((ROOT / name).is_file() and not (ROOT / name).is_symlink(), name)
    require(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name)
    manifest[name] = digest
for name in ("START.txt", "README.md", "Contract.md", "Runbook.md", "Motion.md",
             "QA.md", "UIUX.md", "References.md", "Plan.json", "Report.md", "check_kit.py"):
    require(name in manifest, name)
for name in manifest:
    if name.endswith(".md"):
        for link in re.findall(r"\]\(([^)]+)\)", (ROOT / name).read_text(encoding="utf-8")):
            if not link.startswith(("https://", "#")):
                require(link.split("#")[0] in manifest, (name, link))
p = json.loads((ROOT / "Plan.json").read_text(encoding="utf-8"))
planned = p["tasks"]
require([s["id"] for s in planned] == ["T1","T2","T3","T4"], "task order")
require([s["max_rounds"] for s in planned] == [3,3,3,5] and p["max_new_rounds"] == 14, "round limits")
require(p["prior"]["R1_used"] == 1 and p["prior"]["immutable"] and p["prior"]["carry_failure_gate_counts"], "R1")
require(p["target_branch"] == "main" and not p["release"] and not p["auto_merge"], "scope")
require(planned[1]["quick_minutes"] == 20 and planned[1]["phase_order"] == list(range(1,8)), "phases")
require(len(planned[3]["round_focus"]) == 5 and planned[3]["priority"] == ["P0","P1","P2","P3"], "T4")
rows = {}
for task in planned:
    for name, n in task["matrices"].items():
        require(name in manifest and name not in rows, name)
        rows[name] = a = load(name)
        require(n == len(a) == len({r[0] for r in a}) and all(r[0].strip() for r in a), name)
require(len(rows) == 10, "matrix count")
for name, prefix, start, n, width in [
        ("T1.csv","C",1,320,3), ("OfflinePairs.csv","O",1,12,2),
        ("Save16.csv","SAVE",1,16,2), ("Register24.csv","REG-",0,24,2),
        ("Result40.csv","R",1,40,2), ("OOB15.csv","W",1,15,2)]:
    require([r[0] for r in rows[name]] == [prefix + str(i).zfill(width) for i in range(start,start+n)], name)
require([(r[1],r[5]) for r in rows["FiveFish.csv"]] ==
        [(i,"SWIM") for i in ("A01","A02","A04","A05")] + [("A12","IN_PLACE")], "fish seeds")
require(Counter(r[1] for r in rows["HomeDetail74.csv"]) == {"首页":38,"详情":28,"跨页":8}, "HD")
require({int(r[1]) for r in rows["T2.csv"]} == set(range(1,8)), "QA index")
require(Counter(r[1] for r in rows["UIUX52.csv"]) == {"B01":3,"B02":3,"S01":15,"O01":24,"GUARD":7}, "UIUX")
require({(r[1],r[3]) for r in rows["OOB15.csv"]} == set(itertools.product(
        ["鲈鱼","鳜鱼","草鱼"], ["溪谷天光","雪峰蓝湖","芦湾落金","荷塘听雨","月照石潭"])), "OOB")
require({tuple(r[1:5]) for r in rows["Save16.csv"]} == set(itertools.product(
        ["guest","signed_in"], ["first","later"], ["HOME","MEMORY"], ["both","none"])), "save variants")
for r in rows["Save16.csv"]:
    first = r[1:4] == ["guest","first","HOME"]
    require(r[5:] == ["1", "home" if r[3] == "HOME" else "saved_detail",
                       "top_once" if first else "none", "490" if first else "320"], r[0])
print("KIT_OK", len(manifest), "files /", len(rows), "matrices / 3+3+3+5. No product tests executed.")
