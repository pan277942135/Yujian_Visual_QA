"""Generate a private V1.1 screen config. A template needs calibration on the actual AVD."""
from argparse import ArgumentParser
from pathlib import Path
import json, os, hashlib,re
from PIL import Image
os.umask(0o077)
root=Path(__file__).resolve().parents[1]
reg=json.loads((root/'design/regions.json').read_text())
p=ArgumentParser()
p.add_argument('view',choices=reg)
p.add_argument('out',type=Path)
p.add_argument('--source',required=True)
p.add_argument('--sample',required=True,help='opaque isolated fixture ID, not a real location')
p.add_argument('--serial',required=True)
p.add_argument('--profile',required=True)
p.add_argument('--size',nargs=2,type=int,required=True,metavar=('W','H'))
p.add_argument('--anchor',nargs=4,type=int,required=True,help='unchanged anchor in original AVD pixels')
p.add_argument('--anchor-mae',type=float,required=True,help='measured nonnegative anchor tolerance')
a=p.parse_args()
def expect(check,msg):
    if not check: p.error(msg)
out=a.out.resolve()
expect(not any((d/'.git').exists() for d in [out,*out.parents]),'use a new private non-Git directory')
expect(re.fullmatch(r'[a-f0-9]{40}',a.source),'use actual HEAD')
expect(re.fullmatch('emulator-[0-9]+',a.serial),'use existing AVD')
w,h=a.size
x,y,r,b=a.anchor
expect(0<=x<r<=w and 0<=y<b<=h and 0<=a.anchor_mae<256,'invalid measured anchor')
cfg=reg[a.view]
img=root/'ref'/('location31-'+a.view+'.webp')
item=next(t for t in json.loads((root/'design/origin.json').read_text())['module']['views'] if t['source']==img.name)
expect(hashlib.sha256(img.read_bytes()).hexdigest()==item['sha256'],'frozen hash')
with Image.open(img) as im:
    rw,rh=im.size
    expect([rw,rh]==[item['w'],item['h']],'frozen viewport')
    out.mkdir(mode=0o700,parents=True)
    im.convert('RGB').save(out/'reference.png')
tw,th=cfg['viewport']
ch=max(rh,(h*rw+w-1)//w)
def scale(box):
    return [round(v*(rw/tw if j%2==0 else rh/th)) for j,v in enumerate(box)]
exclude=[scale(s) for s in cfg['exclude']]
if ch>min(rh,h*rw//w): exclude.append([0,min(rh,h*rw//w),rw,ch])
scene=dict(scene='loc31_'+a.view+'_'+a.source[:8],source=a.source,serial=a.serial,profile=a.profile,
    package='com.yujian.ai.uiv2',activity='com.yujian.ai.MainActivity',adapter='screen',lease=True,
    raw_hot=False,reference='reference.png',state=cfg['id'],sample=a.sample,path='ResultLocationPickerSheet',
    context=dict(theme='light',font_scale=1,locale='zh-CN',route='result',fixture=a.sample),
    registration=dict(reference_size=[rw,rh],screen_size=[w,h],reference_box=[0,0,rw,rh],screen_box=[0,0,w,h],
                      width=rw,canvas=[rw,ch],padding=0),
    roi=scale(cfg['roi']),anchor=[round(v*rw/w) for v in a.anchor],anchor_max_mae=a.anchor_mae,
    exclude=exclude,gradle_args=['--build-cache'])
dest=out/'scene.json'
dest.write_text(json.dumps(scene,ensure_ascii=False,indent=2)+'\n')
print(dest)
