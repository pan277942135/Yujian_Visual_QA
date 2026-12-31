"""Independent scalar reference for R2. Python 3.9+, stdlib only. No APK inference."""
import argparse,csv,json,math,hashlib
from pathlib import Path
from math import sin,cos,atan2,hypot,pi,exp
ROOT=Path(__file__).resolve().parent
D=json.loads((ROOT/'Routes.json').read_text(encoding='utf-8'))
P=D['profiles']
K=D['knots']
W=D['coords']['width']
DEEP=[[t,x,h,z] for (t,x,y,z),h in zip(K['detail'],D['detailExpandedY'])]
def clip(x,a=0,b=1):return max(a,min(b,x))
def blend(a,b,u):return a+(b-a)*u
def smooth(a,b,t):
    u=clip((t-a)/(b-a));return u*u*(3-2*u)
def gate(values,t):
    a,b,c,d=values;return smooth(a,b,t)*(1-smooth(c,d,t))
def harmonic(a,b):return 2*a*b/(a+b) if a*b>0 else 0.
def curve(keys,t,loop=True):
    end=keys[-1][0];t=t%end if loop else clip(t,0,end)
    i=0
    while i<len(keys)-2 and keys[i+1][0]<t:i+=1
    a,b=keys[i:i+2]
    prev=keys[i-1] if i else (keys[-2] if loop else a)
    nxt=keys[i+2] if i<len(keys)-2 else (keys[1] if loop else b)
    h=b[0]-a[0];u=(t-a[0])/h
    l=(a[0]-prev[0] if i else end-prev[0]) or h
    r=(nxt[0]-b[0] if i<len(keys)-2 else nxt[0]) or h
    values=[]
    for j in (1,2,3):
        slope=(b[j]-a[j])/h
        m=harmonic((a[j]-prev[j])/l,slope)
        n=harmonic(slope,(nxt[j]-b[j])/r)
        values.append(a[j]+h*u*(m+u*(3*slope-2*m-n+u*(m+n-2*slope))))
    return values
def origin(fish):
    # Locked R30 reference cutouts only, never use for user input in the app.
    if fish=='grass':return W/2+378/960,16+378*977.5/960,378*948/960,0.
    return (W/2+374*(28*cos(.856)+31.5*sin(.856))/868,
            105+374*(579+28*sin(.856)-31.5*cos(.856))/868,
            374*952/868,atan2(639,554))
def phase_time(page,fish,t):
    if page=='reveal':return t
    period=K[page][-1][0]
    a,b=P[fish]['warp'];v=t%period;w=v*2*pi/period
    return v+a*sin(4*w-.35)+b*sin(7*w+.5)+.05*sin(2*w)
def position(page,fish,t,full=0.,site=0,tap=None):
    profile=P[fish];keys=K[page];reach=0.;advance=0.
    if tap and page=='detail':
        at,tx,ty,lead=tap
        reach=gate(D['tap_s']['reach'],t-at)
        advance=lead*gate(D['tap_s']['lead'],t-at)
    q=phase_time(page,fish,t+advance)
    x,y,z=curve(keys,q,page!='reveal')
    if page=='reveal':
        ox,oy,L,_=origin(fish)
        b=smooth(.54,1.78,t);out=smooth(6.42,7.22,t)
        x=blend(blend(ox,x,b),ox,out);y=blend(blend(oy,y,b),oy,out)
        L=blend(blend(L*(1+.032*exp(-((t-.74)/.153)**2)),W*(profile['rigRevealBase']+.079*z),smooth(.74,2.14,t)),L,out)
        return x,y,z,L,x,z,0.
    if page=='detail':y=blend(y,curve(DEEP,q)[1],full)
    y+=3.6*sin(.47*t)+2.2*sin(.83*t)+1.1*sin(1.14*t)+D['realmY'][site]
    a,b=profile['rigB'];L=W*(a+b*z)*(1+.055*full)
    origX,origZ=x,z
    if reach>0:
        dx=clip((tx-x)/165,-1,1);direction=curve(keys,q+.33)[0]-curve(keys,q-.33)[0]
        front=clip(.2+dx*direction*.08,.12,1)
        y+=reach*clip((ty-y)*.72,-32-46*full,32+46*full)
        z=blend(z,.97,reach*.37);x+=reach*front*dx*10
        L=blend(L,152 if fish=='mandarin' else 166,reach*.55)
    return x,y,z,L,origX,origZ,reach
def call(fish,at,x,y,full=1,site=0):
    now=position('detail',fish,at,full,site)[0]
    dx=position('detail',fish,at+.47,full,site)[0]-now
    return (at,clip(x,94,300),clip(y,260,635) if full>.5 else clip(y,162,274),.57+.55*clip((x-now)*dx/870))
