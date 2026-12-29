"""Use only the photograph embedded in the public frozen HTML master."""
from pathlib import Path
import re,hashlib,zipfile,base64
z=Path(__file__).resolve().parents[1]/'FLOW_R1/Yujian_FLOW_R1_Kit.zip'
assert hashlib.sha256(z.read_bytes()).hexdigest()=='1a0a64388c410f76f7d79b615d143a3a474bc34c7957a99915b4c0cc5bd3ba08'
with zipfile.ZipFile(z) as f:
 html=f.read('reference/detail-AC1.html').decode()
raw=base64.b64decode(re.search(r'id="photo"[^>]+?base64,([^"]+)',html)[1],validate=True)
assert hashlib.sha256(raw).hexdigest()=='25c60187e4cbb516a7b95a7b61a154641540e04950009f19dff5ac167987d321'
p=Path('app/src/androidTest/assets/ac1-probe.webp')
p.parent.mkdir(parents=True,exist_ok=True)
with p.open('xb') as f:f.write(raw)
