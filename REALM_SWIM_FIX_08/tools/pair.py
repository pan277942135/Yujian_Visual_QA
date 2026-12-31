"""Read two test-only 8-bit alpha planes in the pair-screen photo coordinates. Requires NumPy and Pillow."""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
import json,sys

def counts(mask,r):
    a=np.pad(mask.astype(np.int32),r).cumsum(axis=0,dtype=np.int32).cumsum(axis=1,dtype=np.int32)
    a=np.pad(a,((1,0),(1,0)))
    k=2*r+1
    return a[k:,k:]-a[k:,:-k]-a[:-k,k:]+a[:-k,:-k]

def labels():
    src=json.loads((Path(__file__).resolve().parents[1]/'samples/pair-labels.json').read_text())
    size=(src['w'],src['h'])
    result=[]
    for obj in src['instances']:
        im=Image.new('L',size)
        ImageDraw.Draw(im).polygon(obj['poly'],fill=255)
        core=counts(np.array(im)>0,12)==25*25
        outside=counts(np.array(im)>0,20)==0
        result.append((core,outside))
    return result

def run(left,right):
    ref=labels()
    pred=[]
    for f in (left,right):
        a=np.fromfile(f,dtype='uint8')
        if a.size!=868*1156:raise ValueError('expected 868 x 1156 raw alpha8, no header')
        pred.append(a.reshape(1156,868)>=130)
    overlap=int((pred[0]&pred[1]).sum())
    bad=overlap>0
    print('overlap_px',overlap)
    for i,p in enumerate(pred):
        core,out=ref[i];neighbor=ref[1-i][0]
        keep=(core&p).sum()/core.sum()
        foreign=int((p&neighbor).sum())
        spill=(p&out).sum()/max(1,p.sum())
        print(('left','right')[i],'retained',round(float(keep),5),'foreign_core_px',foreign,'outside_frac',round(float(spill),5))
        bad=bad or foreign>0 or keep<.97 or spill>.015
    print('Review the boundary and original photo separately. No segmentation truth is inferred from a bounding box.')
    return int(bad)
if __name__=='__main__':
    try:sys.exit(run(*sys.argv[1:]))
    except (ValueError,TypeError,OSError,KeyError) as e:print('INVALID',e);sys.exit(2)
