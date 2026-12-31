"""Compare ONLY the same-input test output, never production records with different boxes."""
import json,sys,math
from pathlib import Path
v=json.loads((Path(__file__).parent/'reference/vectors.json').read_text())
if len(sys.argv)==2 and sys.argv[1]=='--expected':
 print(json.dumps([dict(sample=r['sample'],mode=k,**{x:r[k][x] for x in ('level','p','s','x','y','cover')}) for r in v for k in ('o','noBox')],indent=2))
 sys.exit()
if len(sys.argv)!=2:sys.exit('usage: python3 compare_plan.py --expected | actual.json')
a=json.loads(Path(sys.argv[1]).read_text())
if len(a)!=4:sys.exit('expected 4 records')
bad=[]
for r in v:
 for k in ('o','noBox'):
  b=[t for t in a if t['sample']==r['sample'] and t['mode']==k]
  if len(b)!=1:sys.exit('missing or duplicate vector')
  t=b[0];e=r[k];vals=[t[f] for f in ('p','s','x','y','cover')]
  if not all(math.isfinite(x) for x in vals) or t['s']<=0 or not 0<t['cover']<=1:sys.exit('invalid vector')
  delta=max(abs(e[f]-t[f]) for f in ('x','y','p'))
  for f,d in [('x','w'),('y','h')]:delta=max(delta,abs(e[f]-t[f]+(e['s']-t['s'])*r[d]))
  ok=e['level']==t['level'] and delta<=2 and abs(e['cover']-t['cover'])<=.005
  print(r['sample'],k,t['level'],'maxDelta393',round(delta,4),'PASS' if ok else 'FAIL')
  if not ok:bad.append((r['sample'],k))
sys.exit(int(bool(bad)))
