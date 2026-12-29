#!/usr/bin/env python3
"""Private, read-only recovery bundle for one branch. Run from the checkout.
Captures the local committed delta, staged, unstaged and non-ignored untracked files.
Never sends files or resets the user's workspace."""
import datetime
import hashlib
import json
import os
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

def git(*args):
    return subprocess.check_output(["git",*args])

def sha(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""):
            h.update(chunk)
    return h.hexdigest()

def capture():
    os.umask(0o077)
    root=Path(os.fsdecode(git("rev-parse","--show-toplevel").strip())).resolve()
    os.chdir(root)
    branch=git("branch","--show-current").decode().strip()
    if branch not in ("main","codex/fish-recognition-flow"):
        raise ValueError("unexpected branch")
    base=Path.home()/".local"/"state"/"yujian-qa"/"private-backups"
    if base.resolve().is_relative_to(root): raise ValueError("use a directory outside the checkout")
    base.mkdir(mode=0o700,parents=True,exist_ok=True)
    now=datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out=Path(tempfile.mkdtemp(prefix=now+"-",dir=base))
    head=git("rev-parse","HEAD").decode().strip()
    remote=git("rev-parse","origin/"+branch).decode().strip()
    parent=git("merge-base",head,remote).decode().strip()
    args=["status","--porcelain=v1","-z","--untracked-files=all"]
    status=git(*args)
    (out/"worktree.status").write_bytes(status)
    if git("ls-files","--unmerged"):
        raise ValueError("unmerged paths require a separate full private backup")
    staged=["diff","--cached","--no-ext-diff","--binary",head,"--"]
    unstaged=["diff","--no-ext-diff","--binary","--"]
    (out/"staged.patch").write_bytes(git(*staged))
    (out/"unstaged.patch").write_bytes(git(*unstaged))
    if head!=parent:
        file=out/"commits.bundle"
        git("bundle","create",str(file),"HEAD","^"+parent)
        git("bundle","verify",str(file))
        if not git("bundle","list-heads",str(file),"HEAD").decode().startswith(head+" "):
            raise ValueError("unbound bundle")
    untracked=git("ls-files","--others","--exclude-standard","-z").split(b"\0")
    files=[Path(os.fsdecode(raw)) for raw in untracked if raw]
    with tarfile.open(out/"untracked.tar","w",dereference=False) as tar:
        for path in files:
            if path.is_absolute() or ".." in path.parts or not (path.is_symlink() or path.is_file()):
                raise ValueError("untracked submodule or special file needs separate backup")
            tar.add(path,arcname=str(path),recursive=False)
    if (git(*args)!=status or git("rev-parse","HEAD").decode().strip()!=head
        or git(*staged)!=(out/"staged.patch").read_bytes()
        or git(*unstaged)!=(out/"unstaged.patch").read_bytes()):
        raise ValueError("worktree changed, repeat when the writer is idle")
    with tarfile.open(out/"untracked.tar","r") as tar:
        for path in files:
            m=tar.getmember(str(path))
            if m.issym():
                if os.readlink(path)!=m.linkname: raise ValueError("symlink changed")
            else:
                h=hashlib.sha256()
                with tar.extractfile(m) as stream:
                    for data in iter(lambda:stream.read(1024*1024),b""):
                        h.update(data)
                if h.hexdigest()!=sha(path): raise ValueError("untracked content changed")
    metadata={"utc":now,"branch":branch,"head":head,"origin_branch":remote,
              "bundle_prerequisite":parent,"untracked":len(files),
              "excluded":"ignored files, external evidence, submodule worktrees",
              "sha256":{p.name:sha(p) for p in out.iterdir()}}
    (out/"manifest.json").write_text(json.dumps(metadata,indent=2)+"\n")
    print(out)

if __name__=="__main__":
    try:
        capture()
    except (ValueError,OSError,subprocess.CalledProcessError) as e:
        print("BACKUP_INCOMPLETE",e,file=sys.stderr)
        sys.exit(1)
