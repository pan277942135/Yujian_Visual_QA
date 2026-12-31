#!/usr/bin/env python3
"""MAIN_CLOSURE_09. Local receipts only. No commit, push, retry or release."""
import csv, json, os, re, sys, subprocess
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone
P = Path(__file__).resolve().parent
REPO = {'app':'pan277942135/Yujian_App_Aistudio','be':'pan277942135/Yujian'}
LABELS = ['PASS','FAIL','BLOCKED','NOT_RUN']
def readtsv(n):
    with (P/n).open(encoding='utf8',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))
TASKS = {v['id']:v['title'] for v in readtsv('Tasks.tsv')}
HIST = {v['id']:v for v in readtsv('History.tsv')}
def need(ok, why):
    if not ok: raise ValueError(why)
def stamp():
    return datetime.now(timezone.utc).isoformat(timespec='microseconds')
def dump(path,obj):
    with path.open('x',encoding='utf8') as f:
        json.dump(obj,f,ensure_ascii=False,indent=2)
        f.write('\n')
def get(path): return json.loads(path.read_text(encoding='utf8'))
def full(s): return isinstance(s,str) and re.fullmatch('[0-9a-f]{40}',s) and s!='0'*40
def verify():
    need(set(TASKS)==set('A0 A1 A2 A3 A4 A5 B1 B2 B3 B4 B5 C1 C2 C3 Z1'.split()),'工作项异常')
    need(len(readtsv('History.tsv'))==len(HIST)==266,'历史记录数/主键异常')
    c=Counter(v['previous'] for v in HIST.values())
    need([c[k] for k in LABELS]==[53,27,176,10],'原判变化')
    refs={k for v in readtsv('Tasks.tsv') for k in v['related_cases'].split()}
    need(refs<=set(HIST) and all(v['owner'] in TASKS and (v['previous']!='FAIL' or k in refs) for k,v in HIST.items()),'历史映射不全')
    need(len({s['id'] for s in readtsv('Cases08_1.tsv')})==19,'08.1 缺项')
    need(len(readtsv('Sources.tsv'))==18 and all(full(s['sha']) for s in readtsv('Sources.tsv')+readtsv('Code.tsv')),'来源不完整')
    print('15 项 / 266 原判 / 27 失败均有映射 / 08.1 另 19 项。只校验索引。')
def valid(d):
    need(d['repo'] in REPO and all(k in TASKS for k in d['tasks']) and d['tasks'],'目标仓或工作项异常')
    need(full(d['source']) and full(d['base']),'填写完整 base 和被测 source SHA')
    for k in ('why','change','first','tests','impact','next','time','decision'):
        need(isinstance(d[k],str) and d[k].strip(),'缺字段 '+k)
    need(d['decision'] in ('CONTINUE','REPAIR','EVIDENCE','BLOCKED','SCOPED_PASS'),'本轮决定无效')
    need(isinstance(d['results'],list) and d['results'],'缺逐项结果')
    ids=set()
    for row in d['results']:
        need(len(row)==4 and all(isinstance(v,str) and v.strip() for v in row),'用例、判定、实测或原因、证据索引均需填写')
        key,v,actual,evidence=row
        need(key not in ids and v in LABELS,'重复用例或判定无效')
        ids.add(key)
    if d['decision']=='SCOPED_PASS':
        need(all(r[1]=='PASS' for r in d['results']),'本轮存在未过项，不能标局部通过')
def render(d):
    valid(d)
    c=Counter(v[1] for v in d['results'])
    lines=['# MAIN_CLOSURE_09 · '+d['round']+' · '+' / '.join(d['tasks']),'',
           '目标仓 '+REPO[d['repo']]+'　｜　'+d['decision'],'',
           '基线 '+d['base']+'　→　被测源码 '+d['source'],'',
           ' · '.join(k+' '+str(c[k]) for k in LABELS),'']
    for key,name in [('why','本轮选择'),('first','首错与根因可信度'),('change','改动与保护'),('tests','验证命令、环境与设备'),('time','耗时')]:
        lines.extend(['**'+name+'**　'+d[key],''])
    lines+=['|用例|本轮判定|实测前后或阻塞原因|证据索引|','|---|---|---|---|']
    for row in d['results']:
        lines.append('|'+'|'.join(s.replace('|','\\|').replace('\n',' ') for s in row)+'|')
    for key,name in [('impact','新增、关闭、重开及遗留'),('prior_ci','前轮推送与 CI 回收'),('next','下轮与恢复办法')]:
        if d.get(key): lines.extend(['','**'+name+'**　'+d[key]])
    lines+=['','本轮实际推送 H 与 CI 在推送后按独立回执关联。']
    return '\n'.join(lines)