def pose(page,fish,t,full=0.,site=0,tap=None):
    p=P[fish];period=K[page][-1][0]
    r,c,s=(position(page,fish,u,full,site,tap) for u in (t-.31,t,t+.31))
    speed=clip(hypot(s[0]-r[0],s[1]-r[1],72*(s[2]-r[2]))/.62/49)
    tilt=clip(atan2(r[1]-s[1],hypot(s[0]-r[0],74*(s[2]-r[2]))+.06),-.36,.36)
    yaw=atan2(88*(s[5]-r[5]),r[4]-s[4])
    active=1.
    if page=='reveal':
        f=smooth(.86,1.93,t);g=1-smooth(6.39,7.19,t)
        yaw=.23*sin((t-3.1)*1.95)*f*g
        pitch=blend(origin(fish)[3],blend(.245,-.29,smooth(3.13,5.26,t))+.043*sin(t*2.4),f*g)
        active=smooth(.5,1.72,t)*g
        omega,phase=p['revealOmega'],t
    else:
        pitch=tilt*(.16+.64*abs(cos(yaw)))
        yaw+=.28*c[6]*cos(yaw)
        omega=2*pi*p['cycles'][int(page=='detail')]/period
        phase=2*pi*t/period
    beat=0.
    for a in D['impulses_s'][page]:
        dt=t-a
        if page!='reveal':dt=(dt+period/2)%period-period/2
        beat+=exp(-(dt/p['beatSigma'])**2)
    strength=(p['amp'][0]+.23*speed+beat*p['amp'][1])*active
    wave=omega*t+.32*sin(phase*4)+.27*sin(phase*7-.6)
    return (*c[:4],yaw,pitch,speed,wave,strength,c[6])
COLUMNS='case fish ms x393 y393 zNear rigLength yaw_rad pitch_rad speed01 wave_rad swing reach'.split()
def rows(hz):
    for fish in P:
        for case,page,full,touch in [('reveal','reveal',0,None),('result','result',0,None),
           ('detail','detail',0,None),('expanded','detail',1,None),
           ('tap_front','detail',1,call(fish,12.1,123,386)),
           ('tap_behind','detail',1,call(fish,1.0,332,465))]:
            last=K[page][-1][0];t0=0
            if touch:t0=touch[0]-.5;last=touch[0]+6
            for i in range(math.ceil((last-t0)*hz-1e-8)+1):
                t=min(t0+i/hz,last)
                yield [case,fish,round(1000*t,5),*(round(x,8) for x in pose(page,fish,t,full,0,touch))]
def verify():
    for name,keys in K.items():
        assert all(a[0]<b[0] for a,b in zip(keys,keys[1:]))
        for t,*v in keys:
            assert max(abs(x-y) for x,y in zip(curve(keys,t,name!='reveal'),v))<1e-7
        if name!='reveal':
            period=keys[-1][0]
            for fish in P:
                before=pose(name,fish,period-1e-5);after=pose(name,fish,period+1e-5)
                assert max(abs(u-v) for u,v in zip(before,after))<.002
    results=[]
    for name,t0,t1,expected in [('reveal',2.1,6.3,[34.,34.]),('result',0.,4.,[32.2,30.7]),('detail',0.,4.,[34.4,34.9])]:
        for fish,target in zip(['grass','mandarin'],expected):
            v=abs(position(name,fish,t0)[0]-position(name,fish,t1)[0])/W*100
            assert round(v,1)==target,(name,fish,v,target)
            results.append([name,fish,round(v,3)])
    for fish in P:
        for tx in (62,336):
            at=1.5;touch=call(fish,at,tx,418)
            for t in (at-.4,at+6.1):
                assert pose('detail',fish,t,1,0,touch)==pose('detail',fish,t,1)
    for site in range(5):
        for fish in P:
            for page in K:
                for full in ([0,1] if page=='detail' else [0]):
                    for i in range(0,int(K[page][-1][0]*100)+1):
                        a=pose(page,fish,i*.01,full,site)
                        assert all(math.isfinite(x) for x in a) and 0<a[0]<W and 0<a[1]<872 and 0<=a[2]<=1 and a[3]>0
    print('Reference centers only, |delta x|/W in percent',results)
    print('OK: 43 knots, two loop joins per fish, 40 scene/profile/expansion combinations, touch release. No Android verdict.')
def compare(path,hz):
    tol=[.002,.25,.25,.001,.25,.003,.003,.004,.005,.005,.005]
    with open(path,encoding='utf-8-sig',newline='') as f:
        reader=csv.reader(f)
        if next(reader,None)!=COLUMNS:raise ValueError('header mismatch')
        for i,want in enumerate(rows(hz),1):
            got=next(reader,None)
            if got is None or len(got)!=len(want) or got[:2]!=want[:2]:raise ValueError(f'identity/row mismatch at {i}')
            for col,(v,q,e) in enumerate(zip(got[2:],want[2:],tol),2):
                err=float(v)-q
                if COLUMNS[col]=='yaw_rad':err=atan2(sin(err),cos(err))
                if not math.isfinite(err) or abs(err)>e:raise ValueError(f'{i} {want[:3]} {COLUMNS[col]} got {v}, expected {q}')
        if next(reader,None) is not None:raise ValueError('extra rows')
    print('OK',i,'scalar inputs. Rendered frames require independent validation.')
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--hz',choices=[10,30,60,100,120],type=int,default=30)
    ap.add_argument('--csv',type=Path);ap.add_argument('--compare',type=Path)
    ap.add_argument('--check-media',type=Path)
    args=ap.parse_args()
    if not __debug__:raise SystemExit('Use Python without optimization for verification.')
    verify()
    if args.check_media:
        for name,m in D['frozen_evidence'].items():
            data=(args.check_media/name).read_bytes()
            if len(data)!=m['bytes'] or hashlib.sha256(data).hexdigest()!=m['sha256']:raise ValueError(name)
        print('OK: all three locked media references.')
    if args.compare:compare(args.compare,args.hz)
    if args.csv:
        with args.csv.open('x',encoding='utf-8',newline='') as out:
            w=csv.writer(out);w.writerow(COLUMNS);w.writerows(rows(args.hz))
