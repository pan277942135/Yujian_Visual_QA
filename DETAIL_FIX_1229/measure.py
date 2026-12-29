"""Evaluate only measured layout invariants in an isolated detail probe. Never emit a product pass."""
from pathlib import Path
from PIL import Image
import hashlib,csv,sys,json,subprocess

STATES="01_browse 02_edit 03_length 04_weight 05_done 06_story_auto 07_story_tap 08_story_text 09_story_back".split()
def read(d):
 rows=[]
 for stem in (STATES+(['10_changed','11_retained'] if (d/'10_changed.png').exists() else [])):
  t=d/(stem+'.tsv')
  shot=d/(stem+'.png')
  if not (t.exists() and shot.exists()):
   rows.append({'state':stem,'flags':['NOT_CAPTURED']})
   continue
  v=list(csv.reader(t.read_text().splitlines(),delimiter='\t'))
  m=dict(zip(v[0],map(float,v[1])))
  b={r[0]:list(map(float,r[1:])) for r in v[2:] if len(r)==5}
  f=[];row={'state':stem,'flags':f,'window':m,'bounds_px':b,'sha256':hashlib.sha256(shot.read_bytes()).hexdigest()}
  width,height=Image.open(shot).size
  scale=m['density']
  y=m['root_y']-m['pan_y']
  if m['h']!=height or m['w']!=width:f.append('WINDOW_SIZE_DIFF')
  if y!=0:f.append('WINDOW_SHIFT')
  def visible(k):
   if k not in b:return False
   l,t,r,bt=b[k]
   return 0<=l<r<=width and 0<=t+y<bt+y<=height
  if stem!='01_browse':
   for k in ('fish_record_save_button','fish_record_cancel_button'):
    if not visible(k):f.append('NOT_VISIBLE_'+k)
    elif b[k][1]/scale>80:f.append('TOOLBAR_DRIFT')
  if stem in STATES[5:8]:
   if m['ime']<=m['bars']:f.append('NO_IME')
   k='fish_record_story_input'
   if visible(k):
    gap=round((height-m['ime']-b[k][3]-y)/scale,1)
    row['field_to_ime_dp']=gap
    if gap<0:f.append('FIELD_OBSCURED')
    if gap>64:f.append('GAP_GT_64DP_REVIEW')
    if b[k][1]+y<=b.get('fish_record_save_button',[0]*4)[3]+y:f.append('FIELD_OVERLAPS_HEADER')
   else:f.append('NO_VISIBLE_FIELD')
  if stem in STATES[2:4] and m['ime']>m['bars']:f.append('SYSTEM_IME_DURING_NUMBER')
  if 'detail_time_cell' in b:row['time_bottom_dp']=round(b['detail_time_cell'][3]/scale,1)
  if 'detail_numeric_dock' in b:row['dock_top_dp']=round(b['detail_numeric_dock'][1]/scale,1)
  rows.append(row)
 video=d/'states.mp4'
 if video.is_file() and video.stat().st_size:
  pts=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_frames','-show_entries','frame=best_effort_timestamp_time','-of','json',str(video)]))
  with (d/'frames.csv').open('w') as f:
   w=csv.writer(f);w.writerow(['frame','pts_s','delta_ms'])
   prev=None
   for i,item in enumerate(pts['frames']):
    t=float(item['best_effort_timestamp_time']);w.writerow([i,t,'' if prev is None else round(1000*(t-prev),3)]);prev=t
 return rows
if __name__=='__main__':
 for arg in sys.argv[1:]:
  root=Path(arg);rows=read(root)
  (root/'metrics.json').write_text(json.dumps(rows,indent=1))
  for r in rows:print(root.name,r['state'],r.get('window',{}).get('ime'),r.get('time_bottom_dp','-'),r.get('field_to_ime_dp','-'),','.join(r['flags']))
