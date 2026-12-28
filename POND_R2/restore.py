"""Restore pinned POND_R2 material outside the product checkout. Python standard library only."""
import hashlib,subprocess,sys,tempfile,zipfile
from pathlib import Path,PurePosixPath
R=Path(__file__).resolve().parent
want='a9c9877d2251de90ba682a78d34436fd46418900605442cb662d70b8b5e76d0b'
def check(ok,item):
 if not ok:raise SystemExit('Verification failed: '+str(item))
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for ln in (R/'SHA256SUMS').read_text(encoding='utf-8').splitlines():
 h,f=ln.split('  ',1)
 p=R/f
 check(R in p.resolve().parents and p.is_file() and digest(p)==h,f)
zout=R/'POND_R2.zip'
kit=R/'kit'
with tempfile.TemporaryDirectory(dir=R) as temp:
 t=Path(temp)
 arc=t/'POND_R2.zip'
 with arc.open('wb') as f:
  for i in range(1,5):f.write((R/'parts'/('POND_R2.zip.%03d'%i)).read_bytes())
 check(digest(arc)==want,'whole archive')
 if zout.exists():check(digest(zout)==want,'existing zip differs, use a fresh directory')
 else:arc.rename(zout)
 with zipfile.ZipFile(zout) as z:
  check(z.testzip() is None,'zip CRC')
  check(len(z.namelist())==len(set(z.namelist())),'duplicate entries')
  for n in z.namelist():
   check(not PurePosixPath(n).is_absolute() and '..' not in PurePosixPath(n).parts and chr(92) not in n,n)
  for n in ('Contract.md','Audit.md'):check(z.read(n)==(R/n).read_bytes(),n)
  if not kit.exists():
   z.extractall(t/'kit')
   (t/'kit').rename(kit)
  else:
   for n in z.namelist():check((kit/n).read_bytes()==z.read(n),n)
subprocess.run([sys.executable,str(kit/'tools'/'check.py'),'--extract'],check=True)
print('Restored POND_R2.zip',want,'| open kit/reference/Yujian_Pond_R2.html')
