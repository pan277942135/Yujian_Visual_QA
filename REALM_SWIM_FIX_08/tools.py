"""Local kit, protected files, samples, results and exact Android CI receipt checks."""
from pathlib import Path
import argparse,csv,hashlib,json,re,subprocess,sys,zipfile
ROOT=Path(__file__).resolve().parent
REPO='pan277942135/Yujian_App_Aistudio'
def need(v,m):
    if not v:raise ValueError(str(m))
def rows(f):
    with (ROOT/f).open(encoding='utf8',newline='') as src:return list(csv.DictReader(src,delimiter='\t'))
def digest(b):return hashlib.sha256(b).hexdigest()
def read(f):return (ROOT/f).read_bytes()
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def ishex(x,n):return bool(re.fullmatch('[0-9a-f]{'+str(n)+'}',x or ''))
def verify(a):
    lines=read('SHA256SUMS').decode().splitlines()
    seen=set()
    for line in lines:
        h,p=line.split('  ',1)
        need(p not in seen and not Path(p).is_absolute() and '..' not in Path(p).parts and digest(read(p))==h,p)
        seen.add(p)
    need({'Contract.md','Pose.md','Investigation.md','Delivery.md','Acceptance.md','History.tsv','tools.py','tools/compare.py','tools/motion.py','tools/pair.py','pose/results.json','pose/oracle.tsv','pose/R1.html','pose/FishPose.js','pose/smoke/oracle.tsv','Cases.tsv','evidence/06-review.mp4','Source.tsv','README.md','CI.receipt.json','START.txt'}<=seen,'kit')
    plan=json.loads(read('ledger.empty.json'))['plan']
    need(plan['max_rounds']==2 and plan['task']=='REALM_SWIM_FIX_08' and plan['tier']=='D','scope')
    cases=rows('Cases.tsv')
    need({r['id']:r['role'] for r in cases}==plan['roles'] and len(plan['roles'])==len(cases)==36,'matrix')
    need({r['id']:r['route']+'。'+r['expected'] for r in cases}==plan['cases'],'cases')
    need(len(rows('Source.tsv'))==258 and len(rows('V10.tsv'))==10 and len(rows('backgrounds.tsv'))==3 and len(rows('History.tsv'))==10,'manifest')
    need(len(rows('report.tsv'))==72,'report size')
    need(digest(read('pose/FishPose.js'))=='00ce999a56b223d59b95532072059a047c9332851eb1924f2d4b24e688c30481','frozen JS')
    need(digest(read('pose/results.json'))=='5c1979c63e87b97634c07042463d1a174c174a4832674b41674178f4f8a309ba','frozen data')
    import gzip
    ref={r['key']:r for r in rows('pose/oracle.tsv')}
    need(len(ref)==1600 and len(rows('pose/smoke/oracle.tsv'))==5,'oracle count')
    for i,batch in enumerate(json.loads(read('pose/results.json'))):
        for j,entry in enumerate(batch):
            row=ref[f'{i}_{j:03d}']
            need(all(str(entry[k])==row[k] for k in ('id','out','dir','stress','mirror','angle')),row['key'])
    for r in rows('pose/smoke/oracle.tsv'):
        k=r['key']
        b=gzip.decompress(read(f'pose/smoke/{k}.rgba.gz'))
        need(ref[k]==r and digest(b)==r['rgba_sha256'] and len(b)==4*int(r['n'])**2,k)
    print('KIT_OK',len(seen),'files',len(rows('Source.tsv')),'tracked paths')
def protect(a):
    def git(*args):return subprocess.check_output(['git','-C',str(a.repo),*args],text=True).strip()
    bad=[];edits=[]
    for r in rows('Source.tsv'):
        p=r['path']
        try:old=git('rev-parse','--verify',a.base+':'+p)
        except subprocess.CalledProcessError:
            bad.append(('BASE_PATH_MISSING',p));continue
        if old!=r['git_blob']:print('REVIEW_UPSTREAM',p)
        file=a.repo/p
        if not file.is_file() or blob(file.read_bytes())!=old:
            if r['mode']=='LOCK' or not file.is_file():bad.append(p)
            else:edits.append((r['mode'],p))
    for r in rows('V10.tsv')+rows('backgrounds.tsv'):
        path=a.repo/r['path']
        if not path.exists() or digest(path.read_bytes())!=r['sha256']:bad.append(r['path'])
    print('MANUAL_HUNK_REVIEW',edits)
    print('ALL_CHANGES_VS_B',git('diff','--name-status',a.base,'--'),git('ls-files','--others','--exclude-standard'))
    need(not bad,bad)
    print('LOCKED_FILES_OK. Inspect all changes and function boundaries separately.')
