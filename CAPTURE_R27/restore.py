#!/usr/bin/env python3
"""Restore CAPTURE_R27 from a pinned QA checkout or a known 40-character QA commit."""
from pathlib import Path
import argparse,hashlib,json,re,zipfile,urllib.request,os,shutil,tempfile,time
from concurrent.futures import ThreadPoolExecutor
os.umask(0o077)
ap=argparse.ArgumentParser()
ap.add_argument('--ref',help='QA Git commit, required only for network retrieval')
ap.add_argument('--out',required=True,type=Path)
args=ap.parse_args()
root=Path(__file__).resolve().parent
def must(v,msg):
 if not v:raise ValueError(str(msg))
if args.ref:must(re.fullmatch('[0-9a-f]{40}',args.ref),'Expected 40 hex digits')
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
 return h.hexdigest()
def local(base,name):
 p=base/name
 must(not Path(name).is_absolute() and '..' not in Path(name).parts and not p.is_symlink() and base.resolve() in p.resolve().parents and '\\' not in name,name)
 return p
def take(item):
 name,digest=item
 p=local(root,name)
 if p.is_file() and (not digest or sha(p)==digest):return p
 must(args.ref and name!='restore.py' and not p.exists(),'Missing or changed file: '+name)
 p.parent.mkdir(parents=True,exist_ok=True)
 url='https://raw.githubusercontent.com/pan277942135/Yujian_Visual_QA/'+args.ref+'/CAPTURE_R27/'+name
 for attempt in range(3):
  tmp=None
  try:
   with tempfile.NamedTemporaryFile(dir=p.parent,delete=False) as f:
    tmp=Path(f.name)
    with urllib.request.urlopen(url,timeout=90) as r:shutil.copyfileobj(r,f)
   must(sha(tmp)==digest,name)
   os.replace(tmp,p);return p
  except Exception:
   if tmp:tmp.unlink(missing_ok=True)
   if attempt==2:raise
   time.sleep(attempt+1)
sums=take(('SHA256SUMS','ccc5a5edd98f3cc9a7cc0d9ba2c5c1c7d8756fc6bac3d8b76c1bdad830711e6e')).read_text().splitlines()
inputs={n:h for h,n in (t.split('  ',1) for t in sums)}
with ThreadPoolExecutor(4) as pool:list(pool.map(take,inputs.items()))
expected=json.loads((root/'artifacts.json').read_text())
out=args.out.resolve()
must(not out.exists() or (out.is_dir() and not any(out.iterdir())), 'Use a new output directory')
out.mkdir(parents=True,exist_ok=True)
for stem,count in [('Kit',9),('R27',23)]:
 target=out/(stem+'.zip')
 with target.open('xb') as dest:
  for i in range(count):
   with (root/'resources'/f'{stem}.zip.{i:03}').open('rb') as part:shutil.copyfileobj(part,dest)
 must(sha(target)==expected[target.name],target)
 with zipfile.ZipFile(target) as z:
  for info in z.infolist():
   p=local(out,info.filename);p.parent.mkdir(parents=True,exist_ok=True)
   with z.open(info) as f,p.open('xb') as d:shutil.copyfileobj(f,d)
for name in ['Contract.md','Audit.md','START.md','README.md','Routes.csv','Main63.csv','artifacts.json']:shutil.copyfile(root/name,out/name)
f=out/'Yujian_Capture_R27_Frozen.html';w=out/'Yujian_Capture_R27_Web.html'
must(sha(f)==expected[f.name],f)
lines=f.read_bytes().splitlines(keepends=True)
with w.open('xb') as g:
 for row in json.loads((out/'web.json').read_bytes()):
  if isinstance(row,list):g.writelines(lines[row[0]:row[1]])
  else:g.write(row.encode('utf-8'))
must(sha(w)==expected[w.name],w)
print('R27 restored and verified',out)
