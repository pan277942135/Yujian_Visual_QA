"""Validate the reference, then audit one attempt of observed path positions. No Android or visual PASS."""
import csv, json, math, sys
from pathlib import Path
v=json.loads((Path(__file__).parent/'reference/vectors.json').read_text())
def need(ok,reason):
    if not ok:raise ValueError(reason)
def integral(u):
    result=0
    for (a,x),(b,y) in zip(v['pace'],v['pace'][1:]):
        z=max(0,min(1,(u-a)/(b-a)))
        result+=(b-a)*(x*z+(y-x)*(z**3-.5*z**4))
    return result
def frac(u):return integral(u)/integral(1)
def check():
    need(v['startsMs']==[4395,4515] and v['durationMs']==[750,820],'timing')
    need([sum(x['batch']==b for x in v['petals']) for b in range(3)]==[86,76,56],'petals')
    need(len(v['times'])==31,'frames')
    for table in v['samples']:
        need(len(table)==101,'missing vector')
        for i,(u,q,b,x,y) in enumerate(table):
            need(abs(u-i/100)<1e-7 and abs(q-frac(u))<1e-6,'timing curve')
            if i:need(b>table[i-1][2],'nonmonotone')
    print('REFERENCE_OK',[(i,round(100*frac(i/100),2)) for i in (20,40,60,80,100)])
def audit(file):
    with open(file,encoding='utf8') as f:rows=list(csv.DictReader(f,delimiter='\t'))
    need(len(set(r['attempt'] for r in rows))==1 and rows[0]['attempt'].strip(),'one attempt per file')
    need({r['color'] for r in rows}=={'cyan','gold'},'two fish')
    for j,c in enumerate(['cyan','gold']):
        data=[r for r in rows if r['color']==c]
        pts=[]
        for r in data:
            a=list(map(float,(r[k] for k in ('frame','pts_ms','local_ms','x','y'))))
            need(all(map(math.isfinite,a)) and r['evidence'].strip(),'nonfinite or no evidence')
            need(not pts or all(a[i]>pts[-1][i] for i in range(3)),'out of order')
            pts.append(a)
        start=v['startsMs'][j];dur=v['durationMs'][j]
        need(len(pts)>=15 and abs(pts[0][2]-start)<=36 and abs(pts[-1][2]-start-dur)<=36,c+' insufficient coverage')
        arc=[0.]
        for a,b in zip(pts,pts[1:]):
            need(max(b[1]-a[1],b[2]-a[2])<=52,c+' missing frames')
            arc.append(arc[-1]+math.hypot(b[3]-a[3],b[4]-a[4]))
        need(arc[-1]>0,c+' no travel')
        for target in [.2,.4,.6,.8]:
            i=min(range(len(pts)),key=lambda i:abs((pts[i][2]-start)/dur-target))
            u=(pts[i][2]-start)/dur;ratio=arc[i]/arc[-1]
            need(abs(u-target)<.046,c+' missing point')
            print(c,'u',round(u,4),'measured',round(ratio,4),'target',round(frac(u),4))
            need(abs(ratio-frac(u))<=.05,c+' arc mismatch')
        print(c,'travel px',round(arc[-1],1))
    print('NUMERIC_ONLY. Check scale, visibility, curvature and imagery separately.')
if __name__=='__main__':
    try:
        check()
        if len(sys.argv)>1:audit(sys.argv[1])
    except (KeyError,IndexError,OSError,ValueError) as e:
        sys.exit('REVIEW '+str(e))
