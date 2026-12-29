#!/usr/bin/env python3
"""Shared Linux host guard. Probe is read-only. Commands run only under an exclusive
local lease. Never stops processes, touches adb, boots a VM or changes cloud settings."""
import argparse
import fcntl
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

G = 1024**3
STATE = Path.home()/".local"/"state"/"yujian-qa"
RULES = {"checkout":(2,12,.80), "build":(8,20,.65), "avd":(10,24,.50), "measure":(5,12,.40)}
# (available GiB, minimum free disk GiB, 1-min load per usable CPU)

def number(path):
    try:
        return int(Path(path).read_text().strip())
    except (ValueError, OSError):
        return None

def probe(target):
    mem = int(re.search(r"MemAvailable:\s*(\d+)",Path("/proc/meminfo").read_text()).group(1))*1024
    cpus = float(len(os.sched_getaffinity(0)))
    limit = number("/sys/fs/cgroup/memory.max")
    used = number("/sys/fs/cgroup/memory.current")
    if limit is not None and used is not None:
        mem = min(mem,max(0,limit-used))
    try:
        quota,period=Path("/sys/fs/cgroup/cpu.max").read_text().split()
        if quota!="max":
            cpus=min(cpus,int(quota)/int(period))
    except (OSError,ValueError,ZeroDivisionError):
        pass
    target=target.resolve()
    while not target.exists():
        target=target.parent
    disk=shutil.disk_usage(target).free/G
    disk=min(disk,shutil.disk_usage(Path.home()).free/G)
    qemu,builders,video=[],[],[]
    for proc in Path("/proc").glob("[0-9]*"):
        if int(proc.name)==os.getpid():
            continue
        try:
            argv=[x.decode(errors="replace") for x in (proc/"cmdline").read_bytes().split(b"\0") if x]
            if not argv:
                continue
            name=Path(argv[0]).name
        except OSError:
            continue
        pid=int(proc.name)
        if name.startswith(("qemu-system-","emulator64-")) or name=="emulator":
            qemu.append(pid)
        if name in ("java","java.exe") and any(
                ("GradleWrapperMain" in x or "GradleWorkerMain" in x or
                 "org.gradle.launcher.GradleMain" in x or "KotlinCompileDaemon" in x)
                for x in argv):
            builders.append(pid)
        if name in ("ffmpeg","screenrecord","scrcpy","perfetto","simpleperf"):
            video.append(pid)
    return dict(cpus=cpus,load=os.getloadavg()[0],mem_gib=round(mem/G,2),
                disk_gib=round(disk,2),kvm=os.access("/dev/kvm",os.R_OK|os.W_OK),
                qemu_pids=qemu,build_pids=builders,video_pids=video)

def decide(s,mode,main_done=False,owner_pid=None,reserve=0):
    mem,disk,ratio=RULES[mode]
    why=[]
    if s["mem_gib"]<mem: why.append("MEMORY")
    if s["disk_gib"]<disk+reserve: why.append("DISK")
    if s["cpus"]<1 or s["load"]>ratio*s["cpus"]: why.append("LOAD")
    if mode=="checkout":
        return why
    if not main_done: why.append("MAIN_WINDOW_NOT_RELEASED")
    if s["build_pids"] or s["video_pids"]: why.append("BUILD_OR_RECORDING")
    if mode in ("avd","measure") and not s["kvm"]: why.append("KVM_UNAVAILABLE")
    if mode=="measure":
        if owner_pid is None or s["qemu_pids"]!=[owner_pid]: why.append("AVD_IDENTITY")
    elif s["qemu_pids"]:
        why.append("AVD_OCCUPIED")
    return why

def emit(s):
    print(json.dumps(s,ensure_ascii=False,sort_keys=True),flush=True)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode",choices=["probe",*RULES])
    p.add_argument("--path",type=Path,default=Path.cwd())
    p.add_argument("--main-released",action="store_true",help="Operator confirmed the end of the Main VM window")
    p.add_argument("--reserve-gib",type=int,default=0)
    p.add_argument("--avd-pid",type=int)
    p.add_argument("--serial")
    p.add_argument("--run",nargs=argparse.REMAINDER,default=[])
    args=p.parse_args()
    if args.reserve_gib<0: p.error("negative reserve")
    if args.mode=="probe":
        if args.run: p.error("probe is read-only")
        s=probe(args.path)
        emit(dict(snapshot=s,holds={m:decide(s,m,args.main_released,args.avd_pid,args.reserve_gib) for m in RULES}))
        return 0
    if args.mode=="measure":
        if not re.fullmatch(r"emulator-[0-9]+",args.serial or "") or args.avd_pid is None:
            p.error("bind the dedicated emulator serial and PID")
    if args.mode=="checkout" and args.run:
        p.error("checkout mode only checks capacity")
    os.umask(0o077)
    STATE.mkdir(mode=0o700,parents=True,exist_ok=True)
    with (STATE/"android-heavy.lock").open("a+") as fd:
        try:
            fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:
            emit(dict(hold=["SHARED_HOST_LOCK_BUSY"]))
            return 75
        s=probe(args.path)
        why=decide(s,args.mode,args.main_released,args.avd_pid,args.reserve_gib)
        if args.mode=="measure" and not why:
            # An existing emulator must be a dedicated R27 instance. No implicit adb server start.
            try:
                pid=Path("/proc")/str(args.avd_pid)
                a=(pid/"cmdline").read_bytes().decode(errors="replace").split("\0")
                if pid.stat().st_uid!=os.getuid(): raise ValueError
                avd=a[a.index("-avd")+1]
                port=a[a.index("-port")+1]
                if not avd.startswith("YJ_R27_") or args.serial!="emulator-"+port:
                    raise ValueError
            except (OSError,ValueError,IndexError):
                why.append("WRONG_AVD_OR_PORT")
        emit(dict(mode=args.mode,snapshot=s,hold=why,command_requested=bool(args.run)))
        if why:
            return 75
        if not args.run: return 0
        env=os.environ.copy()
        if args.mode=="measure":
            env["ANDROID_SERIAL"]=args.serial
        return subprocess.call(args.run,env=env,cwd=args.path)

if __name__=="__main__":
    sys.exit(main())
