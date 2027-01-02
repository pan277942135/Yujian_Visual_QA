#!/usr/bin/env python3
"""Index three recordings by REAL PTS at independently observed event times.
No time warping. Private lossless full-frame review exports, with no synthetic frames."""
import sys,csv,os,bisect,subprocess,hashlib,json
from pathlib import Path
from pts12 import scan
def read(p):
    with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def render(src,folder,indices):
    seq=sorted(set(indices))
    folder.mkdir(mode=0o700)
    expr='+'.join('eq(n\\,%d)'%i for i in seq)
    subprocess.run(['ffmpeg','-loglevel','error','-nostdin','-noautorotate','-i',str(src),
          '-map','0:v:0','-vf','select='+expr,'-vsync','0','-frames:v',str(len(seq)),
          '-threads','1',str(folder/'%06d.png')],check=True)
    for k,i in enumerate(seq,1):(folder/f'{k:06}.png').rename(folder/f'f{i}.png')
def main(files,events,out):
    os.umask(0o077)
    if out.exists():raise ValueError('new output directory required')
    rows=read(events)
    if not rows or len({r['key'] for r in rows})!=len(rows):raise ValueError('blank/duplicate keys')
    out.mkdir(parents=True,mode=0o700)
    meta={}
    for side,src in zip(['ref','before','after'],files):
        info,pts=scan(src)
        h=hashlib.sha256()
        with src.open('rb') as f:
            for b in iter(lambda:f.read(1048576),b''):h.update(b)
        meta[side]=dict(**info,sha256=h.hexdigest(),frames=len(pts))
        idx=[]
        for row in rows:
            t=float(row[side+'_s'])
            if not (pts[0]<=t<=pts[-1]):raise ValueError('outside clip '+side)
            j=bisect.bisect_left(pts,t)
            i=min([j,max(0,j-1)],key=lambda k:abs(pts[k]-t))
            if i in idx:raise ValueError('one source frame used for two anchors '+side)
            idx.append(i)
            row[side+'_i0']=i
            row[side+'_pts']=pts[i]
            row[side+'_delta_ms']=round(1000*(pts[i]-t),4)
            row[side+'_gap_ms']=round(1000*(pts[i]-pts[max(0,i-1)]),4)
            row[side+'_file']=side+f'/f{i}.png'
        render(src,out/side,idx)
    with (out/'index.tsv').open('x',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t');w.writeheader();w.writerows(rows)
    (out/'source.json').write_text(json.dumps(meta,indent=2))
    import html
    parts=['<!doctype html><meta charset=utf-8><title>MC12</title><style>body{background:#132325;color:white;font:16px sans-serif}section{display:flex;gap:1%}div{width:32%}img{width:100%}h3{margin:1em 0}</style>']
    for r in rows:
        parts.append('<h3>'+html.escape(r['key'])+'</h3><section>')
        for s,label in zip(['ref','before','after'],['冻结','改前','候选']):
            parts.append(f'<div>{label} · {r[s+"_pts"]:.4f}s · #{r[s+"_i0"]}<img loading="lazy" src="{r[s+"_file"]}"></div>')
        parts.append('</section>')
    (out/'review.html').write_text(''.join(parts))
    print('Inspect actual PTS, gaps, dimensions and original clips manually')
if __name__=='__main__':
    if len(sys.argv)!=6:sys.exit('trio.py REFERENCE BEFORE AFTER EVENTS.tsv NEW_DIR')
    main([Path(p).resolve() for p in sys.argv[1:4]],Path(sys.argv[4]),Path(sys.argv[5]))
