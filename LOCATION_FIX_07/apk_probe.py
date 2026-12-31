"""Read-only check. Never prints a manifest, key, location or command output."""
import argparse, hashlib, json, re, subprocess, sys, zipfile
from pathlib import Path
def need(ok,code):
    if not ok:raise ValueError(code)
def tool(cmd):
    p=subprocess.run(cmd,capture_output=True,text=True,timeout=90)
    need(p.returncode==0,'TOOL_FAILED_'+cmd[0])
    return p.stdout
def norm(x):return x.replace(':','').strip().lower()
def validate(signer,app,perms,names,abis,lib,sha1,sha256):
    need(app.strip()=='com.yujian.ai.uiv2','WRONG_APP_ID')
    for alg,n,exp in [('SHA-1',40,sha1),('SHA-256',64,sha256)]:
        need(re.fullmatch('[0-9a-f]{'+str(n)+'}',norm(exp)),'EXPECTATION_REQUIRED')
        found=re.findall(r'(?mi)^Signer #\d+ certificate '+alg+r' digest:\s*([a-f0-9:]+)\s*$',signer)
        need(len(found)==1 and norm(found[0])==norm(exp),'CERT_MISMATCH_'+alg)
    required={'ACCESS_COARSE_LOCATION','ACCESS_FINE_LOCATION','INTERNET'}
    actual=set(re.findall(r'android\.permission\.([A-Z_]+)',perms))
    need(required<=actual,'MISSING_PERMISSION')
    need('ACCESS_BACKGROUND_LOCATION' not in actual,'BACKGROUND_LOCATION')
    need(re.fullmatch(r'lib[A-Za-z0-9_.+-]+\.so',lib),'BAD_LIB_NAME')
    need('arm64-v8a' in abis,'NO_TARGET_ABI')
    for abi in abis:
        need(abi in ('arm64-v8a','x86_64','armeabi-v7a','x86'),'ABI')
        need(names.count('lib/'+abi+'/'+lib)==1,'MISSING_MAP_LIBRARY_'+abi)
    need('classes.dex' in names,'MISSING_DEX')
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('apk',type=Path)
    for a in ('cert-sha1','cert-sha256','map-lib'):p.add_argument('--'+a,required=True)
    p.add_argument('--abi',action='append',required=True)
    a=p.parse_args();f=str(a.apk.resolve())
    sig=tool(['apksigner','verify','--print-certs',f])
    app=tool(['apkanalyzer','manifest','application-id',f])
    perms=tool(['apkanalyzer','manifest','permissions',f])
    with zipfile.ZipFile(f) as z:
        names=z.namelist()
        validate(sig,app,perms,names,a.abi,a.map_lib,a.cert_sha1,a.cert_sha256)
        need(z.testzip() is None,'ZIP_CRC')
    h=hashlib.sha256()
    with open(f,'rb') as src:
        for chunk in iter(lambda:src.read(1<<20),b''):h.update(chunk)
    print(json.dumps(dict(static_subset='OK',applicationId=app.strip(),apk_sha256=h.hexdigest(),certificate_sha256=norm(a.cert_sha256),abi=a.abi,service='UNVERIFIED')))
if __name__=='__main__':
    try:main()
    except ValueError as e:sys.exit(str(e))
    except (OSError,subprocess.SubprocessError,zipfile.BadZipFile) as e:sys.exit('BLOCKED_OR_INVALID_APK '+type(e).__name__)
