"""Synthetic data kept in process only. These are package tests, not Android results."""
import unittest
from ci import REPO,NAMES,pick
from check import cases,audit
class ReceiptTests(unittest.TestCase):
    def setUp(self):
        h="1"*40
        self.rows=[dict(case=c,status="PASS",head=h,apk_sha256="2"*64,device="synthetic",
                        evidence="stub",finding="test-only",next="") for c in cases()]
        self.ci=dict(repository=REPO,head=h,missing=[],runs=[
             dict(id=idx,name=n,head_sha=h,head_branch="main",event="push",status="completed",conclusion="success",
                  run_attempt=1,html_url=f"https://github.com/{REPO}/actions/runs/{idx}",
                  artifacts=[dict(id=3,size_in_bytes=7,expired=False)]) for idx,n in enumerate(NAMES,1)])
    def verify(self): return audit(self.rows,self.ci,True,[])
    def test_full(self): self.assertEqual(32,self.verify())
    def test_mixed(self):
        self.rows[0]["apk_sha256"]="3"*64
        self.assertRaises(ValueError,self.verify)
    def test_other_push(self):
        self.ci["runs"][0]["head_sha"]="4"*40
        self.assertRaises(ValueError,self.verify)
    def test_missing(self):
        self.ci["runs"].pop()
        self.assertRaises(ValueError,self.verify)
    def test_cancel(self):
        self.ci["runs"][1]["conclusion"]="cancelled"
        self.assertRaises(ValueError,self.verify)
    def test_empty(self):
        self.rows[5]["evidence"]=""
        self.assertRaises(ValueError,self.verify)
    def test_duplicate(self):
        self.rows[-1]=self.rows[0]
        self.assertRaises(ValueError,self.verify)
    def test_skip(self):
        self.rows[-1]["status"]="NOT_RUN"
        self.assertRaises(ValueError,self.verify)
    def test_expired(self):
        self.ci["runs"][-1]["artifacts"][0]["expired"]=True
        self.assertRaises(ValueError,self.verify)
    def test_extra(self):
        self.rows[12]["status"]="NOT_RUN"
        self.assertEqual(12,audit(self.rows,self.ci,False,[]))
        self.assertRaises(ValueError,audit,self.rows,self.ci,False,["S01"])
    def test_filter(self):
        r=dict(self.ci["runs"][0],repository={"full_name":REPO})
        self.assertEqual([r],pick([r,dict(r,event="pull_request"),dict(r,head_branch="topic"),
                                   dict(r,head_sha="6"*40),dict(r,repository={"full_name":"other"})],self.ci["head"]))
if __name__=="__main__": unittest.main()
