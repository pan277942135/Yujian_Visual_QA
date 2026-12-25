#!/usr/bin/env python3
"""Recover the exact frozen R24 HTML, locally or from a pinned GitHub commit."""
import argparse, hashlib, json, pathlib, re, urllib.request, os, tempfile

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("--ref", help="fetch missing parts and manifest from this exact 40-character GitHub commit SHA")
p.add_argument("--output", type=pathlib.Path, default=pathlib.Path("Yujian_V24_Visual_Demo_R24.html"))
args=p.parse_args()
root=pathlib.Path(__file__).resolve().parent
base="https://raw.githubusercontent.com/pan277942135/Yujian_Visual_QA/"
if args.ref and not re.fullmatch(r"[a-f0-9]{40}",args.ref):
    p.error("--ref must be an exact 40-character commit SHA")
def load(name):
    path=root/name
    if path.is_file():
        return path.read_bytes()
    if not args.ref:
        raise SystemExit(f"Missing local {name}; download all parts or use --ref")
    url=base+args.ref+"/R24_Demo/"+name
    with urllib.request.urlopen(url,timeout=120) as reply:
        return reply.read()
def verify(data, size, sha, name):
    if len(data)!=size or hashlib.sha256(data).hexdigest()!=sha:
        raise SystemExit(f"Integrity check failed: {name}")
m=json.loads(load("manifest.json"))
if (m["filename"],m["bytes"],m["sha256"])!=("Yujian_V24_Visual_Demo_R24.html",29530024,"434f3b7c102d56703b9f62b3fc2b0e7ddc2006ef22e7a87f3e892b9fd8f7a524"):
    raise SystemExit("Unexpected manifest identity")
chunks=[]
for part in m["parts"]:
    data=load(part["file"])
    verify(data,part["bytes"],part["sha256"],part["file"])
    chunks.append(data)
    print("verified",part["file"])
html=b"".join(chunks)
verify(html,m["bytes"],m["sha256"],m["filename"])
out=args.output.resolve()
if out.exists():
    if out.read_bytes()!=html:
        raise SystemExit(f"Refusing to overwrite a different file: {out}")
else:
    with tempfile.NamedTemporaryFile(dir=out.parent,delete=False) as tmp:
        tmp.write(html)
        temp=tmp.name
    os.replace(temp,out)
print("RESTORE_OK",out)
print("bytes",len(html))
print("SHA256",hashlib.sha256(html).hexdigest())
