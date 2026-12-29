# 识鱼专线 · 开工、容量与安全交接

## 1　轻量阶段现在可做

新开独立会话，从已认证的 Yujian_Visual_QA 仓读取启动链接中的 QA_SHA。ANDROID_REPO 指向产品仓根目录，不执行任何会改变原 UI 工作区的操作。使用仓外私有目录，保持 RUN 跨会话可恢复。先读取现行 Main 的 AGENTS.md、CONTROL_PLANE_REGISTRY.yaml、六层登记文件、harness/FAST_DEVELOPMENT.md、任务合同、分支授权和实际工作状态。

~~~bash
set -euo pipefail
umask 077
: "${QA_SHA:?use the 40-character QA commit from START.txt}" "${ANDROID_REPO:?local Android origin checkout}"
[[ "$QA_SHA" =~ ^[0-9a-f]{40}$ ]]
git cat-file -e "$QA_SHA^{commit}" 2>/dev/null || git fetch origin main
P0=aab7e3c4b0fa45de4a41539f47272777e25dd73c
git merge-base --is-ancestor "$P0" "$QA_SHA"
RUN=$(mktemp -d "$HOME/yujian-r27-run.XXXXXXXX")
git archive "$QA_SHA" CAPTURE_R27_BRANCH_01 | tar -x -C "$RUN"
KIT="$RUN/CAPTURE_R27_BRANCH_01"
(cd "$KIT" && sha256sum -c SHA256SUMS && python3 -B test_tools.py)
python3 -B "$KIT/guard.py" probe --path "$HOME" | tee "$RUN/host.json"
git archive "$P0" CAPTURE_R27_FIX_01 | tar -x -C "$RUN"
FIX="$RUN/CAPTURE_R27_FIX_01"
(cd "$FIX" && sha256sum -c SHA256SUMS)
echo "23e22905ea5d531f01e817ad64ca74d52de3cf233458f521115c431789e9ee0b  $FIX/Yujian_CAPTURE_R27_FIX_01_Kit.zip" | sha256sum -c -
python3 -m zipfile -e "$FIX/Yujian_CAPTURE_R27_FIX_01_Kit.zip" "$RUN/fix"
python3 -B "$RUN/fix/tools/verify.py"
printf 'RUN=%s\nKIT=%s\n' "$RUN" "$KIT"
~~~

先行阅读 FIX 的 Audit.md、Contract.md、Verification.md 和 Tools.md。复用 Tools 的 SHA 核验、基线、恢复和取证方法。该文中的 QA 提交取 P0，Android 产品操作仅在专线目录内进行。若容量不足以落地工作副本，先在已有私有目录处理归档数据或读取远端源文件。重试只补尚未完成的部分，保留原台账。不得自行删除其他任务资产。

## 2　建立或恢复独立目录

~~~bash
FISH="$HOME/yujian-fish-r27"
bash "$KIT/checkout.sh" "$ANDROID_REPO" "$FISH"
cd "$FISH"
python3 -B "$RUN/fix/tools/verify.py" --repo "$FISH" --ref origin/main
python3 -B "$KIT/snapshot.py"
~~~

checkout.sh 使用本机现有 Git 对象建立独立仓，工作树、索引、引用与原 Main 分开。开工前实际检查目标路径、来源、分支、未提交改动、远端状态、安全快进、授权、正式准入和精确提交。来源要求真实独立完整克隆，未支持的凭据形式、浅仓、不同所有者或残留目标先保全并处理。必要时在全新私有路径用认证的标准 Git 地址做独立正常克隆，保留正式 remote 和完整历史，再用同一脚本检查。禁止跳过准入。不得在原 Main 目录直接执行 git switch。

- 已有本地工作时，确认原作者停止写入，在对应工作区执行 snapshot.py。先核对 WIP 及未推提交，继续同一断点。禁止重复创建同一任务的写入者。每 15 分钟、重建或交接前保存备份与证据。
- snapshot.py 在仓外生成 HEAD、上游、增量 bundle、已暂存和未暂存二进制补丁、未跟踪普通文件及校验清单。它不包含忽略文件、子模块工作目录、外部 AVD、APK 和证据，另行保全。仅向独立恢复副本应用，先由 manifest 核验，再从 bundle_prerequisite 及 commits.bundle 恢复 HEAD，按顺序验证并应用 staged.patch 到索引和工作树，再应用 unstaged.patch。仅安全提取已审查的新文件，不覆盖现有路径。没有完整清单的备份不可用于破坏性操作。
- 遇到 Main 前进，先取最新 origin/main 与任务远端，核原候选身份、唯一共同祖先、可信政策与变更路径交集。日常非重叠按 fish_flow_v1 判定。共享冲突先保全双方，在专线内基于最新 Main 正常合并并复测，不能重写已推历史。禁止 --force、reset --hard、clean -fd、自动选择整文件覆盖和未经审查自动合入。

## 3　虚拟机和构建预算

**以下是共享开发机的保守调度初值。它们不改变产品功能门限。** 先采当前读数，不假设机器有 8 核 32 GB 或剩余 100 GB。保留主线优先权，不创建或扩容收费资源。Main 在 API 36 / API 30 期间串行使用设备。本专线不启动第二台 AVD，不共用原设备。历史 API 36 对照为 720×1600、280 dpi、60 Hz、1×，记录 GPU 与 ABI。前批次与编译重叠时 P95 54.061 秒，后来重建并重测为 35.074 秒。两批同时有环境及候选变化，不能把差额全归给编译。

