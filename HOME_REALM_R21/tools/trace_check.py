"""Compare normalized sampled motion values, never score visual quality or business success."""
import json,sys,csv,math
from pathlib import Path
ref=json.loads((Path(__file__).resolve().parents[1]/'data/trace.json').read_text())
keys=['x','y','w','angle','yaw','phase']
def expected(ms):
 seq=ref['leap'] if ms<=4800 else ref['patrol']
 k=(ms if ms<=4800 else ms-4800)*.06
 i=int(k);j=min(i+1,len(seq)-1)
 return {n:seq[i][n]+(seq[j][n]-seq[i][n])*(k-i) for n in keys}
if len(sys.argv)!=2:sys.exit('python tools/trace_check.py drawn.tsv  (ms x y w angle yaw phase, tab-separated)')
r=list(csv.DictReader(open(sys.argv[1]),delimiter='\t'))
assert len(r)>1 and all(k in r[0] for k in keys+['ms'])
last=-1;times=[];errors={k:[] for k in keys}
for row in r:
 t=float(row['ms'])
 if not last<t<=22800 or t<0:sys.exit('nonmonotonic or invalid elapsed')
 last=t
 if t<1290:continue
 times.append(t)
 v=expected(t)
 for k in keys:
  d=float(row[k])-v[k]
  if not math.isfinite(d):sys.exit('nonfinite pose')
  if k=='angle':d=(d+180)%360-180
  if k in ('yaw','phase'):d=(d+math.pi)%(math.pi*2)-math.pi
  errors[k].append((abs(d),t))
if len(times)<2:sys.exit('need at least two actual poses after launch')
print('samples',len(times),'range_ms',times[0],times[-1],'largest_gap_ms',max(y-x for x,y in zip(times,times[1:])))
for k,e in errors.items():print(k,'p95_abs,max_abs,at_ms',round(sorted(e)[math.ceil(.95*len(e))-1][0],5),*max(e))
print('Join observed' if any(4750<=t<4800 for t in times) and any(4800<=t<4850 for t in times) else 'MISSING JOIN')
print('Raw pose deltas only. Inspect actual displayed pixels, markers and frame intervals separately.')
