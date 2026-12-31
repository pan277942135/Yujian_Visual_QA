#!/usr/bin/env python3
"""Check the public brief and optionally match a private GitHub workflow-runs response."""
import csv
import hashlib
import json
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parent
repo = "pan277942135/Yujian_App_Aistudio"

def need(ok, msg):
    if not ok:
        raise ValueError(msg)

def check():
    names = set()
    for item in (root / "SHA256SUMS").read_text().splitlines():
        digest, name = item.split("  ", 1)
        need(Path(name).name == name and name not in names, "invalid checksum entry")
        names.add(name)
        need(hashlib.sha256((root / name).read_bytes()).hexdigest() == digest, name)
    need(names == set("README.md START.txt Contract.md SourceMap.md Acceptance.md Receipt.md Cases.tsv ResultMetricParityTest.kt ledger.empty.json check.py".split()), "missing kit entries")
    data = json.loads((root / "ledger.empty.json").read_text(encoding="utf-8"))
    p = data["plan"]
    need(p["task"] == "SAVE_INPUT_FIX_01" and p["max_rounds"] == 1 and p["tier"] == "D", "plan")
    need(data["rounds"] == [] and data["issues"] == {}, "expected empty template")
    with (root / "Cases.tsv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    need([r["id"] for r in rows] == list(p["cases"]) == ["D%02d" % i for i in range(1, 10)], "IDs")
    need({r["focus"] for r in rows} == set(p["focus"]) == {"I01", "S01", "L01"}, "focus")
    for r in rows:
        key = r["id"]
        need(r["role"] == p["roles"][key], key)
        need(p["cases"][key] == r["动作"] + "。" + r["通过条件"], key)
    print("KIT_OK | 9 cases | 1 round | no Android test executed")

def receipt(sha, path):
    need(re.fullmatch("[a-f0-9]{40}", sha), "full lowercase push SHA required")
    runs = json.loads(Path(path).read_text(encoding="utf-8"))["workflow_runs"]
    matches = []
    for r in runs:
        if (r.get("head_sha") == sha and r.get("head_branch") == "main"
            and r.get("event") == "push" and r.get("name") == "Android CI"
            and str(r.get("path","")).split("@")[0] == ".github/workflows/android.yml"
            and r.get("repository",{}).get("full_name") == repo
            and isinstance(r.get("id"), int) and r.get("status")
            and r.get("html_url") == f"https://github.com/{repo}/actions/runs/{r['id']}"):
            matches.append(r)
    if not matches:
        print("CI_UNCONFIRMED")
        return 3
    for r in matches:
        print("CI_TRIGGER_CONFIRMED", json.dumps({k:r.get(k) for k in
              ("head_sha","id","html_url","event","run_attempt","status","conclusion","updated_at")}))
    return 0

if __name__ == "__main__":
    try:
        check()
        if len(sys.argv) == 3:
            sys.exit(receipt(*sys.argv[1:]))
        need(len(sys.argv) == 1, "usage: check.py [PUSH_SHA RUNS_JSON]")
    except (OSError, KeyError, ValueError, TypeError, AttributeError) as error:
        print("CHECK_ERROR", error, file=sys.stderr)
        sys.exit(2)