|guard.py 模式|可用内存|最低可用盘|1 分钟负载 / 可用核|附加条件|
|---|---:|---:|---:|---|
|probe|只读|只读|只读|不访问 ADB、不申请云资源、不列私有命令行|
|checkout|2 GiB|12 GiB|≤0.80|只做轻量初始化，可在 UI 空余能力内进行。跨盘时额外预留 Git 对象、检出文件及缓存的实测大小|
|build|8 GiB|20 GiB|≤0.65|Main 已释放、无模拟器、无编译或录制、取得互斥锁。先关项目并行，最多 2 workers，复用已有 SDK，Kotlin 进程内编译|
|avd|10 GiB|24 GiB|≤0.50|Main 已释放、可读写 KVM、无在跑的编译/录像/AVD。新建和启动前另算镜像、数据与证据实际增量|
|measure|5 GiB|12 GiB|≤0.40|独占测试窗口、同用户唯一 YJ_R27_ 前缀 AVD、启动参数中 AVD 和端口与 PID / serial 相符。无其他编译或录像|

可用盘取目标和 HOME 较小值，--reserve-gib 叠加本次增量。另查 SDK、AVD、Gradle 和证据所在分区的 df -h、df -i、磁盘 IO、swap、系统限额、GPU 和云实例剩余运行时间。比照预计编译和采集时长留出保存证据的时间。镜像只读复用，AVD 可写数据与证据完全隔离。磁盘不足先停止生成新片，不清别的任务，避免重复复制模型和缓存。无 KVM 明确 NOT_RUN_INFRA_UNAVAILABLE，禁止软件模拟长跑。

**互斥边界**　主机守护工具只识别部分 Linux 进程和本用户同一路径的协作锁，无法替其他进程做资源预约。即使瞬时空闲，也不能据此推断 UI 专项已经结束。未确认窗口时保留默认占用状态。优先沿用团队已有跨会话预约与锁，同一主机同一用户的共享锁文件是 ~/.local/state/yujian-qa/android-heavy.lock。不同用户或不同机器另行核对实际资源所有权。--main-released 只在确认 Main 完成占用或明确保留专线时段后由执行者传入。新一轮工作前重新探测，不以过期读数放行。没有有效窗口时只跑历史复算、静态分析、轻量测试、修复方案与获准的源码工作。

~~~bash
python3 -B "$KIT/guard.py" probe --path "$FISH"
python3 -B "$KIT/guard.py" build --path "$FISH" --main-released --run \
  nice -n 10 ./gradlew --no-daemon --no-parallel --max-workers=2 \
  -Pkotlin.compiler.execution.strategy=in-process :recognition-ui:testDebugUnitTest
~~~

上例第二条仅用于真实获准窗口。所有重任务都要经同一互斥检查，禁止把编译和设备测量捆在同一命令。其他 Gradle 检查按原合同分别执行。构建时不要更改全局配置、停止其他 Gradle 守护进程或清理共享缓存。使用现有 JDK 21、SDK 35 和 Wrapper。退出 75 表示保留工作并让出资源，不能消耗产品失败轮次。程序自身退出 75 时看实际命令输出区分。脚本为开始前检查，不会强杀已运行进程。

- 专线使用独立 AVD 名、数据目录、空闲偶数端口及相邻端口。先做 avd 容量检查，受控启动后比对 PID、启动时刻、设备名、serial、测试用户、包和安装签名，释放启动锁后用 measure 模式重新取得采集锁。必须由受控脚本管理专属进程生命周期。不能从默认 ADB 列表挑第一台。仅使用 adb -s 指向已证实的本机专属实例。禁止重启全局 ADB、删除其他设备、改用户常用机、覆盖制作中的 AVD 或对不明设备安装卸载。
- 例行采集先做 30 秒空载和短片验证，实际测量期间另记 CPU、内存、IO、录像、温度、卡顿和干扰时段。出现重叠保留污染记录，受影响性能数据单列。只在允许范围补采，不筛选最好一次。受阻时继续不依赖设备的工作。仅结束本会话自己创建并核实身份的进程。

## 4　验收、提交和交接

准入和测试按最新 Main 的脚本，分支额外检查指令如下。每次切换基线、推送前及恢复后重跑。用实际包、实际 SHA 明确区分程序结果和历史结果。

~~~bash
cd "$FISH"
git fetch --no-tags origin main codex/fish-recognition-flow
git status --short --branch
git show origin/main:scripts/validate_control_plane_admission.py > "$RUN/current-admission.py"
python3 "$RUN/current-admission.py" --repo-root "$FISH" --task-id YUJIAN_FISH_RECOGNITION_FLOW \
  --base-main-sha "$(git rev-parse origin/main)" --head-sha "$(git rev-parse HEAD)"
~~~

- 用原始失败和累计台账核对可做范围，按仓库要求运行 check_functional_rounds.py。对 scope、共享文件、全测轮次、单症状失败预算、设备资源和发布审批分别判定，不以其中一项通过代替另一项。
- 提交前保留首败、复现脚本、修前修后断言及原片身份。分支仅提交已授权路径。禁止上传私照、含个人信息的录屏、原始日志或环境凭据。原分支普通推送后回读 SHA，与工作流分支、事件和提交逐一对应。不得把同 SHA 的 Main CI 冒充专线 CI。
- 合并先保全两边、同步最新 Main，保证当前 Main 是候选祖先。重跑上面命令并加 --integration，检查无共享冲突、授权范围、代码审查、测试和新提交的 CI。保留历史，由项目负责方依现行权限人工审查集成。合入后 Main 另立状态检查点并验收。无自动合入、默认开关扩张、版本发布或 N009 授权。
- 交付同时列出识鱼两项 P0 的首败证据、筛查与实测、失败和未测项目、主机资源窗口、每阶段耗时、源提交、APK 与复跑位置。不得把本启动包验收或历史 13 张表格当成修复已完成。
