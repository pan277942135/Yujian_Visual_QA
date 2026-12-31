#!/usr/bin/env python3
"""Read-only checks for FISH_SWIM_FIX_02. No Android execution or automatic signoff."""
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
def verify():
    names=set()
    for row in (ROOT/'SHA256SUMS').read_text().splitlines():
        digest,name=row.split('  ',1)
        p=ROOT/name
        need(p.resolve().is_relative_to(ROOT) and name not in names and sha(p.read_bytes())==digest,name)
        names.add(name)
    need(names==set('README.md Contract.md Acceptance.md SourceMap.md Samples.md Receipt.md START.txt Samples.sha256 Cases.tsv V10.tsv Protect01.tsv tools.py track.csv ledger.empty.json report.tsv samples/grass.webp samples/mandarin.webp'.split()),'payload')
    for row in (ROOT/'Samples.sha256').read_text().splitlines():
        h,p=row.split('  ',1)
        need(p in names and sha((ROOT/p).read_bytes())==h,p)
    ledger=json.loads((ROOT/'ledger.empty.json').read_text())
    p=ledger['plan']
    cases=table('Cases.tsv')
    need(p['max_rounds']==2 and p['tier']=='C' and not ledger['issues'] and not ledger['rounds'],'plan')
    need([c['id'] for c in cases]==['T%02d'%i for i in range(1,15)],'case order')
    need(p['roles']=={c['id']:c['role'] for c in cases} and p['cases']=={c['id']:c['action']+'。'+c['expect'] for c in cases},'cases')
    pairs=table('V10.tsv')
    need(len(pairs)==10 and len({r['sha256'] for r in pairs})==10,'10 unique files')
    ids={'r262_'+i for i in ('valley','alpine','reeds','lotus','moon')}
    for role,suffix,w,h in [('Reveal','',1024,1536),('BFace','_b',1254,1254)]:
        rows=[r for r in pairs if r['role']==role]
        need({r['id'] for r in rows}=={i+suffix for i in ids},role)
        for r in rows:
            need((int(r['width']),int(r['height']))==(w,h) and r['path'].endswith('_'+role+'.png'),r['path'])
    need(len(table('Protect01.tsv'))==7,'01')
    print('KIT_OK 2 originals, 5 pairs indexed, 14 cases, 2 phases. No device or CI conclusion.')
def assets(a):
    package=zipfile.ZipFile(a.apk) if a.apk else None
    try:
        for r in table('V10.tsv'):
            name=r['path']
            b=(a.repo/name).read_bytes()
            need(sha(b)==r['sha256'] and git(b)==r['git_blob'] and len(b)==int(r['bytes']),name)
            need(b[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',b[16:24])==(int(r['width']),int(r['height'])),name)
            if package:
                key=name.removeprefix('app/src/main/')
                need(package.namelist().count(key)==1 and sha(package.read(key))==r['sha256'],key)
            print('OK',r['id'],r['sha256'])
    finally:
        if package: package.close()
def protect(a):
    changed=[]
    for r in table('Protect01.tsv'):
        path=r['path']
        actual=git((a.repo/path).read_bytes()) if (a.repo/path).is_file() else 'MISSING'
        if actual!=r['git_blob']: changed.append((path,actual))
    print(json.dumps(changed) if changed else '01_BASELINE_MATCH')
    return 2 if changed else 0
def motion(a):
    w,h,e=a.width,a.handoff,a.epsilon
    need(all(map(math.isfinite,(w,h,e))) and w>0 and h>4720 and e>=0,'width, handoff, epsilon')
    with a.track.open(encoding='utf8',newline='') as f:
        data=csv.DictReader(f)
        need(data.fieldnames==(ROOT/'track.csv').read_text().strip().split(','),'header')
        frames=[]
        for row in data:
            s,t,x,y,l,angle,r,err=[None if k=='heading_deg' and not v else float(v) for k,v in row.items()]
            need(all(math.isfinite(v) for v in (s,t,x,y,l,r,err)) and l>0 and err>=0,'finite positive geometry')
            need(angle is None or math.isfinite(angle),'angle')
            if 4720<=s<h:
                if frames: need(t>frames[-1][1] and s>=frames[-1][0],'time order')
                frames.append((s,t,x,y,l,angle,r,err))
    need(len(frames)>=10,'insufficient frames')
    def net(rows): return math.dist(rows[0][2:4],rows[-1][2:4])/w
    directed=all(p[5] is not None for p in frames)
    need(directed or all(p[5] is None for p in frames),'missing heading samples')
    def steps(rows):
        for p,q in zip(rows,rows[1:]):
            ang=math.radians(q[5])
            yield (q[2]-p[2])*math.cos(ang)+(q[3]-p[3])*math.sin(ang)
    windows=[]
    for i in range(5):
        group=[p for p in frames if i<=5*(p[0]-4720)/(h-4720)<i+1]
        need(len(group)>=2,'insufficient window '+str(i+1))
        tail=[p[6] for p in group]
        windows.append(dict(n=len(group),net_W=net(group),forward_W=sum(steps(group))/w if directed else None,
                            tail_pp_px=max(tail)-min(tail),L_W=statistics.median(p[4] for p in group)/w))
    gaps=[q[1]-p[1] for p,q in zip(frames,frames[1:])]
    L=statistics.median(p[4] for p in frames if .2<=(p[0]-4720)/(h-4720)<.8)
    print(json.dumps(dict(net_W=net(frames),mid_L_W=L/w,forward_W=sum(steps(frames))/w if directed else None,
          backward_steps_over_noise=sum(v < -2*e for v in steps(frames)) if directed else None,
          max_error_px=max(p[7] for p in frames),max_gap_ms=max(gaps),late_tail_floor_px=max(3,.015*L,2*e),
          first_S=frames[0][0],last_S=frames[-1][0],windows=windows,signoff='MANUAL_REQUIRED'),indent=2))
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
    sub=p.add_subparsers(dest='command',required=True)
    sub.add_parser('verify')
    for k in ['assets','protect']:
        s=sub.add_parser(k); s.add_argument('repo',type=Path)
        if k=='assets': s.add_argument('--apk',type=Path)
    s=sub.add_parser('motion'); s.add_argument('track',type=Path)
    for k in ('width','epsilon'): s.add_argument('--'+k,required=True,type=float)
    s.add_argument('--handoff',type=float,default=7280)
    s=sub.add_parser('ci'); s.add_argument('head'); s.add_argument('json',type=Path)
    a=p.parse_args()
    verify()
    if a.command!='verify':
        return dict(assets=assets,protect=protect,motion=motion,ci=ci)[a.command](a)
if __name__=='__main__':
    try: sys.exit(main())
    except (ValueError,OSError,TypeError,KeyError,zipfile.BadZipFile,struct.error) as err:
        print('CHECK_ERROR',err,file=sys.stderr);sys.exit(2)
