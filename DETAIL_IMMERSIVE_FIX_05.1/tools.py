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
    need({'Contract.md','Acceptance.md','Delivery.md','Source.tsv','report.tsv','preview.py','tools.py','Cases.tsv','samples/grass.webp','samples/mandarin.webp','assets/water_submerged.png'}<=seen,'kit')
    v=json.loads(read('reference/version.json'))
    for f,h in [('Result04.site.avif',v['view']['sha256']),('solver.js',v['solver_sha256']),('optics.js',v['optics_sha256'])]:
        need(digest(read('reference/'+f))==h,f)
    for m in v['detail']:
        need(digest(read('reference/'+m['source']))==m['sha256'],m['source'])
    need(len(rows('Source.tsv'))==69 and len(rows('V10.tsv'))==10 and len(rows('backgrounds.tsv'))==3,'manifest')
    need({'compare_plan.py','reference/vectors.json','reference/compare.tpl','reference/Detail281-A.webp','reference/Detail281-B.webp'}<=seen,'reference')
    plan=json.loads(read('ledger.empty.json'))['plan']
    need(plan['max_rounds']==2 and plan['task']=='DETAIL_IMMERSIVE_FIX_05.1','scope')
    need({r['id']:r['role'] for r in rows('Cases.tsv')}==plan['roles'] and len(plan['roles'])==28,'matrix')
    need(len(rows('History.tsv'))==28 and len(rows('report.tsv'))==56,'history/matrix')
    need(len({r['path'] for r in rows('Source.tsv')})==69 and sum(r['mode']=='LOCK' for r in rows('Source.tsv'))==62,'scope')
    need(plan.get('prior_attempts',{}).get('D05-DIRECT')==2 and plan['prior_attempts'].get('D05-PREP')==2,'attempts')
    need({'History.tsv','audit.py','timing.tsv','frames.tsv','Scope.md','README.md','START.txt','CI.receipt.json'}<=seen,'handoff')
    print('KIT_OK',len(seen),'plan',digest(json.dumps(plan,sort_keys=True,separators=(',',':')).encode()))
def protect(a):
    need(ishex(a.base,40),'B SHA')
    def git(*args):return subprocess.check_output(['git','-C',str(a.repo),*args],text=True).strip()
    bad=[];edits=[]
    for r in rows('Source.tsv'):
        p=r['path'];old=git('rev-parse',a.base+':'+p)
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
        ref=read('assets/water_submerged.png')
        matches=[m.filename for m in z.infolist() if m.filename.startswith(('assets/','res/')) and m.file_size==len(ref) and z.read(m)==ref]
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
    print('REPORT_COMPLETE · structure only')
def measure(a):
    from PIL import Image,ImageChops,ImageStat
    ims=[Image.open(p).convert('RGB') for p in [a.before,a.after]]
    x,y,r,b=map(int,a.roi.split(','));box=(x,y,r,b);w,h=ims[0].size
    need(ims[1].size==(w,h) and 0<=x<r<=w and 0<=y<b<=h,'size/ROI')
    keep=Image.new('L',(w,h),255)
    if a.ignore:
        m=Image.open(a.ignore).convert('L');need(m.size==keep.size,'mask')
        keep=m.point(lambda v:0 if v else 255)
    mask=keep.crop(box);n=mask.histogram()[255];need(n>0,'empty')
    imgs=[im.crop(box) for im in ims]
    def pixels(im):return im.get_flattened_data() if hasattr(im,"get_flattened_data") else im.getdata()
    def share(im):
        return 100*sum(1 for (r,g,b),k in zip(pixels(im),pixels(mask)) if k and max(abs(r-201),abs(g-249),abs(b-246))<=9)/n
    p,q=map(share,imgs)
    print(json.dumps(dict(roi=box,n=n,before=p,after=q,delta_pp=q-p,alarm=abs(q-p)>5,mae_rgb=ImageStat.Stat(ImageChops.difference(*imgs),mask).mean)))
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
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='cmd',required=True)
    sub.add_parser('verify')
    s=sub.add_parser('protect');s.add_argument('repo',type=Path);s.add_argument('base')
    s=sub.add_parser('assets');s.add_argument('apk',type=Path)
    s=sub.add_parser('report');s.add_argument('file',type=Path)
    s=sub.add_parser('ci');s.add_argument('head');s.add_argument('json',type=Path)
    s=sub.add_parser('measure');s.add_argument('before');s.add_argument('after');s.add_argument('roi');s.add_argument('--ignore')
    a=p.parse_args()
    return dict(verify=verify,protect=protect,assets=assets,report=report,measure=measure,ci=ci)[a.cmd](a)
if __name__=='__main__':
    try:sys.exit(main())
    except (KeyError,OSError,ValueError,subprocess.CalledProcessError,zipfile.BadZipFile,ImportError) as e:
        print('ERROR',e,file=sys.stderr);sys.exit(2)
