#!/usr/bin/env python3
"""Use only the script at the assigned immutable Git commit. Offline when all three inputs exist."""
from pathlib import Path
from hashlib import sha256
import argparse, tempfile, sys, subprocess, urllib.request, zipfile, shutil, os, re, stat, time, http.client
from concurrent.futures import ThreadPoolExecutor
root=Path(__file__).resolve().parent
digest=lambda p:sha256(p.read_bytes()).hexdigest()
repo='https://raw.githubusercontent.com/pan277942135/Yujian_Visual_QA/'
pin='fda4c658fff016ea91e951bb19fb6991e7bef3fc'
def check(b,m):
    if not b:raise ValueError(m)
def path(d,n):
    p=d/n
    check(not Path(n).is_absolute() and '\\' not in n and '..' not in Path(n).parts and d.resolve() in p.resolve().parents and not p.is_symlink(),n)
    return p
def get(local,dest,h,url,backup=''):
    dest.parent.mkdir(parents=True,exist_ok=True)
    hit=cache/h
    if local.is_file():
        check(not local.is_symlink() and digest(local)==h,'本地摘要异常 '+str(local))
        shutil.copyfile(local,dest)
    elif hit.is_file() and not hit.is_symlink() and digest(hit)==h:
        shutil.copyfile(hit,dest)
    else:
        check(url and not offline,'缺资源 '+str(local))
        cache.mkdir(parents=True,exist_ok=True,mode=0o700)
        check(cache.resolve()==cache and cache.is_dir(),'缓存目录异常')
        why='下载失败'
        for n in range(6):
            u=backup if backup and n%2 else url
            try:
                if shutil.which('curl') and n%3!=2:
                    subprocess.run(['curl','-q','--proto','=https','--proto-redir','=https','-fsSL','--connect-timeout','12','--max-time','80','-o',str(dest),u],check=True,stderr=subprocess.PIPE)
                else:
                    req=urllib.request.Request(u,headers={'User-Agent':'Yujian-FLOW-R2/1.0'})
                    with urllib.request.urlopen(req,timeout=80) as r,dest.open('wb') as f:shutil.copyfileobj(r,f)
                if digest(dest)==h:break
                why='SHA-256 不符'
            except (subprocess.CalledProcessError,OSError,EOFError,http.client.HTTPException) as e:why=str(e)
            if n<5:time.sleep(min(n+1,5))
        else:raise ValueError(str(local)+' '+why+'，再次执行相同命令复用已校验分卷')
        with tempfile.NamedTemporaryFile(dir=cache,delete=False) as c,dest.open('rb') as src:
            shutil.copyfileobj(src,c)
        os.replace(c.name,hit)
    check(digest(dest)==h,'摘要不符 '+str(dest))
def sums(d,name='SHA256SUMS'):
    entries=[r.split('  ',1) for r in (d/name).read_text().splitlines()]
    check(len({k for h,k in entries})==len(entries),'重复清单')
    for h,k in entries:check(digest(path(d,k))==h,'校验失败 '+str(k))
    return len(entries)
def unpack(z,d):
    with zipfile.ZipFile(z) as f:
        check(sum(i.file_size for i in f.infolist())<250*1024**2,'size')
        for i in f.infolist():
            p=path(d,i.filename);check(not stat.S_ISLNK(i.external_attr>>16),'软链接')
            if not i.is_dir():
                p.parent.mkdir(exist_ok=True,parents=True)
                with p.open('xb') as o,f.open(i) as source:shutil.copyfileobj(source,o)
def main():
    global offline,cache
    p=argparse.ArgumentParser();p.add_argument('--ref');p.add_argument('--offline',action='store_true')
    p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    offline=a.offline;out=a.out.resolve();os.umask(0o077)
    check(not out.exists(),'使用新目录，已还原的目录可直接复用')
    cache=out.parent/'.flow-r2-verified-cache'
    if a.ref:check(re.fullmatch('[0-9a-f]{40}',a.ref),'--ref 必须是完整的 QA 提交')
    src=repo+a.ref+'/FLOW_R2/' if a.ref else ''
    out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent,prefix='.flowR2-') as temp:
        t=Path(temp);d=t/'d';d.mkdir()
        kit='Yujian_FLOW_R2_Kit.zip';ev='FLOW_R1_DEV5_evidence.zip'
        get(root/kit,t/kit,'227930f766c20246a925a85891239d0caac6638efb7be59c22944f8b2bd1e6e2',src and src+kit)
        unpack(t/kit,d)
        print('R2 kit checks',sums(d))
        h=d/'history'
        get(root/ev,h/ev,'4c95c5b5621455efa890ef95335ad4d38e5556ee0be25b438e74cd8b8bd8e289',src and src+ev,'https://github.com/pan277942135/Yujian_QA_Evidence/releases/download/FLOW_R1_DEV5-JOINT-63bf1eb2/'+ev)
        check(digest(h/'SHA256SUMS')=='f923d9ed8278f15ff2af53db21b70971e1fe4bd2ffc4c420514c295c736b14d9' and sums(h)==10,'DEV5')
        unpack(h/ev,d/'evidence');check(sums(d/'evidence')==54,'历史证据')
        check(digest(d/'evidence/functional-rounds.json')==digest(h/'functional-rounds.json'),'证据台账不一致')
        f=d/'frozen';f.mkdir()
        shutil.copyfile(d/'spec/FROZEN_SHA256SUMS',f/'SHA256SUMS')
        def one(row):
            k,n=row.split('  ',1)
            get(path(root/'Frozen',n),path(f,n),k,repo+pin+'/FLOW_R1/'+n,src and src+'Frozen/'+n)
        with ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(one,(f/'SHA256SUMS').read_text().splitlines()))
        check(sums(f)==38,'冻结资源不完整')
        subprocess.run([sys.executable,str(f/'restore.py'),'--out',str(d/'design')],check=True)
        for x in (d/'design/kit/spec').iterdir():check(digest(x)==digest(d/'spec'/x.name),'规格漂移 '+x.name)
        subprocess.run([sys.executable,str(d/'tools/proof.py'),'selftest'],check=True)
        check(not out.exists(),'输出目录已存在');d.rename(out)
    print('FLOW_R2 RESOURCES OK',out,'/ no product run')
if __name__=='__main__':
    try:main()
    except (ValueError,OSError,subprocess.CalledProcessError,zipfile.BadZipFile) as e:sys.exit('RESTORE_FAILED '+str(e))
