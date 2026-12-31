"""Read-only integrity check and startup inventory. Does not fetch or edit the app."""
import argparse, csv, hashlib, json, subprocess, sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
arg=argparse.ArgumentParser()
arg.add_argument('--repo',type=Path)
arg.add_argument('--ref',default='refs/remotes/origin/main')
a=arg.parse_args()
def check(ok,why):
 if not ok: raise SystemExit('INVALID '+why)
def rows(name):
 with (root/name).open(encoding='utf8') as f:return list(csv.DictReader(f,delimiter='\t'))
def data(name):return json.loads((root/name).read_text())
def digest(file):return hashlib.sha256(file.read_bytes()).hexdigest()
for line in (root/'SHA256SUMS').read_text().splitlines():
 h,f=line.split('  ',1)
 check((root/f).is_file() and digest(root/f)==h,f)
for f,h in [('Frozen','454e51f14005e77ed17b0f9210d3e3ae60a960b4dda37a7a7f76805ad93d5f8b'),('1_Continuous','c765df7e4d5d6553184039524a1ef66b85c92381cfefc2f68b48811d14cb4c92')]:
 check(digest(root/'reference'/('Yujian_Home_R2_'+f+'.html'))==h,f)
for m in rows('assets/media/media.tsv'):check(digest(root/'assets/media'/m['name'])==m['sha256'],m['name'])
cases=rows('Cases.tsv')
plan=data('ledger.empty.json')['plan']
check(len(cases)==len(plan['roles'])==20 and plan['roles']=={x['ID']:x['role'] for x in cases},'plan')
frames=rows('data/frames.tsv')
check(len(set(x['key'] for x in frames))==62 and all((root/x['file']).exists() for x in frames),'frames')
tr=data('data/trace.json')
check(len(tr['leap'])==289 and len(tr['patrol'])==1081,'clock')
for k,v in tr['patrol'][0].items():check(abs(tr['leap'][-1][k]-v)<.00001,'join '+k)
check(len(tr['contacts'])==6,'cases')
for row in tr['contacts']:
 t=[row[k]['q'] for k in ['lift','fling','fall','slap']]
 check(0<t[0]<t[1]<t[2]<t[3]<4.8,'contact')
print('Verified reference data and sampling. Android acceptance pending.')
if a.repo:
 def git(*args):
  return subprocess.check_output(['git','-C',str(a.repo),*args],text=True).strip()
 b=git('rev-parse','--verify',a.ref+'^{commit}')
 print('issue',data('data/baseline.json')['issue_sha'],'execution',b,'checkout',git('rev-parse','HEAD'))
 counts={}
 for r in rows('Source.tsv'):
  hit=git('ls-tree',b,'--',r['path'])
  actual=hit.split()[2] if hit else '-'
  status='SAME' if actual==r['git_blob'] else 'MOVED_OR_MISSING' if not hit else 'REVIEW'
  counts[status]=counts.get(status,0)+1
  print(status,r['mode'],actual,r['path'],sep='\t')
 print(counts)
 if len(counts)>1 or not counts.get('SAME'):print('Review changed anchors against latest Main. Never reset to issue SHA.')
