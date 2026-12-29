"""Transfer completed pairs immediately, tolerate a crash of the isolated emulator."""
import subprocess,time,sys,pathlib,re
root=pathlib.Path(sys.argv[1])
done=root/'.stop'
def adb(*args):
 return subprocess.check_output(['adb','exec-out','run-as','com.yujian.ai.uiv2',*args],timeout=8,stderr=subprocess.DEVNULL)
def pull():
 items=adb('ls','files/detail_probe').decode().splitlines()
 for item in sorted(items):
  if not re.fullmatch(r'\d\d_[a-z_]+\.png',item) or (root/item).exists():continue
  data=adb('cat','files/detail_probe/'+item)
  if not data.startswith(b'\x89PNG') or b'IEND' not in data[-12:]:continue
  meta=adb('cat','files/detail_probe/'+item[:-3]+'tsv')
  if b'elapsed_ms' not in meta:continue
  (root/(item[:-3]+'tsv')).write_bytes(meta)
  (root/item).write_bytes(data)
  print('SHOT',item,meta.decode().splitlines()[1],flush=True)
for _ in range(220):
 ended=done.exists()
 try:pull()
 except (subprocess.SubprocessError,OSError,UnicodeError):pass
 if ended:break
 time.sleep(1.3)
