"""Build an offline designer reference. Never install its example boxes in Android."""
from pathlib import Path
import sys,base64
root=Path(__file__).resolve().parent
ref=root/'reference'
s=(ref/'compare.tpl').read_text().replace('/*FONT*/',(ref/'ink.css').read_text()).replace('/*MODULES*/','\n'.join((ref/(k+'.js')).read_text() for k in ['drawing','solver','optics','layout']))
for key,file in [('HERO','reference/Result04.png'),('WATER','reference/waterPic.png'),('GRASS','samples/grass.webp'),('FISH','samples/mandarin.webp')]:
    s=s.replace('###'+key+'###','data:image/'+file.split('.')[-1]+';base64,'+base64.b64encode((root/file).read_bytes()).decode())
assert '###' not in s
Path(sys.argv[1]).write_text(s,encoding='utf-8')
