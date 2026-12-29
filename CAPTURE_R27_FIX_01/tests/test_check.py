"""Purely synthetic self checks. No production result can be inferred from this fixture."""
import math
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
from check import check

def fixture(kind="FULL"):
    d=dict(owner="synthetic",tree="1"*40,apk="a"*64,video="b"*64,receipts="c"*64,prelabel="d"*64,
           expected=kind,actual={"FULL":"SWIM","H":"PHOTO"}.get(kind,kind),
           ack=1,duplicates=0,stale=0,screen=[720,1600],frames=[])
    for i,s in enumerate(range(-100,7280,40)):
        free=kind not in ("PHOTO","H")
        visible=not free or s<3420
        x=250+max(0,s-4720)*.04 if kind=="FULL" else 250
        z=9*math.sin((s-4720)/160) if kind in ("FULL","DRIFT") else 0
        d["frames"].append(dict(seq=i,owner="synthetic",pts_ms=i*40,s=s,photo=visible,primary=free and s>=3420,
             layout="FRAME",quad=[0,50,720,50,720,1010,0,1010],clip=[0,50,720,1010],radius=18,
             core=[x,650],render_core=[x,650],heading=[1,0],length=260,tail=z,
             body=[x-130,595,x+130,705]))
    d["presented"]=len(d["frames"])
    return d

class TestCheck(unittest.TestCase):
    def reject(self,d,why):
        with self.assertRaisesRegex(ValueError,why):
            check(d)
    def test_five_controls(self):
        for mode in ("FULL","DRIFT","STILL","PHOTO","H"):
            self.assertEqual(check(fixture(mode))["prelabel"],mode)
    def test_same_label_grows_slowly(self):
        d=fixture()
        for i,f in enumerate(d["frames"]):
            for j in (2,4):
                f["quad"][j]+=.35*i
        self.reject(d,"photo changed")
    def test_flip_back(self):
        d=fixture()
        d["frames"][26]["layout"]="FILL"
        self.reject(d,"layout changed")
    def test_outdated(self):
        d=fixture()
        d["frames"][-2]["owner"]="earlier"
        self.reject(d,"identity")
    def test_swim_only_in_plan(self):
        d=fixture()
        d["frames"][-1]["core"][0]-=8
        self.reject(d,"screen/mesh")
    def test_tiny_pair_only(self):
        d=fixture()
        d["frames"][-5]["primary"]=False
        self.reject(d,"detachment")
    def test_photo_not_retired(self):
        d=fixture()
        d["frames"][-1]["photo"]=True
        self.reject(d,"detachment")
    def test_static_mesh_reused(self):
        d=fixture()
        for f in d["frames"]:
            f["core"][0]=f["render_core"][0]=280
        self.reject(d,"travel")
    def test_rigid_sticker(self):
        d=fixture()
        for f in d["frames"]:
            f["tail"]=0
        self.reject(d,"nonrigid")
    def test_one_way_bend(self):
        d=fixture()
        for f in d["frames"]:
            f["tail"]=f["s"]/100
        self.reject(d,"reversal")
    def test_reverse(self):
        d=fixture()
        for f in d["frames"]:
            f["heading"]=[-1,0]
        self.reject(d,"reverse")
    def test_invalid_number(self):
        d=fixture()
        d["frames"][-1]["tail"]=float("nan")
        self.reject(d,"finite")
    def test_safety_negative(self):
        d=fixture("PHOTO")
        d["frames"][-1]["primary"]=True
        self.reject(d,"unsafe")
    def test_duplicate_ack(self):
        d=fixture()
        d["ack"]=2
        self.reject(d,"handoff")
    def test_sparse_frames(self):
        d=fixture()
        d["frames"]=d["frames"][::6]
        self.reject(d,"census")
    def test_wrong_label(self):
        d=fixture()
        d["expected"]="PHOTO"
        self.reject(d,"route")

if __name__=="__main__":
    unittest.main()
