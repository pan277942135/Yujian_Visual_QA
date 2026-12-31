"""Cross-check a redacted, post-push receipt against the final APK. Structure only."""
import hashlib, json, re, sys
from pathlib import Path
def need(v,why):
    if not v:raise ValueError(why)
def check(r,h,sha):
    need(re.fullmatch('[0-9a-f]{40}',h) and r['head_sha']==h,'HEAD')
    need(r['repository']=='pan277942135/Yujian_App_Aistudio' and r['event']=='push' and r['branch']=='main' and r['workflow']=='.github/workflows/android.yml','route')
    need(r['remote_verified'] is True and r['status']=='completed' and r['conclusion']=='success','engineering')
    n=r['run_id']
    need(type(n)==int and n>0 and r['url']==f"https://github.com/{r['repository']}/actions/runs/{n}" and type(r['run_attempt'])==int and r['run_attempt']>0,'run')
    a=r['delivery']
    need(a['apk_sha256']==a['installed_apk_sha256']==a['ci_apk_sha256']==sha,'package mismatch')
    need(a['artifact_head']==h and a['artifact_run']==n and a['artifact_attempt']==r['run_attempt'] and a['expired'] is False,'unbound artifact')
    for f in ['artifact_id','artifact_url','variant','sdk_version','device','install_evidence','signature_evidence','checked_at']:
        need(str(a.get(f) or '').strip(),f)
    for k in ['APK_STATIC','MAP_RUNTIME','FIX_RUNTIME','REVERSE_RUNTIME','SAVE_RELOAD','HUAWEI']:
        e=r['checks'][k]
        need(e['status']=='PASS' and str(e['evidence'] or '').strip(),k)
if __name__=='__main__':
    try:
        if len(sys.argv)!=4:sys.exit('evidence.py H receipt.json actual.apk')
        h=hashlib.sha256()
        with open(sys.argv[3],'rb') as src:
            for b in iter(lambda:src.read(1<<20),b''):h.update(b)
        check(json.loads(Path(sys.argv[2]).read_text()),sys.argv[1],h.hexdigest())
        print('RECEIPT_STRUCTURALLY_COMPLETE - review actual evidence')
    except (OSError,TypeError,KeyError,ValueError) as e:sys.exit('NOT_VERIFIED '+str(e))