def report_ci(repo,h,response):
    runs=response['workflow_runs'] if isinstance(response,dict) else response
    need(isinstance(runs,list),'需 GitHub workflow_runs 数组')
    out=[]
    for r in runs:
        if r.get('event')!='push' or r.get('head_sha')!=h or r.get('head_branch')!='main':continue
        if (r.get('repository') or {}).get('full_name',repo).lower()!=repo.lower():continue
        rid=int(r['id']);url='https://github.com/'+repo+'/actions/runs/'+str(rid)
        if r.get('html_url') and r['html_url'].rstrip('/')!=url:continue
        out.append(dict(id=rid,name=r['name'],attempt=r.get('run_attempt'),url=url,status=r['status'],conclusion=r.get('conclusion')))
    expected={'control-plane-admission','Android CI'} if repo==REPO['app'] else set()
    missing=sorted(expected-{r['name'] for r in out})
    state='NO_MATCH' if not out else 'MISSING' if missing else 'PENDING' if any(r['status']!='completed' or not r['conclusion'] for r in out) else 'CHECK_FAILURE' if any(r['conclusion']!='success' for r in out) else 'OBSERVED_SUCCESS'
    return dict(repository=repo,head=h,state=state,missing=missing,runs=sorted(out,key=lambda x:x['id']))
def command(args):
    if args==['check']:return verify()
    need(len(args)>=2,'用法见 Receipts.md')
    root=Path(args[0]).expanduser().resolve()
    need(root!=P and P not in root.parents,'回执必须在包外私有目录')
    root.mkdir(mode=0o700,parents=True,exist_ok=True)
    op=args[1];p=args[2:]
    if op=='new':
        need(len(p)>=3 and re.fullmatch('R[0-9]{3,}',p[0]) and p[1] in REPO and all(k in TASKS for k in p[2:]),'new R001 app A0')
        target=root/(p[0]+'.json')
        dump(target,dict(round=p[0],repo=p[1],tasks=p[2:],base='',source='',why='',first='',change='',tests='',results=[['','','','']],impact='',prior_ci='',next='',time='',decision=''))
        print(target);return
    if op=='status':
        for f in sorted(root.glob('R[0-9]*.json')):
            if not re.fullmatch(r'R\d+\.json',f.name):continue
            b=f.with_suffix('.bound.json')
            d=get(b)['receipt'] if b.exists() else get(f)
            logs=sorted(root.glob(f.stem+'.ci.*.json'))
            flag=get(logs[-1])['state'] if logs else ('AWAIT_CI' if b.exists() else 'UNBOUND')
            print(f.stem,','.join(d['tasks']),d['decision'] or 'DRAFT',flag,(get(b)['head'] if b.exists() else '-'),d['next'])
        return
    need(p and re.fullmatch('R[0-9]{3,}',p[0]),'轮号异常')
    f=root/(p[0]+'.json');b=f.with_suffix('.bound.json')
    d=get(b)['receipt'] if b.exists() else get(f)
    need(d['round']==p[0],'轮号不符')
    if op=='report':print(render(d));return
    valid(d)
    repo=REPO[d['repo']]
    if op=='bind':
        need(len(p)==2 and full(p[1]),'bind R001 <已推送的完整 H>')
        h=p[1]
        def git(*args):
            return subprocess.check_output(['git',*args],text=True,stderr=subprocess.DEVNULL).strip()
        origin=git('remote','get-url','origin').removesuffix('.git').rstrip('/')
        need(origin.endswith('/'+repo) or origin.endswith(':'+repo),'请在对应开发仓执行')
        remote=git('ls-remote','--exit-code','origin','refs/heads/main').split()[0]
        for left,right in [(d['base'],d['source']),(d['source'],h),(h,remote)]:git('merge-base','--is-ancestor',left,right)
        dump(b,dict(receipt=d,head=h,remote_seen=remote,observed=stamp()));print(b);return
    need(op=='ci' and b.exists() and len(p)<=2,'ci 需要已绑定的轮次')
    h=get(b)['head']
    if len(p)==2:response=get(Path(p[1]))
    else:
        query='repos/'+repo+'/actions/runs?head_sha='+h+'&event=push&branch=main&per_page=100'
        response=json.loads(subprocess.check_output(['gh','api',query],text=True,stderr=subprocess.DEVNULL))
    note=report_ci(repo,h,response);note['observed']=stamp()
    logs=sorted(root.glob(f.stem+'.ci.*.json'))
    if not logs or get(logs[-1])['runs']!=note['runs']:
        dump(root/(f.stem+'.ci.'+note['observed'].replace(':','-')+'.json'),note)
    print(json.dumps(note,ensure_ascii=False,indent=2))
if __name__=='__main__':
    os.umask(0o077)
    try:command(sys.argv[1:])
    except (OSError,ValueError,KeyError,IndexError,TypeError,subprocess.CalledProcessError) as err:
        if isinstance(err,subprocess.CalledProcessError):sys.exit('Git 或 gh 查询未完成。核对仓库、网络、权限、远端祖先及已拉取历史。不得据此记已推或已通过。')
        sys.exit(str(err))
