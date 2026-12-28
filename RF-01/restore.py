"""Reassemble the original RF-01 kit locally. Python 3, standard library only."""
import hashlib
import io
from pathlib import Path
import sys
import zipfile

ROOT = Path(__file__).resolve().parent
NAME = "Yujian_RF01_Kit.zip"
CONTRACT = "Yujian_Result_Feedback_Contract.md"
EXPECTED = "d5a45d0841a3053b50a7629ad2bade2ab517f2a350f4f439112764ebac1b88ca"

def check(ok, item):
    if not ok:
        raise SystemExit("Verification failed: " + str(item))

def digest(data):
    return hashlib.sha256(data).hexdigest()

def manifest(data):
    return {name: sha for sha, name in (line.split("  ", 1) for line in data.decode("utf-8").splitlines() if line)}

def main():
    parts = manifest((ROOT / "PARTS.sha256").read_bytes())
    names = ["parts/" + NAME + ".part%02d" % n for n in range(1,5)]
    check(set(parts) == set(names), "part list")
    data = bytearray()
    for name in names:
        chunk = (ROOT / name).read_bytes()
        check(digest(chunk) == parts[name], name)
        data.extend(chunk)
    check(len(data) == 33526307 and digest(data) == EXPECTED, NAME)
    files = manifest((ROOT / "SHA256SUMS").read_bytes())
    check(files[NAME] == EXPECTED, "SHA256SUMS")
    for name in [CONTRACT, "CODEX_START.txt", "restore.py", "PARTS.sha256"]:
        check(digest((ROOT / name).read_bytes()) == files[name], name)
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        check(len(z.namelist()) == 204 and z.testzip() is None, "archive")
        check(z.read(CONTRACT) == (ROOT / CONTRACT).read_bytes(), CONTRACT)
        entries = manifest(z.read("SHA256SUMS"))
        check(set(z.namelist()) == set(entries) | {"SHA256SUMS"}, "archive manifest")
        for name, sha in entries.items():
            check(digest(z.read(name)) == sha, name)
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    folder.mkdir(parents=True, exist_ok=True)
    out = folder / NAME
    if out.exists():
        check(digest(out.read_bytes()) == EXPECTED, "existing output differs, choose another directory")
    else:
        with out.open("xb") as stream:
            stream.write(data)
    check(digest(out.read_bytes()) == EXPECTED, "readback")
    print("RF-01 OK | 204 files |", EXPECTED, "|", out.resolve())

if __name__ == "__main__":
    main()
