"""Capture the display on every AndroidJUnitRunner measurement event."""
import subprocess,sys,pathlib,re,base64
root=pathlib.Path(sys.argv[1])
for line in sys.stdin:
 m=re.search(r'detail_frame=(\d\d_[a-z_]+)\|([a-zA-Z0-9+/=]+)',line)
 if not m:
  print(line.rstrip(),flush=True)
  continue
 stem=m[1]
 meta=base64.b64decode(m[2])
 (root/(stem+'.tsv')).write_bytes(meta)
 try:
  data=subprocess.check_output(['adb','exec-out','screencap','-p'],timeout=6)
  if not data.startswith(b'\x89PNG') or b'IEND' not in data[-12:]:
   print('INVALID_FRAME',stem,len(data),flush=True);continue
  (root/(stem+'.png')).write_bytes(data)
  print('SHOT',stem,meta.decode().splitlines()[1],flush=True)
 except subprocess.SubprocessError as exc:print(type(exc).__name__)
