#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
import sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve()
out.mkdir(parents=True,exist_ok=True)
name='Yujian_TL24_R1_Kit.zip'
data=b''.join((root/(name+'.part%02d'%i)).read_bytes() for i in range(10))
if sha256(data).hexdigest()!='e44772089b2f3cfd2f719704eb79c63c650ffdbf61abbf7e4696d1ab1eb9bd30':raise SystemExit('ZIP SHA256 mismatch')
target=out/name
if target.exists() and target.read_bytes()!=data:raise SystemExit('Existing ZIP differs')
if not target.exists():target.write_bytes(data)
with ZipFile(target) as archive:
 if archive.testzip():raise SystemExit('ZIP CRC failed')
 for ext in ['Contract.md','START.txt']:
  f='Yujian_TL24_R1_'+ext
  if (root/f).read_bytes()!=archive.read(f):raise SystemExit(f+' differs')
print('Verified',target)
