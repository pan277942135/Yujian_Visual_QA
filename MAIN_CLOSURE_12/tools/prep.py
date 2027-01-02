#!/usr/bin/env python3
"""Read existing QA git objects. Refuse silent branch drift or a reused output path."""
from pathlib import Path
import os,sys,hashlib,subprocess
PREV='33a25dd9ec377a3a77235ac54debe39d0c8c9e1d'
BASE='77a94a69459447a97f162ed7c707fb16458df96f'
K=Path(__file__).resolve().parents[1]
def get(repo,ref,path):
    return subprocess.check_output(['git','-C',str(repo),'show',ref+':'+path])
def write(p,b):
    p.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
    with p.open('xb') as f:f.write(b)
def main(repo,out):
    os.umask(0o077)
    mc=out/'MC11'
    mc.mkdir(parents=True,exist_ok=False)
    sums=get(repo,PREV,'MAIN_CLOSURE_11/SHA256SUMS')
    for row in sums.decode().splitlines():
        sha,rel=row.split(None,1)
        if Path(rel).is_absolute() or '..' in Path(rel).parts:sys.exit('bad path')
        data=get(repo,PREV,'MAIN_CLOSURE_11/'+rel)
        if hashlib.sha256(data).hexdigest()!=sha:sys.exit('hash mismatch '+rel)
        write(mc/rel,data)
    write(mc/'SHA256SUMS',sums)
    for row in (mc/'baseline/References.tsv').read_text().splitlines():
        p,blob,size=row.split('\t')[:3]
        if p not in ['AISTUDIO_MAIN_CLOSURE_10/fixtures/'+s+'.webp' for s in ('grass','mandarin')]:continue
        b=get(repo,BASE,p)
        if len(b)!=int(size) or hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()!=blob:sys.exit('fixture mismatch')
        write(out/'F'/Path(p).name,b)
    if len(list((out/'F').glob('*.webp')))!=2:sys.exit('missing F1/F2')
    subprocess.run([sys.executable,str(mc/'tools/reference.py'),os.environ.get('ORIGINAL_ZIP') or str(repo),str(out/'R3')],check=True)
    print('Reference + F1/F2 + MC11 verified',out)
if __name__=='__main__':
    if len(sys.argv)!=3:sys.exit('prep.py QA_REPO RUN_DIR')
    main(*[Path(p).resolve() for p in sys.argv[1:]])