def assets(a):
    with zipfile.ZipFile(a.apk) as z:
        for r in rows('V10.tsv')+rows('backgrounds.tsv'):
            member='assets/'+r['path'].split('/assets/')[1]
            need(z.namelist().count(member)==1 and digest(z.read(member))==r['sha256'],member)
        forbidden={digest(p.read_bytes()) for p in (ROOT/'samples').iterdir() if p.is_file()}
        sizes={p.stat().st_size for p in (ROOT/'samples').iterdir() if p.is_file()}
        for zinfo in z.infolist():
            name=zinfo.filename
            need('REALM_SWIM_FIX_08/' not in name and not name.endswith(('FishPose.js','R1.html','pair-labels.json','06-review.mp4','.rgba.gz')),name)
            if zinfo.file_size in sizes:need(digest(z.read(zinfo)) not in forbidden,name)
        ref_sha='6735a8bf64b67a8992dd83e4f2fcaa4c7c2f3fc416baa285ad72740ff43027e6'
        matches=[m.filename for m in z.infolist() if m.filename.startswith(('assets/','res/')) and m.file_size==189638 and digest(z.read(m))==ref_sha]
        need(len(matches)==1,('need exactly one original water texture',matches))
        print('ASSETS_OK 10+3+1',matches[0])
def report(a):
    data=rows(a.file.resolve());cases=rows('Cases.tsv')
    want={(t,r['id']) for t in ['R1','R2'] for r in cases}
    need(len(data)==len(want) and {(r['phase'],r['id']) for r in data}==want,'matrix')
    for t in ('R1','R2'):
        counts=dict.fromkeys(['PASS','FAIL','BLOCKED','NOT_RUN'],0)
        for r in data:
            if r['phase']!=t:continue
            key=t+'/'+r['id'];s=r['status'];need(s in counts,key)
            fields=['reason','evidence'] if s in ('BLOCKED','NOT_RUN') else ['device','route','sample','actual','delta_from_B','evidence']
            if s in ('PASS','FAIL'):
                need(ishex(r['source_sha'],40) and ishex(r['patch_sha256'],64) and ishex(r['apk_sha256'],64),key+' hashes')
            if s=='FAIL':fields+=['issue','first_failure','cause']
            if t=='R2':fields+=['change']
            need(all((r[k] or '').strip() for k in fields),key+' incomplete')
            counts[s]+=1
        print(t,counts)
    for row in data:
        if row['phase']=='R1':
            after=next(b for b in data if b['phase']=='R2' and b['id']==row['id'])
            print(row['id'],row['status'],'->',after['status'],row['issue'] or '-',after['issue'] or '-')
    print('REPORT_COMPLETE · structure only')
def ci(a):
    name,workflow={'android':('Android CI','android.yml'),'admission':('control-plane-admission','control-plane-admission.yml')}[a.kind]
    need(re.fullmatch('[0-9a-f]{40}',a.head),'full push SHA')
    data=json.loads(a.json.read_text())
    runs=data.get('workflow_runs',[]) if isinstance(data,dict) else []
    hits=[r for r in runs if r.get('head_sha')==a.head and r.get('head_branch')=='main'
          and r.get('event')=='push' and r.get('path','').split('@')[0]=='.github/workflows/'+workflow
          and r.get('repository',{}).get('full_name')==REPO and r.get('name')==name
          and isinstance(r.get('id'),int) and r.get('html_url')==f"https://github.com/{REPO}/actions/runs/{r['id']}"]
    if not hits: print('CI_UNCONFIRMED'); return 3
    row=max(hits,key=lambda r:(r['id'],r.get('run_attempt',0)))
    print(json.dumps({k:row.get(k) for k in ('id','html_url','run_attempt','event','head_sha','status','conclusion','updated_at')}))
    if row.get('status')!='completed' or not row.get('conclusion'): return 4
    return 0 if row['conclusion']=='success' else 5
def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='cmd',required=True)
    sub.add_parser('verify')
    s=sub.add_parser('protect');s.add_argument('repo',type=Path);s.add_argument('base')
    s=sub.add_parser('assets');s.add_argument('apk',type=Path)
    s=sub.add_parser('report');s.add_argument('file',type=Path)
    s=sub.add_parser('ci');s.add_argument('kind',choices=('android','admission'));s.add_argument('head');s.add_argument('json',type=Path)
    a=p.parse_args()
    return dict(verify=verify,protect=protect,assets=assets,report=report,ci=ci)[a.cmd](a)
if __name__=='__main__':
    try:sys.exit(main())
    except (TypeError,KeyError,OSError,ValueError,subprocess.CalledProcessError,zipfile.BadZipFile,ImportError) as e:
        print('ERROR',e,file=sys.stderr);sys.exit(2)
