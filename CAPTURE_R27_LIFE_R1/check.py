"""Offline contract checks only. No device, app, photos, credentials or network."""
import csv
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def require(ok, message):
    if not ok:
        raise ValueError(message)


def table(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def close(a, b):
    return abs(float(a) - b) < 0.0000011


def smooth(t):
    x = min(1, max(0, t))
    return x * x * (3 - 2 * x)


def check_clock():
    # A deliberately constrained numerical witness for the unmodified implementation.
    stops = [360,720,915,1220,1690,1720,1820,1970,2205,2220,2290,2300,
             2420,2900,3022,3420,3600,3860,4080,4120,4170,4450,4720,4810]
    rows = table("Turn.csv")
    s = debt = wall = last = 0
    angle = 0.0
    held = None
    n = 0
    while wall < 4608:
        wall += 16
        debt += 16
        advance = min(debt, 48, stops[0] - s)
        s += advance
        debt = min(16, debt - advance)
        if s == stops[0]:
            stops.pop(0)
        if s <= 3860:
            continue
        target = math.pi / 2 * smooth((s - 4080) / 640)
        delta = target - angle
        limit = min(wall - last, 48) * 0.00371 + 0.0001
        if abs(delta) <= limit:
            last, angle, held = wall, target, None
            mode = "TRACKING"
        else:
            if held is None:
                held = s
            mode = "REUSE" if s - held < 120 else "IN_PLACE"
        if wall >= 4432:
            data = [wall, s, debt, target, delta, limit]
            row = rows[n]
            require(row["mode"] == mode and all(close(row[k], v) for k, v in
                    zip(list(row)[:6], data)), f"turn at {wall}")
            n += 1
    require(len(rows) == n == 12 and held == 4476 and mode == "IN_PLACE", "turn witness")


def check_reference():
    rows = table("Reference.csv")
    keys = [int(r["S_ms"]) for r in rows]
    expected = set(range(3860, 7281, 20)) | {4120,4450,4476,4604,4810,5048,5613,6010,6450,7030}
    require(keys == sorted(expected) and len(rows) == 181, "sample times")
    for r, s in zip(rows, keys):
        require(all(math.isfinite(float(x)) for x in r.values()), "finite")
        require(close(r["core_ms"], 2550+3000*smooth((s-3860)/3420)), "rig time")
        w = .84-.47*smooth((s-3860)/220)
        require(close(r["main_orient_box_W"], w), "box")
        require(close(r["main_orient_x_W"], .5-.15*smooth((s-4720)/2560)), "advance")
    late = [r for s,r in zip(keys,rows) if 6450 <= s < 7280]
    for name, target in [("tip_normal_W", .0886), ("main_orient_tip_normal_W", .01415)]:
        values = [float(r[name]) for r in late]
        require(abs(max(values)-min(values)-target)<.00006, "late flex")
    require(close(rows[-1]["chord_W"], .566777), "rig chord")


def main():
    files = set()
    for record in (ROOT / "SHA256SUMS").read_text().splitlines():
        digest, path = record.split("  ")
        require(Path(path).name == path and path not in files, "manifest path")
        require(hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==digest, path)
        files.add(path)
    require(files == {"START.txt","Contract.md","Diagnosis.md","Acceptance.md",
                      "Plan.json","Reference.csv","Turn.csv","check.py"}, "manifest")
    x = json.loads((ROOT / "Plan.json").read_text(encoding="utf-8"))
    p = x["plan"]
    require(not x["rounds"] and not x["issues"] and p["max_rounds"] == 1 and
            p["tier"] == "C" and p["policy_version"] == "1.0" and
            set(p["cases"]) == set(p["roles"]) == {"C1","C2","C3","C4","C5"}, "plan")
    check_clock()
    check_reference()
    print("OK: 8 file hashes, empty C plan, 181 reference samples, 12 clock rows. No product test or authorization.")


if __name__ == "__main__":
    main()
