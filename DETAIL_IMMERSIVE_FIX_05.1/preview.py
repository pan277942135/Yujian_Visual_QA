"""Build an offline R28-B.1 detail reference with the two measured detection inputs."""
import base64,sys
from pathlib import Path
root=Path(__file__).resolve().parent
ref=root/'reference'
def url(p):
 b=root/p
 return 'data:image/'+b.suffix[1:]+';base64,'+base64.b64encode(b.read_bytes()).decode()
s=(ref/'compare.tpl').read_text().replace('/*FONT*/',(ref/'ink.css').read_text()).replace('/*MODULES*/','\n'.join((ref/(k+'.js')).read_text() for k in ['drawing','solver','optics','layout'])).replace('###DATA###',(ref/'vectors.json').read_text())
for f in ['reference/Detail281-A.webp','reference/Detail281-B.webp','reference/Result04.site.avif','reference/waterPic.png','samples/grass.webp','samples/mandarin.webp']:
 s=s.replace('###'+Path(f).stem+'###',url(f))
assert '###' not in s
Path(sys.argv[1]).write_text(s,encoding='utf8')
