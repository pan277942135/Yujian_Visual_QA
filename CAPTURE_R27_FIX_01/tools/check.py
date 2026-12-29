"""Screen evidence cross-check, one successful attempt/viewport per JSON.
Input comes from real draw receipts AND separate screen tracking. See Tools.md.
A successful check is a necessary subset of the contract, not an acceptance.
"""
import argparse
import json
import math
import re
import statistics
import sys
from pathlib import Path

def need(flag, msg):
    if not flag:
        raise ValueError(msg)

def scalar(v):
    need(type(v) in (int,float) and math.isfinite(v), "non-finite number")
    return v

def vec(v,n):
    need(type(v) is list and len(v)==n, "vector shape")
    return tuple(map(scalar,v))

def box(v):
    x,y,r,b=vec(v,4)
    need(r>x and b>y, "empty box")
    return x,y,r,b

def extent(v):
    return max(v)-min(v)

def changed(a,b):
    return max(abs(x-y) for x,y in zip(a,b))

def check(d):
    for k,n in [("tree",40),("apk",64),("video",64),("receipts",64),("prelabel",64)]:
        need(bool(re.fullmatch("[a-f0-9]{"+str(n)+"}",d[k])),k+" id")
    owner=d["owner"]
    need(isinstance(owner,str) and owner.strip(), "identity")
    mode=d["expected"]
    need(mode in {"FULL","DRIFT","STILL","PHOTO","H"}, "prelabel")
    combos={"FULL":{"SWIM"}, "DRIFT":{"DRIFT"}, "STILL":{"STILL"}, "PHOTO":{"PHOTO"}, "H":{"PHOTO"}}
    need(d["actual"] in combos[mode], "prelabel/route")
    screen_w,screen_h=vec(d["screen"],2)
    need(screen_w>0 and screen_h>0, "viewport")
    need(d["ack"]==1 and d["duplicates"]==0 and d["stale"]==0, "handoff")
    run=d["frames"]
    need(len(run)>=10 and len(run)==d["presented"], "frame census")
    lastpts=-1
    lasts=-1e12
    reference=None
    maxdelta=0
    phase=set()
    sampled=[]
    visible=[]
    for index,f in enumerate(run):
        need(f["owner"]==owner and f["seq"]==index, f"identity/sequence {index}")
        pts,s=scalar(f["pts_ms"]),scalar(f["s"])
        need(pts>=0 and pts>lastpts and s>=lasts and s<7280, f"time {index}")
        lastpts,lasts=pts,s
        phase.add("early" if s<720 else "edge" if s<2220 else "wave" if s<3420 else "later")
        need(type(f["photo"]) is bool and type(f["primary"]) is bool,"visibility")
        if f["photo"]:
            need(f["layout"] in {"FRAME","FILL"}, "frame type")
            # Upright source corners projected into physical pixels before localized water effects.
            geom=vec(f["quad"],8)+box(f["clip"])+(scalar(f["radius"]),)
            q=geom[:8]
            need(q[2]>q[0] and q[5]>q[3] and geom[-1]>=0, "invalid geometry")
            if reference is None:
                reference=(f["layout"],geom)
            need(f["layout"]==reference[0], f"layout changed {index}")
            maxdelta=max(maxdelta,changed(reference[1],geom))
            need(maxdelta<=1.0, f"photo changed vs first frame {index}: {maxdelta:.3f}px")
            visible.append(s)
        else:
            need(s>=2300 and mode not in ("PHOTO","H"),f"photo missing {index}")
        if mode in ("PHOTO","H"):
            need(not f["primary"],f"unsafe detachment {index}")
        if s>=4720 and mode in ("FULL","DRIFT","STILL"):
            need(not f["photo"] and f["primary"],f"detachment/occlusion {index}")
            x,y=vec(f["core"],2)
            dx,dy=vec(f["heading"],2)
            length=scalar(f["length"])
            residual=scalar(f["tail"])
            l,t,r,b=box(f["body"])
            need(0<=l<=x<=r<=screen_w and 0<=t<=y<=b<=screen_h and length>0, "bounds")
            need(abs(math.hypot(dx,dy)-1)<.02, "heading norm")
            need(math.dist((x,y),vec(f["render_core"],2))<=2.0, f"screen/mesh {index}")
            sampled.append((s,x,y,dx,dy,length,residual))
    need(run[0]["photo"] and run[0]["s"]<=0 and lasts>=7200 and len(phase)==4, "phase coverage")
    need(min(visible)<=0 and max(visible)>=2200, "first/last photo")
    result=dict(owner=owner,prelabel=mode,frames=len(run),max_photo_delta_px=maxdelta)
    if sampled:
        need(len(sampled)>=12 and sampled[0][0]<4900 and sampled[-1][0]>=7200, "motion endpoints")
        need(max(b[0]-a[0] for a,b in zip(sampled,sampled[1:]))<=250, "motion gap")
        chunks={min(4,int((p[0]-4720)/512)) for p in sampled}
        need(len(chunks)==5, "motion windows")
        length=statistics.median(p[5] for p in sampled)
        amp=extent([p[6] for p in sampled])
        x0,y0=sampled[0][1:3]
        shift=math.dist((x0,y0),sampled[-1][1:3])
        excursion=max(math.dist((x0,y0),p[1:3]) for p in sampled)
        signed=[]
        for a,b in zip(sampled,sampled[1:]):
            signed.append((b[1]-a[1])*a[3]+(b[2]-a[2])*a[4])
        result.update(displacement_px=round(shift,2),forward_px=round(sum(signed),2),
                      tail_range_px=round(amp,2),body_px=round(length,2))
        # Screen-track noise band. Geometric simulations still require positive forward motion.
        if mode=="FULL":
            need(shift>=.05*screen_w and sum(signed)>=.05*screen_w and min(signed)>=-2,"insufficient/reverse travel")
            need(max(abs(p[4]) for p in sampled)<=.20,"post-turn axis")
        if mode=="DRIFT":
            need(excursion<=max(2,.02*length), "whole image moved")
        if mode=="STILL":
            need(excursion<=2 and amp<=2, "unexpected motion")
        if mode in ("FULL","DRIFT"):
            floor=max(3,.015*length)
            need(amp>=floor,"no visible nonrigid tail")
            signs=[]
            for p in sampled:
                z=p[6]
                if abs(z)<floor*.20:
                    continue
                sign=1 if z>0 else -1
                if not signs or signs[-1]!=sign:
                    signs.append(sign)
            need(len(signs)>=3,"no tail reversal cycle")
    return result

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("attempt",nargs="+",type=Path)
    bad=0
    for path in parser.parse_args().attempt:
        try:
            data=json.loads(path.read_text("utf-8"))
            print("CHECKED_SUBSET",path,json.dumps(check(data),ensure_ascii=False))
        except (ValueError,KeyError,TypeError,IndexError,OverflowError,OSError) as e:
            print("REJECT",path,str(e),file=sys.stderr)
            bad=1
    sys.exit(bad)
