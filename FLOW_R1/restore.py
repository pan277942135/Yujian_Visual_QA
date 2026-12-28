#!/usr/bin/env python3
"""Verify source files before extraction. Python 3.9+ standard library, offline."""
from pathlib import Path
from hashlib import sha256
import argparse, sys, shutil, stat, io, zipfile, json, tempfile, subprocess
base=Path(__file__).resolve().parent
def require(ok,what):
    if not ok:raise ValueError(what)
def checked_path(root,name):
    p=root/name
    require(not Path(name).is_absolute() and '..' not in Path(name).parts and '\\' not in name and root.resolve() in p.resolve().parents and not p.is_symlink(),'unsafe '+name)
    return p
def check(root):
    entries=(root/'SHA256SUMS').read_text(encoding='utf-8').splitlines()
    for line in entries:
        digest,name=line.split('  ',1)
        require(sha256(checked_path(root,name).read_bytes()).hexdigest()==digest,'sha256 '+name)
    return len(entries)
def extract(paths,digest,to):
    buf=b''.join((base/k).read_bytes() for k in paths)
    require(sha256(buf).hexdigest()==digest,'combined SHA-256 '+str(to))
    with zipfile.ZipFile(io.BytesIO(buf)) as z:
        require(sum(it.file_size for it in z.infolist())<=300*1024**2,'size')
        for it in z.infolist():
            p=checked_path(to,it.filename)
            require(not stat.S_ISLNK(it.external_attr>>16),'symlink')
            if it.is_dir():continue
            p.parent.mkdir(parents=True,exist_ok=True)
            with z.open(it) as src,p.open('xb') as f:shutil.copyfileobj(src,f)
        print(to.name,len(z.namelist()),'entries OK')
    if (to/'SHA256SUMS').exists():print(to.name,check(to),'inner digests OK')
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,default=base/'restored')
    out=ap.parse_args().out.resolve()
    n=check(base)
    require(n==38,'outer file count '+str(n))
    print('outer',n,'digests OK')
    require(not out.exists(),'destination already exists, use --out with a fresh directory')
    out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='flow-',dir=out.parent) as tmp:
        dest=Path(tmp)/'restored';m=dest/'masters';k=dest/'kit'
        extract(['Yujian_FLOW_R1_Kit.zip'],'1a0a64388c410f76f7d79b615d143a3a474bc34c7957a99915b4c0cc5bd3ba08',k)
        require((k/'Contract.md').read_bytes()==(base/'Contract.md').read_bytes(),'contract drift')
        require((k/'spec/coverage.csv').read_bytes()==(base/'Coverage.csv').read_bytes(),'matrix drift')
        extract(['upstream/Yujian_TL24_R1_Kit.zip.part%02d'%i for i in range(10)],'e44772089b2f3cfd2f719704eb79c63c650ffdbf61abbf7e4696d1ab1eb9bd30',m/'TL24')
        extract(['upstream/POND_R2.zip.%03d'%i for i in range(1,5)],'a9c9877d2251de90ba682a78d34436fd46418900605442cb662d70b8b5e76d0b',m/'POND')
        extract(['upstream/HG22.zip'],'04a5fa42cbb22cfb9bfea39b58d6c0f918c341e3e68fdeab425a9193925c4085',m/'HG22')
        print('HG22',check(m/'HG22/kit'),'inner digests OK')
        extract(['upstream/V13_1_Reference.zip'],'5882fadbf9284464ddf57da8517e811b7f1b1a6b4b92cbd3dcf99c1072119f59',m/'V131')
        extract(['prototypes/Masters.zip.%03d'%i for i in range(1,15)],'3e99ae768373efc8f19e009b5fbcd0c26ff1cffd88378172a7b9ece96c22e2cb',m/'Prototypes')
        idx=json.loads((m/'Prototypes/versions.json').read_text())
        require(len(idx)==9,'prototype count')
        for name,v in idx.items():require(sha256(checked_path(m/'Prototypes',name).read_bytes()).hexdigest()==v['included'],name)
        subprocess.run([sys.executable,str(k/'tools/check.py'),'--self-test'],check=True)
        require(not out.exists(),'destination changed')
        dest.rename(out)
    print('RESTORED',out)
if __name__=='__main__':
    try:main()
    except (OSError,ValueError,KeyError,zipfile.BadZipFile,subprocess.CalledProcessError) as e:sys.exit('RESTORE_FAILED '+str(e))
