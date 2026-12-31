"""B-side only. One independent real-screen track per file, in physical pixels. Does not grade visual quality."""
import csv,math,sys,statistics,json

def run(path,kind):
    lo,hi={'slender':(.38,.44),'deep':(.34,.40)}[kind]
    with open(path,encoding='utf-8-sig',newline='') as s:rows=list(csv.DictReader(s,delimiter='\t'))
    if not rows:raise ValueError('no track')
    f=[];refs=set()
    for r in rows:
        p=r['phase']
        if p not in ('enter','near','far','turn'):raise ValueError('phase')
        if not r['frame_ref'] or r['frame_ref'] in refs:raise ValueError('unique actual frame references required')
        refs.add(r['frame_ref'])
        a=[float(r[k]) for k in ('ms','w','h','x','y','hx','hy','length','clearance')]
        if not all(math.isfinite(v) for v in a):raise ValueError('nonfinite')
        t,w,h,x,y,u,v,L,c=a
        if min(w,h,L)<=0 or not (0<=x<=w and 0<=y<=h) or abs(math.hypot(u,v)-1)>.01:raise ValueError('geometry')
        if f and (w!=f[0][1] or h!=f[0][2] or not 0<t-f[-1][0]<=250):raise ValueError('viewport, order or gap >250 ms')
        f.append((t,w,h,x,y,u,v,L/w,c,p))
    if f[0][0]!=0 or f[-1][0]<15000:raise ValueError('need 0..15000 ms or longer')
    first=next(i for i,z in enumerate(f) if z[-1]!='enter')
    if any(z[-1]=='enter' for z in f[first:]) or f[first][-1]!='near':raise ValueError('expected enter then near')
    start=f[first][0];bad=[]
    if start>2500:bad.append('settle')
    if min(z[8] for z in f)<0:bad.append('clip')
    if not lo<=f[first][7]<=hi:bad.append('initial length')
    for phase,low,high in [('near',lo,hi),('far',.28,.34)]:
        sizes=[z[7] for z in f if z[-1]==phase]
        if sizes and not low<=statistics.median(sizes)<=high:bad.append(phase+' median size')
    if sum(b[0]-a[0] for a,b in zip(f[first:],f[first+1:]) if 'turn' in (a[-1],b[-1]))>.35*(f[-1][0]-start):bad.append('excess turn')
    # Adjacent stable keyframes, linear overlap with the first 4 seconds. Excluding a turn never extends the time window.
    advance=total=stable=reverse=0.;windows=[]
    for i,a in enumerate(f[first:-1],first):
        b=f[i+1];dt=b[0]-a[0]
        if a[-1]=='turn' or b[-1]=='turn':continue
        u,v=a[5]+b[5],a[6]+b[6];n=math.hypot(u,v)
        if n<1:raise ValueError('jump in stable heading')
        dx,dy=b[3]-a[3],b[4]-a[4]
        ds=(dx*u+dy*v)/n/w
        advance+=ds*max(0.,min(1.,(start+4000-a[0])/dt))
        total+=ds;stable+=dt
        if ds<-.003:reverse+=dt
        j=i+1
        while j<len(f) and f[j][0]-a[0]<2000 and f[j][-1]!='turn':j+=1
        if j<len(f) and f[j][-1]!='turn':
            ax,ay=f[j][3]-a[3],f[j][4]-a[4]
            windows.append((a[0],(ax*a[5]+ay*a[6])/w,math.hypot(ax,ay)/w))
    if not windows:raise ValueError('no measurable stable 2 s window')
    if advance<.20-1e-8:bad.append('first4')
    if any(ds<.02-1e-8 for _,ds,_ in windows):bad.append('stalled or lateral 2s')
    if reverse:bad.append('inspect reverse samples')
    return dict(issues=bad,settled_ms=start,first4_along_w=round(advance,5),stable_ms=stable,
                total_along_w=round(total,5),reverse_candidate_ms=reverse,worst_2s=min(windows,key=lambda z:z[1]))
if __name__=='__main__':
    try:
        r=run(*sys.argv[1:]);print(json.dumps(r,ensure_ascii=False));sys.exit(int(bool(r['issues'])))
    except (ValueError,TypeError,OSError,KeyError,StopIteration) as e:print('INSUFFICIENT',e);sys.exit(2)
