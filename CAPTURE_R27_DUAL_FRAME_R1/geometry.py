"""Offline R27 QA geometry only. No image I/O or Android dependencies.
Python 3.8+. Run with no args to check the frozen CSV. --emit prints TSV-free CSV.
The two proof examples supply a test-only, already validated source-space union
including its margins. Android must independently validate authority and motion.
"""
import csv
import io
import math
import random
import sys
from pathlib import Path

# id, upright width and height, V left top width height, proof class
CASES = [
    ("portrait",696,928,0,0,420,704,"none"),
    ("exif6_after_rotation",696,928,0,0,420,704,"none"),
    ("exif8_after_rotation",696,928,0,0,420,704,"none"),
    ("portrait_wide_screen",3000,4000,0,100,1280,2100,"none"),
    ("portrait_asymmetric",960,1280,31,53,414,720,"none"),
    ("square",803,803,0,0,420,704,"none"),
    ("landscape",1600,1200,0,0,420,704,"none"),
    ("wide",1920,1080,0,0,420,704,"none"),
    ("extreme_wide",6000,1000,0,0,420,704,"none"),
    ("extreme_tall",900,5400,0,0,420,704,"none"),
    ("short_display",3000,4000,89,42,1304,620,"none"),
    ("mid_portrait",900,1000,0,0,420,704,"none"),
    ("mid_landscape",1200,1000,0,0,420,704,"none"),
    ("exact",420,704,0,0,420,704,"none"),
    ("exact_inset",840,1408,20,42,420,704,"none"),
    ("too_small",210,352,0,0,420,704,"none"),
    ("near_unproved",1080,1920,0,0,420,704,"none"),
    ("near_safe",1080,1920,0,0,420,704,"safe"),
    ("near_edges",1080,1920,0,0,420,704,"edges"),
    ("stale",1080,1920,0,0,420,704,"stale"),
    ("late",1080,1920,0,0,420,704,"late"),
    ("portrait_proof",696,928,0,0,420,704,"safe"),
    ("compact_exact_portrait",900,1200,0,0,420,560,"safe"),
    ("q_below",554,1000,0,0,420,700,"safe"),
    ("q_equal",555,1000,0,0,420,700,"safe"),
    ("q_above",556,1000,0,0,420,700,"safe"),
    ("fractional_ok",840,1408,0,0,420,704.25,"none"),
    ("fractional_misses_row",840,1408,0,0.35,420,704.25,"none"),
    ("short_by_row",840,1404,0,0,420,704,"none"),
    ("tall_by_row",840,1412,0,0,420,704,"none"),
    ("just_short",840,1407,0,0,420,704,"none"),
    ("just_tall",840,1409,0,0,420,704,"none"),
]

def raster(x,y,w,h):
    return tuple(math.ceil(e-.5) for e in (x,y,x+w,y+h))

def solve(W,H,L,T,A,B,proof):
    if not all(math.isfinite(z) for z in (W,H,L,T,A,B)) or min(W,H,A,B)<=0:
        raise ValueError("invalid source or viewport")
    r = W/H
    p = .89 + .01*min(1,max(0,(r-.75)/.25)) + .02*min(1,max(0,(r-1)*3))
    g = .04*min(A,B)
    k = min(p*A/W,(B-2*g)/H)
    mode = "FRAME"
    a,b = W*B,H*A
    if A<B and 4*W<3*H and W>=420 and H>=704 and min(a,b)*1000>=925*max(a,b):
        cover = max(A/W,B/H)
        # These centered unions need no translation and include the safety margin.
        fraction = .50 if proof=="safe" else 1.
        fit = min(A/W,B/H)
        dx,dy = A-W*fit,B-H*fit
        same = raster(L+dx/2,T+dy/2,W*fit,H*fit)==raster(L,T,A,B)
        if a==b or (max(dx,dy)<=.5 and same):
            mode,k = "FILL",fit
        elif proof=="safe" and fraction*W*cover<=A and fraction*H*cover<=B:
            mode,k = "FILL",cover
    w,h = k*W,k*H
    return mode,L+(A-w)/2,T+(B-h)/2,w,h

def check(row):
    _,W,H,L,T,A,B,proof = row
    mode,x,y,w,h = solve(*row[1:])
    tol = 1e-6
    assert math.isclose(w/h,W/H,rel_tol=1e-10)
    assert abs(2*(x-L)+w-A)<tol and abs(2*(y-T)+h-B)<tol
    if mode=="FRAME":
        assert w<=A*.92+tol and h<=B-.08*min(A,B)+tol
        assert x>L and y>T
    else:
        assert w>=A-.5-tol and h>=B-.5-tol
        if proof!="safe":
            assert w<=A+tol and h<=B+tol
            assert raster(x,y,w,h)==raster(L,T,A,B)
    return [*row,mode,*[format(v,".5f") for v in (x,y,w,h)]]

def generate():
    data=io.StringIO()
    writer=csv.writer(data, lineterminator="\n")
    writer.writerow("id,W,H,Vleft,Vtop,Vw,Vh,proof,mode,x,y,width,height".split(","))
    for row in CASES:
        writer.writerow(check(row))
    return data.getvalue()

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    out=generate()
    if sys.argv[1:]==["--emit"]:
        sys.stdout.write(out)
    elif len(sys.argv)==1:
        assert out==Path(__file__).with_name("vectors.csv").read_text(encoding="utf-8")
        assert solve(696,928,0,0,420,704,"none")[0]=="FRAME"
        assert abs(solve(696,928,0,0,420,704,"none")[3]-373.8)<1e-7
        assert solve(420,704,0,0,420,704,"none")[0]=="FILL"
        assert solve(840,1408,0,0,420,704.25,"none")[0]=="FILL"
        assert solve(840,1408,0,.35,420,704.25,"none")[0]=="FRAME"
        rng=random.Random(27)
        for _ in range(4096):
            check(("random",rng.randint(1,10000),rng.randint(1,10000),37,56,
                   rng.randint(100,3000),rng.randint(100,3000),"none"))
        print("OK",len(CASES),"reference rows + 4096 offline invariants. Not Android evidence.")
    else:
        raise SystemExit("python3 geometry.py [--emit]")
