"""Validate kit integrity and per-round bookkeeping, never visual correctness."""
from pathlib import Path
import csv, hashlib, re, sys
from collections import Counter

BASE = Path(__file__).resolve().parent
IDS = [f"X{n:02}" for n in range(1, 15)]
def require(cond, why):
    if not cond:
        raise SystemExit("INVALID: " + why)

def read_table(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    require([r.get("id") for r in rows] == IDS, "expected X01 through X14 once in order")
    require(all(None not in r and all(v and v.strip() for v in r.values()) for r in rows), "empty or extra fields")
    return rows

manifest = {}
for line in (BASE / "SHA256SUMS").read_text().splitlines():
    digest, name = line.split("  ", 1)
    require(Path(name).name == name and name not in manifest, "invalid path")
    require(hashlib.sha256((BASE / name).read_bytes()).hexdigest() == digest, name)
    manifest[name] = digest
require(set(manifest) == {"README.md","Contract.md","Source.md","Review.md","Cases.tsv","START.txt","Round.md","Results.tsv","check.py"}, "inventory")
cases = read_table(BASE / "Cases.tsv")
require(all(r["priority"] in {"P0","P1"} for r in cases), "priority")
rows = read_table(Path(sys.argv[1]) if len(sys.argv) == 2 else BASE / "Results.tsv")
require(len(sys.argv) <= 2, "usage: python3 check.py [round.tsv]")
hashes = set()
for row in rows:
    k, status, sha = row["id"], row["status"], row["apk_sha256"]
    require(status in {"PASS","FAIL","NOT_RUN","BLOCKED"}, k + " status")
    if status in {"PASS","FAIL"}:
        require(row["evidence"].strip() != "-", k + " missing evidence")
        if k != "X01" or sha != "GIT":
            require(re.fullmatch("[0-9a-f]{64}", sha), k + " missing APK digest")
            hashes.add(sha)
    if status != "PASS":
        require(row["reason"].strip() != "-" and row["next_action"].strip() != "-", k + " missing explanation")
require(len(hashes) <= 1, "different APKs in one round")
print("KIT_FORMAT_OK", dict(Counter(r["status"] for r in rows)), "No functional or visual sign-off.")
