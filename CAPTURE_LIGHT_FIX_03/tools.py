#!/usr/bin/env python3
"""Offline material checks and receipts for CAPTURE_LIGHT_FIX_03."""
import argparse, csv, hashlib, json, math, re, statistics, struct, sys, zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parent
REPO='pan277942135/Yujian_App_Aistudio'
def need(cond,msg):
    if not cond: raise ValueError(str(msg))
def table(file):
    with (ROOT/file).open(encoding='utf8',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))
def sha(b): return hashlib.sha256(b).hexdigest()
def git(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
import base64, subprocess
def preview(out=None):
    res={'lake':'reference/lake.webp','camera':'reference/camera.webp'}
    res.update({r['id']:r['file'] for r in table('backgrounds.tsv')})
    res.update({k:'samples/'+k+'.webp' for k in ('mandarin','grass')})
    data={k:'data:image/'+p.split('.')[-1]+';base64,'+base64.b64encode((ROOT/p).read_bytes()).decode() for k,p in res.items()}
    doc=(ROOT/'reference/layout.tpl').read_text().replace('###',json.dumps(data,separators=(',',':'))).encode()
    need(sha(doc)=='261cb85801c6a1394e975ac5c65557de54c249ba65fea5ff1b260a01eba369b7','preview')
    if out:
        with out.open('xb') as f:f.write(doc)
        print(out)
def verify():
    for line in (ROOT/'SHA256SUMS').read_text().splitlines():
        h,p=line.split('  ',1)
        need((ROOT/p).resolve().is_relative_to(ROOT) and sha((ROOT/p).read_bytes())==h,p)
    cases=table('Cases.tsv')
    plan=json.loads((ROOT/'ledger.empty.json').read_text())['plan']
    need(plan['roles']=={r['id']:r['role'] for r in cases} and plan['cases']=={r['id']:r['action']+'。'+r['expect'] for r in cases} and plan['max_rounds']==2,'plan')
    need([r['id'] for r in cases]==['P%02d'%i for i in range(1,18)],'cases')
    need([r['id'] for r in table('backgrounds.tsv')]==list('ABC'),'ABC')
    for r in table('backgrounds.tsv'):
        data=(ROOT/r['file']).read_bytes()
        need(sha(data)==r['sha256'] and struct.unpack('>II',data[16:24])==(int(r['width']),int(r['height'])),r['id'])
    need([len(table(n+'.tsv')) for n in ('Protect01','Protect02','V10','report')]==[7,13,10,34],'matrix')
    preview()
    print('KIT_OK 3 originals, exact preview, 17 cases x 2. No Android signoff.')
def assets(a):
    with zipfile.ZipFile(a.apk) as z:
        for r in table('backgrounds.tsv')+table('V10.tsv'):
            p=r['path']
            member='assets/'+p.split('/assets/')[1]
            need(sha((a.repo/p).read_bytes())==r['sha256'],p)
            need(z.namelist().count(member)==1 and sha(z.read(member))==r['sha256'],member)
            print('MATCH',member)
def protect(a):
    need(re.fullmatch('[0-9a-f]{40}',a.base),'B full SHA')
    changes=[]
    for r in table('Protect01.tsv')+table('Protect02.tsv')+table('V10.tsv'):
        p=r['path']
        old=subprocess.check_output(['git','-C',str(a.repo),'rev-parse',a.base+':'+p],text=True).strip()
        if old!=r['git_blob']: print('REVIEW_UPSTREAM',p)
        if not (a.repo/p).is_file() or git((a.repo/p).read_bytes())!=old: changes.append(p)
    need(not changes,changes)
    print('PROTECTED_MATCH_B 30')
def report(a):
    with a.file.open(encoding='utf8') as f:rows=list(csv.DictReader(f,delimiter='\t'))
    want={(phase,r['id']) for phase in ('R1','R2') for r in table('Cases.tsv')}
    need(len(rows)==34 and {(r['phase'],r['id']) for r in rows}==want,'matrix')
    for phase in ('R1','R2'):
        counts=dict.fromkeys(('PASS','FAIL','BLOCKED','NOT_RUN'),0)
        for r in rows:
            if r['phase']!=phase:continue
            s=r['status']
            need(s in counts,r['id'])
            fields=['actual','delta_from_B','evidence','source_sha','apk_sha256','device'] if s in ('PASS','FAIL') else ['reason']
            if s=='FAIL':fields+=['issue','first_failure','cause']
            need(all((r.get(k) or '').strip() for k in fields),r['id']+' incomplete')
            counts[s]+=1
        print(phase,counts)
def ci(a):
    need(re.fullmatch('[0-9a-f]{40}',a.head),'full push SHA')
    data=json.loads(a.json.read_text())
    runs=data.get('workflow_runs',[]) if isinstance(data,dict) else []
    hits=[r for r in runs if r.get('head_sha')==a.head and r.get('head_branch')=='main'
          and r.get('event')=='push' and r.get('path','').split('@')[0]=='.github/workflows/android.yml'
          and r.get('repository',{}).get('full_name')==REPO and r.get('name')=='Android CI'
          and isinstance(r.get('id'),int) and r.get('html_url')==f"https://github.com/{REPO}/actions/runs/{r['id']}"]
    if not hits: print('CI_UNCONFIRMED'); return 3
    row=max(hits,key=lambda r:(r['id'],r.get('run_attempt',0)))
    print(json.dumps({k:row.get(k) for k in ('id','html_url','run_attempt','event','head_sha','status','conclusion','updated_at')}))
    if row.get('status')!='completed' or not row.get('conclusion'): return 4
    return 0 if row['conclusion']=='success' else 5
def main():
    p=argparse.ArgumentParser(description=__doc__)
    subs=p.add_subparsers(dest='cmd',required=True)
    subs.add_parser('verify')
    subs.add_parser('preview').add_argument('out',type=Path)
    s=subs.add_parser('protect');s.add_argument('repo',type=Path);s.add_argument('base')
    s=subs.add_parser('assets');s.add_argument('repo',type=Path);s.add_argument('--apk',required=True,type=Path)
    subs.add_parser('report').add_argument('file',type=Path)
    s=subs.add_parser('ci');s.add_argument('head');s.add_argument('json',type=Path)
    a=p.parse_args()
    if a.cmd=='verify':return verify()
    if a.cmd=='preview':return preview(a.out)
    return dict(protect=protect,assets=assets,report=report,ci=ci)[a.cmd](a)
if __name__=='__main__':
    try:sys.exit(main())
    except (ValueError,OSError,KeyError,zipfile.BadZipFile,subprocess.CalledProcessError) as error:
        print('ERROR',error,file=sys.stderr)
        sys.exit(2)
