"""Offline geometry of the unchanged AC1 master. CSS px, never an Android result."""
import json,sys,hashlib,shutil
from pathlib import Path
from playwright.sync_api import sync_playwright
src=Path(sys.argv[1]).resolve()
assert hashlib.sha256(src.read_bytes()).hexdigest()=='f10897970f0d12d2d2474a0d1c8ea016425f586bad4b2217f6007c106d56ae05'
dest=Path(sys.argv[2]);dest.mkdir(parents=True,exist_ok=True)
dims=[(393,872),(360,740),(347,768)]
out={}
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=shutil.which('google-chrome') or shutil.which('chromium'),args=['--disable-dev-shm-usage'])
 for w,h in dims:
  key=f'{w}x{h}';d=dest/key;d.mkdir(exist_ok=True)
  p=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=1,locale='zh-CN',offline=True)
  p.goto(src.as_uri());p.wait_for_timeout(1300)
  p.evaluate("document.fonts.ready.then(()=>true)")
  def save(name):
   p.wait_for_timeout(850)
   o=p.evaluate("""() => {const obj={};for (const id of ['nav','edit','cancel','hero','photo','species','measure','len','wt','facts','journal','memoBox','memory','keyblock']){
   const n=document.getElementById(id); if(!n) continue;
   const r=n.getBoundingClientRect();const css=getComputedStyle(n);
   obj[id]=[r.x,r.y,r.width,r.height].map(Math.round).concat([css.display!='none' && css.visibility!='hidden' && +css.opacity>0 && r.height>0 && r.top <innerHeight]);}
   obj.mode=document.getElementById('glass').dataset;return obj}""")
   out.setdefault(key,{})[name]=o
   p.screenshot(path=str(d/(name+'.png')))
  save('01_browse')
  for step,element in [('02_edit','#edit'),('03_length','#len button'),('04_weight','#wt button'),('05_done','#hero')]:
   p.locator(element).first.evaluate('(n)=>n.click()');save(step)
  p.locator('#note').evaluate('(n)=>n.click()')
  p.wait_for_timeout(550)
  if p.locator('#glass').get_attribute('data-active')!='memo':p.locator('#memoLabel').evaluate('(n)=>n.click()')
  p.wait_for_timeout(500)
  p.set_viewport_size({'width':w,'height':round(h*841/1536)})
  save('07_story_tap')
  p.close()
 browser.close()
(dest/'reference.json').write_text(json.dumps(out,ensure_ascii=False,indent=1))
for name,s in out['393x872'].items():
 print(name,s['mode'],*(f'{k}={s[k][1]}+{s[k][3]}' for k in ('hero','measure','facts','memoBox','keyblock')))
