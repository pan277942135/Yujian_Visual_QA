"""Compare independently computed Pose R1 Kotlin predictions with the frozen RGBA oracle."""
import csv,math,sys,collections

def table(path):
    with open(path,encoding='utf-8-sig',newline='') as f:
        result={}
        for r in csv.DictReader(f,delimiter='\t'):
            if not r['key'] or r['key'] in result:raise ValueError('missing or duplicate key')
            result[r['key']]=r
    return result

def vector(r,prefix):
    x,y=r[prefix+'x'],r[prefix+'y']
    if x==y=='':return None
    a=(float(x),float(y))
    if not abs(math.hypot(*a)-1)<0.002:raise ValueError('unit vector required')
    return a

def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def delta(x,y):return abs((x-y+180)%360-180)
def diff(a,b):return abs(math.degrees(math.atan2(cross(a,b),dot(a,b))))

def check(g,p):
    if g['rgba_sha256']!=p['rgba_sha256']:return 'input bytes'
    h,d=vector(p,'h'),vector(p,'d')
    side=int(p['dir'])
    if (d is None)!=(p['turn_deg']=='') or (d is None)!=(side==0):return 'missing or fabricated side'
    if h is None:return 'skip' if d is None else 'dorsal without head'
    ref=(float(g['eye_x'])-float(g['tail_x']),float(g['eye_y'])-float(g['tail_y']))
    back=(float(g['dorsal_x'])-float(g['tail_x']),float(g['dorsal_y'])-float(g['tail_y']))
    if dot(h,ref)<=0:return 'reverse'
    gh=vector(g,'h')
    if gh is None or diff(h,gh)>0.5:return 'head delta'
    if d is None:return 'headOnly'
    if side not in (-1,1) or side*cross(ref,back)>=0 or side*cross(h,d)>=0:return 'belly'
    gd=vector(g,'d')
    if gd is None or diff(d,gd)>0.5 or abs(dot(h,d))>.002:return 'dorsal delta'
    angle=float(p['turn_deg'])
    if not math.isfinite(angle) or abs(angle)>180.001:return 'invalid angle'
    expected=math.degrees(math.atan2(-side*h[1],side*h[0]))
    if delta(angle,expected)>.5 or delta(angle,float(g['turn_deg']))>.5:return 'turn delta'
    return 'correct'

def main(gold,actual):
    truth,pred=table(gold),table(actual)
    if len(truth) not in (5,1600) or truth.keys()!=pred.keys():raise ValueError('invalid key set or size')
    failures=[];counts=collections.Counter()
    for k,g in truth.items():
        state=check(g,pred[k]);counts[state]+=1
        if state!=g['out']:failures.append([k,state,g['out']])
    print('rows',len(pred),'states',dict(counts),'mismatches',len(failures))
    for row in failures:print(*row,sep='\t')
    return int(bool(failures))
if __name__=='__main__':
    try:sys.exit(main(*sys.argv[1:]))
    except (ValueError,KeyError,TypeError,OSError) as exc:print('INVALID',exc);sys.exit(2)
