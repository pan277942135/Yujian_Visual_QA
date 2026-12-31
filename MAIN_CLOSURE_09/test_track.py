"""Run locally with python3 -B test_track.py. No repository or network needed."""
import unittest, tempfile, io, contextlib, json
from unittest.mock import patch
from pathlib import Path
import track as t

class Tests(unittest.TestCase):
    def setUp(self):
        scratch=tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.path=Path(scratch.name)
        self.H='3'*40
        self.cmd('new','R001','app','A5','B1')
        self.f=self.path/'R001.json'
        d=t.get(self.f)
        d.update(base='1'*40,source='2'*40,why='测试',first='测试首错',change='测试样例',
          tests='仅验证工具',time='1s',results=[['08/M02','FAIL','a|b','private-1']],
          impact='未过',next='读证据',decision='REPAIR')
        self.f.write_text(json.dumps(d))
        self.d=d
    def cmd(self,*a):
        with contextlib.redirect_stdout(io.StringIO()) as b:t.command([str(self.path),*a])
        return b.getvalue()
    def bind(self):
        with patch('subprocess.check_output',side_effect=['git@github.com:'+t.REPO['app']+'.git',self.H+'\trefs/heads/main','','','']):
            self.cmd('bind','R001',self.H)
    def events(self):
        return [dict(head_sha=self.H,head_branch='main',event='push',id=i+1,status='completed',
                     name=s,conclusion='success',run_attempt=1) for i,s in enumerate(('control-plane-admission','Android CI'))]
    def note(self,a):
        return t.report_ci(t.REPO['app'],self.H,dict(workflow_runs=a))
    def test_index(self):t.verify()
    def test_read_only(self):
        self.assertIn(r'a\|b',self.cmd('report','R001'))
        self.assertIn('UNBOUND',self.cmd('status'))
        with self.assertRaises(FileExistsError):self.cmd('new','R001','app','A5')
        with self.assertRaises(ValueError):self.cmd('ci','R001')
    def test_false_pass(self):
        for v in ['FAIL','NOT_RUN','BLOCKED']:
            self.d['results'][0][1]=v
            with self.assertRaises(ValueError):t.valid(dict(self.d,decision='SCOPED_PASS'))
    def test_duplicate(self):
        with self.assertRaises(ValueError):t.valid(dict(self.d,results=self.d['results']*2))
    def test_flags(self):
        a=self.events()
        self.assertEqual(self.note(a)['state'],'OBSERVED_SUCCESS')
        self.assertEqual(self.note(a[:1])['state'],'MISSING')
        self.assertEqual(self.note([dict(a[0],head_sha='8'*40),dict(a[1],head_branch='dev'),dict(a[1],event='pull_request')])['state'],'NO_MATCH')
        self.assertEqual(self.note([a[0],dict(a[1],status='in_progress',conclusion=None)])['state'],'PENDING')
        for state in ['cancelled','failure','skipped','timed_out']:
            self.assertEqual(self.note([a[0],dict(a[1],conclusion=state)])['state'],'CHECK_FAILURE')
    def test_bind(self):
        self.bind()
        f=self.path/'example.json'
        a=self.events()
        f.write_text(json.dumps(a))
        self.cmd('ci','R001',str(f))
        self.cmd('ci','R001',str(f))
        self.assertEqual(len(list(self.path.glob('*ci.*.json'))),1)
        self.assertIn('OBSERVED_SUCCESS',self.cmd('status'))
        a[1]['conclusion']='failure'
        f.write_text(json.dumps(a))
        self.cmd('ci','R001',str(f))
        self.assertEqual(len(list(self.path.glob('*ci.*.json'))),2)
        self.assertIn('CHECK_FAILURE',self.cmd('status'))
        with self.assertRaises(FileExistsError):self.bind()
    def test_wrong_repo(self):
        with patch('subprocess.check_output',return_value='git@github.com:example/other.git'):
            with self.assertRaises(ValueError):self.cmd('bind','R001',self.H)
    def test_bind_actual_ancestry(self):
        with patch('subprocess.check_output',side_effect=['https://github.com/'+t.REPO['app'],self.H, t.subprocess.CalledProcessError(1,'git')]):
            with self.assertRaises(t.subprocess.CalledProcessError):self.cmd('bind','R001',self.H)
        self.assertIn('UNBOUND',self.cmd('status'))
if __name__=='__main__':unittest.main()
