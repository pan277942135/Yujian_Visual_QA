"""Run from a separate working directory containing the complete HG22 handoff."""
from pathlib import Path
import hashlib,sys,zipfile,subprocess,tempfile
root=Path(__file__).resolve().parent
def check(x,msg):
    if not x:raise SystemExit('FAIL '+str(msg))
check(sys.version_info>=(3,10),'Python 3.10+ required')
for row in (root/'SHA256SUMS').read_text().splitlines():
    h,n=row.split('  ',1)
    check(Path(n).name==n and hashlib.sha256((root/n).read_bytes()).hexdigest()==h,n)
with tempfile.TemporaryDirectory(dir=root) as temp:
    with zipfile.ZipFile(root/'HG22.zip') as z:
        check(sum(i.file_size for i in z.infolist())<8*1024**2,'size')
        check(len(z.namelist())==len(set(z.namelist())),'duplicate file')
        for n in z.namelist():
            check(n.startswith('kit/') and '..' not in n and chr(92) not in n,'path')
        z.extractall(temp)
    output=root/'kit'
    if output.exists():
        for p in (Path(temp)/'kit').rglob('*'):
            if p.is_file():
                q=root/p.relative_to(temp)
                check(q.is_file() and not q.is_symlink() and q.read_bytes()==p.read_bytes(),'modified '+str(q))
    else:(Path(temp)/'kit').rename(output)
subprocess.run([sys.executable,str(output/'tools/check.py')],check=True)
