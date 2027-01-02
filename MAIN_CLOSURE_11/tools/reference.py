"""Materialize the exact, pre-existing R3 pack from a QA clone or an archive."""
from pathlib import Path
import hashlib, io, subprocess, sys, zipfile, json

BASE="77a94a69459447a97f162ed7c707fb16458df96f"
ROOT=Path(__file__).resolve().parents[1]
def need(check, msg):
    if not check:
        raise SystemExit(msg)
def verify(path):
    html=list(path.rglob("reference/Yujian_Home_R3.html"))
    need(len(html)==1,"missing or ambiguous master")
    h=html[0]
    expected=json.loads((ROOT/"frozen/baseline.json").read_text())["html_sha256"]
    need(hashlib.sha256(h.read_bytes()).hexdigest()==expected,"HTML mismatch")
    p=h.parents[1]
    need((p/"Compare.html").is_file(),"missing Compare.html")
    ids=[s.split("\t")[0] for s in (ROOT/"frozen/frames.tsv").read_text().splitlines()[1:]]
    need(len(set(ids))==77,"invalid manifest")
    for i in ids:
        need((p/"frames"/(i+".jpg")).read_bytes()[:2]==b"\xff\xd8","invalid frame "+i)
    return p
def main(src,dst):
    need(not dst.exists(),"select an unused private destination")
    b=(subprocess.check_output(["git","-C",str(src),"show",BASE+":HOME_REALM_R3.zip"])
       if src.is_dir() else src.read_bytes())
    need(len(b)==11063740 and hashlib.sha1(b"blob 11063740\0"+b).hexdigest()=="d082cda50d9c508b90ffd809dd6d54bb45955f3c","archive mismatch")
    print("R3 archive SHA256",hashlib.sha256(b).hexdigest())
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        for item in z.infolist():
            f=Path(item.filename)
            need(not f.is_absolute() and ".." not in f.parts and "\\" not in item.filename,"invalid path")
        dst.mkdir(mode=0o700,parents=True)
        z.extractall(dst)
    print("R3 master + 77 keys", verify(dst))
if __name__=="__main__":
    if len(sys.argv)!=3:
        raise SystemExit("reference.py QA_CLONE_OR_ZIP NEW_DIRECTORY")
    main(*map(Path,sys.argv[1:]))
