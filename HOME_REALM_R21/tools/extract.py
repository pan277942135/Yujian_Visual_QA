"""Extract byte-identical embedded media, without recoding, into a new directory."""
from pathlib import Path
import re, json, hashlib, base64, sys
root=Path(__file__).resolve().parents[1]
out=Path(sys.argv[1])
out.mkdir(exist_ok=False,parents=True)
def read(f):return (root/'reference'/f).read_text()
def values(s,prefix):return json.JSONDecoder().raw_decode(s.split(prefix,1)[1])[0]
s=read("Yujian_Home_R2_Frozen.html")
s2=read("Yujian_Home_R2_1_Continuous.html")
a=values(s,'const art=')
assert a==values(s2,'const art=') and len(a)==26
a['Ink']=re.search(r'data:font/woff;base64,[^)]*',s)[0]
lst=['name\tuse\tbytes\tsha256']
for k,v in a.items():
 assert re.fullmatch(r'[A-Za-z_0-9]+',k)
 mime,raw=v.split(',',1)
 ext={'data:image/webp;base64':'webp','data:image/png;base64':'png','data:font/woff;base64':'woff'}[mime]
 file=k+'.'+ext
 data=base64.b64decode(raw,validate=True)
 (out/file).write_bytes(data)
 kind='SCENE' if k.startswith(('water','sky')) else 'LOOKUP' if k in ('mark','glass','lens','Ink') else 'REFERENCE_ONLY'
 lst.append(f'{file}\t{kind}\t{len(data)}\t{hashlib.sha256(data).hexdigest()}')
(out/'media.tsv').write_text('\n'.join(lst)+'\n')
ids=values(s,'const fishID=')
anchors=values(s,'anchors=')
rib=values(s,'const rib=')
assert len(anchors)==len(rib)==len(ids)
(out/'rig.json').write_text(json.dumps({n:dict(anchors=anchors[i],rib=rib[i]) for i,n in enumerate(ids)},ensure_ascii=False,indent=1))
print('assets',len(lst)-1)
