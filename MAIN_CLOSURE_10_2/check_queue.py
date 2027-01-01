"""Checks historical coverage and private receipt structure. Does not decide acceptance."""
import csv,sys
from collections import Counter
from pathlib import Path
root=Path(__file__).resolve().parent
def read(p):
    with p.open(encoding='utf-8-sig',newline='') as fp:
        return list(csv.DictReader(fp,delimiter='\t'))
def check(x,msg):
    if not x: raise SystemExit(msg)
ref=read(root/'Queue.tsv')
hist=read(root/'History.tsv')
ids={f'{k}{j:02}' for k,n in zip('CSRMVZX',(12,3,3,2,4,8,14)) for j in range(1,n+1)}
check(len(ids)==len(ref)==46 and {r['id'] for r in ref}==ids,'missing or duplicate source rows')
check(Counter(r['r039'] for r in ref)==dict(PASS=2,FAIL=3,BLOCKED=30,NOT_RUN=11),'R039 totals')
check({r['id'] for r in ref if r['r039']=='FAIL'}=={'C04','C07','X09'},'old failure mapping')
check(len(hist)==len({r['id'] for r in hist})==27 and all(r['original']=='FAIL' for r in hist),'history mapping')
print('R039 records 46, legacy FAIL references 27. No new evidence implied.')
if len(sys.argv)==2:
    rows=read(Path(sys.argv[1]))
    check(len(rows)==46 and {r['id'] for r in rows}==ids,'receipt missing or duplicate rows')
    baseline={r['id']:r for r in ref}
    for r in rows:
        key=r['id']
        check(all(r[k]==baseline[key][k] for k in list(ref[0])[:5]),'mutated scope '+key)
        check(r['current'] in ['PASS','FAIL','BLOCKED','NOT_RUN'],'unresolved '+key)
        check(r['evidence'] and r['evidence'].strip() not in ('','-'),'missing evidence or reason '+key)
        check(not (r['current']=='PASS' and r['lane'] in ('POSE_DEFER','MIXED')),'postponed scope '+key)
    print(dict(Counter(r['current'] for r in rows)))
    print('Structure only. Verify source, package, device, evidence, stop conditions and owners separately.')
elif len(sys.argv)>2:
    raise SystemExit('python3 check_queue.py [private.tsv]')
