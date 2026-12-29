import fcntl, hashlib, json, os, subprocess, sys, tarfile, tempfile, unittest
from pathlib import Path
from guard import decide

HERE=Path(__file__).resolve().parent
ROLE="codex/fish-recognition-flow"

def policy(mode,done=True,pid=None,extra=0,**kw):
    sample=dict(mem_gib=16,disk_gib=40,cpus=8,load=1,kvm=True,
                qemu_pids=[],build_pids=[],video_pids=[])
    sample.update(kw)
    return decide(sample,mode,done,pid,extra)

class GuardTest(unittest.TestCase):
    def test_default_hold(self):
        for m in ("build","avd","measure"):
            self.assertIn("MAIN_WINDOW_NOT_RELEASED",policy(m,False))
    def test_healthy(self):
        self.assertEqual(policy("build"),[])
        self.assertEqual(policy("avd"),[])
        self.assertEqual(policy("measure",pid=5,qemu_pids=[5]),[])
    def test_collision(self):
        self.assertIn("AVD_OCCUPIED",policy("build",qemu_pids=[1]))
        self.assertIn("AVD_OCCUPIED",policy("avd",qemu_pids=[1]))
    def test_vm_limits(self):
        self.assertIn("MEMORY",policy("build",mem_gib=7.99))
        self.assertIn("DISK",policy("avd",extra=18))
        self.assertIn("LOAD",policy("avd",load=4.1))
        self.assertIn("KVM_UNAVAILABLE",policy("avd",kvm=False))
    def test_light_work(self):
        self.assertEqual(policy("checkout",False,kvm=False,qemu_pids=[42],build_pids=[70]),[])
    def test_device_binding(self):
        for ids in ([],[6],[5,6]):
            self.assertIn("AVD_IDENTITY",policy("measure",pid=5,qemu_pids=ids))
    def test_contended(self):
        self.assertIn("BUILD_OR_RECORDING",policy("measure",pid=5,qemu_pids=[5],build_pids=[10]))
        self.assertIn("BUILD_OR_RECORDING",policy("avd",video_pids=[43]))
    def test_busy_lock_and_false_flag(self):
        with tempfile.TemporaryDirectory() as home:
            lock=Path(home)/".local/state/yujian-qa/android-heavy.lock"
            lock.parent.mkdir(parents=True)
            marker=Path(home)/"should-not-exist"
            def run():
                result=subprocess.run([sys.executable,str(HERE/"guard.py"),"build","--run","touch",str(marker)],
                    env=dict(os.environ,HOME=home),capture_output=True)
                self.assertEqual(result.returncode,75)
                self.assertFalse(marker.exists())
                return json.loads(result.stdout)["hold"]
            self.assertIn("MAIN_WINDOW_NOT_RELEASED",run())
            with lock.open("a+") as f:
                fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
                self.assertEqual(run(),["SHARED_HOST_LOCK_BUSY"])
    def test_shell_syntax(self):
        subprocess.run(["bash","-n",str(HERE/"checkout.sh")],check=True)

class BackupTest(unittest.TestCase):
    def test_private_restore(self):
        with tempfile.TemporaryDirectory() as t:
            repo=Path(t)/"repo"
            repo.mkdir()
            env=dict(os.environ,HOME=t,GIT_CONFIG_NOSYSTEM="1",GIT_CONFIG_GLOBAL=os.devnull)
            def git(*args,cwd=repo):
                return subprocess.check_output(["git",*args],cwd=cwd,env=env).strip()
            git("init","-q","-b",ROLE)
            git("config","user.name","Local Test")
            git("config","user.email","t@local.invalid")
            (repo/"a").write_text("0")
            git("add","a")
            git("commit","-qm","base")
            base=git("rev-parse","HEAD").decode()
            git("update-ref","refs/remotes/origin/"+ROLE,base)
            (repo/"a").write_text("1")
            git("commit","-qam","unpublished")
            (repo/"a").write_text("2")
            git("add","a")
            (repo/"a").write_text("3")
            (repo/"new file").write_bytes(bytes(range(256)))
            before=git("status","--porcelain=v1")
            folder=Path(subprocess.check_output([sys.executable,str(HERE/"snapshot.py")],cwd=repo,env=env).decode().strip())
            self.assertEqual(git("status","--porcelain=v1"),before)
            receipt=json.loads((folder/"manifest.json").read_text())
            self.assertEqual(receipt["head"],git("rev-parse","HEAD").decode())
            for name,h in receipt["sha256"].items():
                self.assertEqual(hashlib.sha256((folder/name).read_bytes()).hexdigest(),h)
            scratch=Path(t)/"restore"
            git("worktree","add","-q","--detach",str(scratch),base)
            git("fetch","-q",str(folder/"commits.bundle"),"HEAD",cwd=scratch)
            git("checkout","-q","--detach","FETCH_HEAD",cwd=scratch)
            git("apply","--index",str(folder/"staged.patch"),cwd=scratch)
            git("apply",str(folder/"unstaged.patch"),cwd=scratch)
            self.assertEqual(git("show",":a",cwd=scratch),b"2")
            self.assertEqual((scratch/"a").read_text(),"3")
            with tarfile.open(folder/"untracked.tar") as tar:
                self.assertEqual(tar.extractfile("new file").read(),bytes(range(256)))
            self.assertEqual(folder.stat().st_mode&0o077,0)

if __name__=="__main__":
    unittest.main()
