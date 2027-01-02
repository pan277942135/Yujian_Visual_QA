#!/usr/bin/env python3
"""Private time index. No media writes. Presentation timestamps, not nominal fps."""
import csv, hashlib, json, pathlib, subprocess, sys, bisect
P=pathlib.Path
K=P(__file__).resolve().parents[1]
def table(n):
    with (K/'matrix'/n).open(encoding='utf8') as f: return list(csv.DictReader(f,delimiter='\t'))
def scan(f):
    r=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0',
       '-show_entries','stream=width,height:frame=best_effort_timestamp_time','-of','json',str(f)]))
    pts=[float(x['best_effort_timestamp_time']) for x in r['frames']]
    if not pts or any(b<=a for a,b in zip(pts,pts[1:])): raise ValueError('bad pts')
    return r['streams'][0],pts
def main(root,out):
    out.mkdir(mode=0o700,parents=True,exist_ok=False)
    ok=True
    for row in table('Clips.tsv'):
        f=root/row['file']
        tag=row['clip']
        if not f.exists():
            print(tag,'PRIVATE_CLIP_MISSING');ok=False;continue
        h=hashlib.sha256()
        with f.open('rb') as src:
            for part in iter(lambda:src.read(2**20),b''):h.update(part)
        if h.hexdigest()!=row['sha256']:raise ValueError('clip mismatch '+tag)
        info,t=scan(f)
        if any(int(row[k])!=info[k] for k in ('width','height')) or len(t)!=int(row['frames']) or abs(t[0]-float(row['first_s']))>0.00001 or abs(t[-1]-float(row['last_s']))>0.00001:raise ValueError('stream mismatch')
        with (out/(tag+'.tsv')).open('x') as a:
            a.write('index0\tpts_s\tgap_ms\n')
            for i,x in enumerate(t):a.write(f'{i}\t{x:.6f}\t{(x-t[max(0,i-1)])*1000:.3f}\n')
        for e in table('Phone.tsv'):
            if tag!=e['clip']:continue
            i=max(0,bisect.bisect_right(t,float(e['start_s']))-1)
            j=min(len(t)-1,bisect.bisect_left(t,float(e['end_s'])))
            if t[j]<float(e['end_s']): raise ValueError('out of range')
            print(tag,i,j,round(max([0]+[t[k]-t[k-1] for k in range(max(i,1),j+1)])*1000,2),e['observation'],sep='\t')
    return 0 if ok else 2
if __name__=='__main__':
    if len(sys.argv)!=3:sys.exit('pts12.py PRIVATE_VIDEO_DIR NEW_OUT')
    sys.exit(main(*map(P,sys.argv[1:])))
