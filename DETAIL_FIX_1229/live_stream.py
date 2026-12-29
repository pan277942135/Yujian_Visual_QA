"""One direct touch, without Compose test time advancement, in an isolated QA app."""
import subprocess as sp,sys,pathlib,re
out=pathlib.Path(sys.argv[1])
mode=sys.argv[2]
assert mode in ('cold','warm','numeric')
target=f'/sdcard/detail_{mode}.mp4'
def snap(part):
 data=sp.check_output(['adb','exec-out','screencap','-p'],timeout=8)
 if data.startswith(b'\x89PNG') and b'IEND' in data[-12:]:
  (out/(mode+'_'+part+'.png')).write_bytes(data)
proc=None
done=False
with (out/(mode+'.tsv')).open('w') as f:
 for line in sys.stdin:
  print(line.rstrip())
  if re.search(r'OK \(1 tests?\)',line):done=True
  if 'live_detail=' not in line:continue
  msg=line.split('live_detail=',1)[1].strip()
  print(msg.replace(' ','\t'),file=f,flush=True)
  if msg.startswith('ready'):
   if mode!='cold':
    proc=sp.Popen(['adb','shell','screenrecord','--size','400x880','--time-limit','12','--bit-rate','3000000',target])
   snap('start')
  if msg.startswith('settled'):snap('end')
if proc:
 rc=proc.wait(timeout=30)
 if rc==0:sp.run(['adb','pull',target,str(out/(mode+'.mp4'))],timeout=15)
 else:print('Recorder unavailable',rc)
if not done:sys.exit(1)
