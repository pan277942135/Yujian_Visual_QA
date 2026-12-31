"""05.1 numerical evidence checks, never a visual or release verdict."""
import csv,sys,math,statistics as st
from pathlib import Path
from collections import defaultdict
from itertools import product
ROOT=Path(__file__).resolve().parent
def need(ok,msg):
    if not ok:raise ValueError(msg)
def read(path):
    with open(path,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def num(row,k):
    x=float(row[k])
    need(math.isfinite(x) and x>=0,k)
    return x
def p95(a):return sorted(a)[math.ceil(.95*len(a))-1]
def check(path,frames):
    phases=('B','R1','R2')
    samples=('grass','mandarin')
    states=('cold','warm')
    flags=[];groups=defaultdict(list);machine=set();ids=set()
    for a in read(path):
        g=(a['phase'],a['sample'],a['state'])
        need(g[0] in phases and g[1] in samples and g[2] in states,g)
        need(a['device_config'].strip() and a['evidence'].strip() and a['token'].strip(),'missing identity')
        machine.add(a['device_config'])
        if frames:
            need(a['direction'] in ('open','back'),g)
            g+=(a['direction'],)
            need(g not in groups or groups[g][-1]['token']==a['token'],'one prespecified flight per group')
            n=int(a['frame']);t=num(a,'pts_ms');v=num(a,'progress')
            need(0<=v<=1 and n>=0 and a['drawn'] in ('0','1'),g)
            if groups[g]:
                old=groups[g][-1]
                need(n>int(old['frame']) and t>num(old,'pts_ms'),'check frame order')
            groups[g].append(a)
        else:
            j=int(a['pair']);need(1<=j<=5 and g+(j,) not in ids,'duplicate or invalid pair')
            ids.add(g+(j,))
            ev=[num(a,k) for k in ('tap','feedback','open','shared','owner','back','home','release')]
            tap,feedback,start,shared,owner,back,home,release=ev
            need(tap<=feedback<=owner and tap<=start<shared<owner<=back<home<=release,'event order')
            if a['mode']!='normal':flags.append((g,j,'degraded'))
            if feedback-tap>100:flags.append((g,j,'feedback>100'))
            groups[g].append([feedback-tap,shared-start,owner-shared,owner-tap,release-back,home-back])
    need(len(machine)==1,'empty or mixed environment')
    if frames:
        for g in product(phases,samples,states,('open','back')):
            rows=[r for r in groups[g] if r['drawn']=='1']
            hits=[num(r,'progress') for r in rows]
            if g[-1]=='back':hits=[1-x for x in hits]
            missing=[x for x in (0,.2,.4,.6,.85,1) if not any(abs(x-v)<=(.005 if x in (0,1) else .05)+1e-9 for v in hits)]
            if missing:flags.append((g,'missing',missing))
            if any(b+1e-4<a for a,b in zip(hits,hits[1:])):flags.append((g,'reversal'))
            print(*g,'drawn',len(rows),'missing',missing)
    else:
        names=['feedback','prepare','flight','tap_to_owner','return','back_to_home']
        for sample,state in product(samples,states):
            base=None
            for phase in phases:
                g=(phase,sample,state);a=groups[g]
                if len(a)!=5:flags.append((g,'need 5 pairs'));continue
                metrics=[(st.median(v),p95(v)) for v in zip(*a)]
                print(*g,dict(zip(names,metrics)))
                if phase=='B':base=metrics;continue
                if base is None:continue
                for k in (1,3,4,5):
                    if any(v>b for v,b in zip(metrics[k],base[k])):flags.append((g,'regression',names[k]))
                print('05 historical prepare/return target', (1262,1058) if sample=='grass' else (803,646),'check environment and comparable trace before judgment')
    print('REVIEW',flags,'Only numeric completeness. Inspect evidence separately.')
    return int(bool(flags))
if __name__=='__main__':
    if len(sys.argv)!=3 or sys.argv[1] not in ('timing','frames'):sys.exit('audit.py timing|frames file.tsv')
    try:sys.exit(check(sys.argv[2],sys.argv[1]=='frames'))
    except (KeyError,TypeError,OSError,ValueError) as e:print('INVALID',e);sys.exit(2)
