#!/usr/bin/env python3
"""MC12 cross-checks, complementary to MC11 and official ledgers. Never signs a verdict."""
import csv,json,hashlib,subprocess,sys,os,re
from pathlib import Path
K=Path(__file__).resolve().parents[1]
def rows(p):
    with p.open(encoding='utf8',newline='') as f:return list(csv.DictReader(f,delimiter='\t',strict=True))
def require(x,msg):
    if not x:raise ValueError(msg)
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
    return h.hexdigest()
def distinct(r):
    ids=[x['id'] for x in r]
    require(len(ids)==len(set(ids))==21,'missing or duplicate checks')
    return set(ids)
def main(mode,mc,e):
    os.umask(0o077)
    ch=rows(K/'matrix/Checks.tsv')
    ids=distinct(ch)
    require(mode in ('init','audit','progress'),'init | progress | audit')
    def older(action):
        subprocess.run([sys.executable,str(mc/'tools/check.py'),action,str(e)],check=True)
    p=e/'cross.tsv'
    fields='id status head apk_sha256 device profile run proof first_diff result next'.split()
    if mode=='init':
        require(not e.exists(),'use a new E directory')
        older('init')
        with p.open('x',newline='') as f:
            w=csv.writer(f,delimiter='\t',lineterminator='\n')
            w.writerow(fields)
            for x in ch:w.writerow([x['id'],'NOT_RUN']+['']*(len(fields)-2))
        return
    r=rows(p)
    require(distinct(r)==ids and all(list(x)==fields and None not in x.values() for x in r),'malformed cross')
    states=['PASS','FAIL','BLOCKED','NOT_RUN']
    require(all(x['status'] in states for x in r),'invalid status')
    print({s:sum(x['status']==s for x in r) for s in states},flush=True)
    if mode=='progress':return
    def proof(rel):
        p=(e/rel).resolve()
        require(not Path(rel).is_absolute() and e in p.parents and p.is_file() and p.stat().st_size>0,'bad proof '+rel)
        return p
    b=json.loads(proof('bind.json').read_text())
    require(re.fullmatch('[0-9a-f]{40}',b['head']),'head')
    apk=sha(proof(b['apk']))
    for x in r:
        name=x['id']
        require(x['status']=='PASS' and x['head']==b['head'] and x['apk_sha256']==apk,'unresolved/mixed '+name)
        require(all(x[n].strip() for n in ('device','profile','run','result','first_diff')),'incomplete '+name)
        proof(x['proof'])
    require(len({next(x['profile'] for x in r if x['id']==n) for n in ('A1','A2','A3')})==3,'need independent profiles')
    older('audit')
    print('STRUCTURE_ONLY / human review required')
if __name__=='__main__':
    if len(sys.argv)!=4:sys.exit('evidence.py init|progress|audit MC11_DIR E_DIR')
    try:main(sys.argv[1],*[Path(x).resolve() for x in sys.argv[2:]])
    except (ValueError,KeyError,OSError,csv.Error,subprocess.CalledProcessError) as ex:
        print('UNVERIFIED',ex);sys.exit(2)
