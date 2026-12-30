"""Offline pack consistency only. No Android build, product pass or budget authorization."""
import csv
import hashlib
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parent

def ensure(ok, message):
    if not ok:
        raise SystemExit(message)

def read(name):
    return (root/name).read_text(encoding="utf-8")

def rows(file, key, count):
    items = list(csv.DictReader(read(file).splitlines(), delimiter="\t"))
    ensure(len(items) == count, file)
    for i, row in enumerate(items, 1):
        ensure(None not in row and all(v and v.strip() for v in row.values()), file)
        expected = f"V{i:02}" if key == "V" else f"D{i}"
        ensure(row["id"] == expected, f"{file} {expected}")
    return items

files = {"START.txt", "README.md", "Contract.md", "SourceMap.md", "Persistence.md",
         "Acceptance.md", "Cases.tsv", "DecisionVectors.tsv", "ledger.empty.json", "check.py"}
manifest = {}
for line in read("SHA256SUMS").splitlines():
    sha, name = line.split("  ", 1)
    ensure(name in files and name not in manifest, "bad manifest")
    ensure(hashlib.sha256((root/name).read_bytes()).hexdigest() == sha, name)
    manifest[name] = sha
ensure(files == set(manifest), "manifest incomplete")
for name in files:
    if name.endswith(".md"):
        for target in re.findall(r"\]\(([^)]+)\)", read(name)):
            ensure(target.startswith("https://") or target in files, target)
data = json.loads(read("ledger.empty.json"))
p = data["plan"]
ensure(not data["issues"] and not data["rounds"] and p["task"] == "R29_FISH_ASSET", "initial ledger")
ensure(p["tier"] == "D" and p["policy_version"] == "1.0", "plan")
cases = rows("Cases.tsv", "D", 8)
vectors = rows("DecisionVectors.tsv", "V", 28)
ensure(p["cases"] == {c["id"]:c["goal"] for c in cases}, "case mismatch")
ensure(p["roles"] == {c["id"]:c["role"] for c in cases}, "role mismatch")
ensure(set(p["focus"]) == {c["focus"] for c in cases}, "scope mismatch")
ensure(set(p["roles"].values()) == {"positive","negative","adjacent"}, "roles")
ensure(set(p["cases"]) == {v["case"] for v in vectors}, "vector mapping")
for v in vectors:
    b, motion, base = v["B"], v["motion"], v["base"]
    valid = (b == "YES" and motion in ("L1","L2","L3","L4") and base == "KEEP") or (
        b == "NO" and motion in ("LOCAL","NONE") and base == "REJECT") or (
        b == "RETRY" and motion == "NONE" and base in ("KEEP","REVIEW","PENDING"))
    ensure(valid, v["id"])
# The audited V1.0 validator includes its implicit default in the digest. Live Main controls the actual budget.
key = hashlib.sha256(json.dumps(dict(p, max_rounds=3), sort_keys=True, separators=(",", ":")).encode()).hexdigest()
ensure(key in read("Acceptance.md"), "unexpected plan SHA")
print("PACK_OK 8 cases, 28 vectors. Android NOT_RUN. plan_sha256=" + key)
