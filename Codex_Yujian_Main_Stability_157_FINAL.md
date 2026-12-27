# 渔见 AI V2.4｜Main 稳定性与验收补齐专项

**云端 Codex 生产开发执行指令 FINAL　·　2026-12-27　·　Main 专用　·　每轮复验原 157 条　·　最多三轮　·　GitHub CI 华为 NORMAL 包**

## 01　授权决定与交付目标

收到后直接执行。用户已就上一期三轮封存结果作出新的联合诊断决定，优先修复游客档案归属和低版本首页崩溃，处理上期 15 条失败、88 条阻塞，保护原 54 条通过项。按本文件完成生产修复、同包全量复验、受控主干提交与 GitHub Actions 真机验收包交付。允许自主查因、选择满足原合同的最小修复、补测试和诊断、在授权范围内正常提交推送及跟进 CI。先简报一次状态，随后持续执行，不逐轮等用户确认。

- 唯一产品仓 `pan277942135/Yujian_App_Aistudio`，唯一写分支 `main`。复用原 Main 云机目录 `~/yujian/main-long`，预期源码 `~/yujian/main-long/app-main`。只用已经确认为 Main 独占的工作区。不可在旧识鱼、V10.1、手账或后台工作区代跑。
- 本次验收批次标识 `YJ_MAIN_STABILITY_157_20261227`，授权依据 `OWNER_20261227_MAIN_STABILITY_157_3R`。这是私有验收台账的标识。仓库 Work、task_id、阶段、准入沿用现场合法主干记录，不能把批次标识写成新的控制面任务。主干当前登记的 Work 为 `YUJIAN_V24_R8`，运行时重读。
- 上期 `YJ_MAIN_GLOW_HOME_ALL_R2_20261227` 已经 3/3 封存，原计划、证据、缺陷和审批结果只读。本次以用户对两个明确 P0、阻塞清除和重新验收的决定建立独立整改记录，**另授权最多 3 次整轮，含首轮**。不得向旧台账追加第 4 轮，不得重置历史失败次数、抹掉旧问题或重用无限轮次例外。单门禁累计失败、停滞、安全、权限、数据及人工发布限制仍生效。已有独立门禁耗尽时按现行恢复程序处理，不能靠改名重试。
- 本期不扩需求、不翻新视觉、不重新合并 PR #13、不回退手账 R4。冻结水色流光 R1、首页 R3、快门交接 A、全应用 R2 与现有业务合同。相机页内部独立快门按压 B 仍暂缓，结果和详情鱼境 B 面继续验收。保留既有识鱼 V9.1 / V10 代码与默认开关，不在 Main 做 V10.1 补偿、判向、游动或全效面板。
- 只交付一个推荐的 **Main · 华为 CMS-AL20 · Android 16 / API 36 · arm64-v8a · NORMAL Debug** 验收包。无权限上传私照、改线上服务或计费、改安全策略、自动合并、生产签名、发布或代签 N009。本指令中的 CI 生成、设备实测和发布批准分别判断。

## 02　基线与证据优先级

核对冻结参照 `f28920fe11731cf1093887dd7793fd1f5c328b6f`。该提交上次包含的最后一笔 Android 行为改动为 `7e4e4c1c0438f022fcaf4cd8b0dc5d01878d15c7`。以现场最新合法 Main 为开发基线。若已推进，先比较变动及是否已修复，禁止回退到参照版本、重复 cherry-pick 或覆盖未推送成果。

| 上期记录 | PASS | FAIL | BLOCKED | NOT_RUN | 问题 P0 / P1 / P2 |
|---|---:|---:|---:|---:|---:|
| 第一轮 | 29 | 15 | 113 | 0 | 0 / 5 / 3 |
| 第二轮 | 53 | 3 | 101 | 0 | 0 / 1 / 4 |
| 第三轮 | 54 | 15 | 88 | 0 | 1 / 3 / 11 |

旧主干状态检查点写入时第三轮尚在运行。优先核实后续封存的真实原始台账、最终交接和精确 SHA 运行记录，保留这一时间差。第三轮已完成，不能根据旧状态再补跑一轮。API 28 独立检查在封存后发现第二个 P0，另建缺陷并关联受影响用例。15 条失败与 15 个问题的映射须逐条核实。不得把两个 P0、8 个插桩失败或 API 28 失败直接累加到 157 行。

| 历史证据 | 用途 |
|---|---|
| [Android CI 52034756582](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52034756582) | 历史源提交构建成功 |
| [华为构建 52034756474](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52034756474) | 参照 NORMAL 打包方式，不能交旧包 |
| [独立 API 28 52034842066](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52034842066) | 7 个必跑组未通过，两个可选组跳过。读取原始失败和工件 |
| 旧 API 36 插桩及 JVM | 112 通过、8 失败和 1288 项单测通过，提取 8 项实名、堆栈与环境。按当前候选重跑 |

## 03　先保护 V10.1，再动 Main

1. 只读核查当前目录、Git 根、分支、HEAD、远端、工作树、已暂存与未推送改动、LFS、tmux 会话名、当前命令与工作目录、可用内存、磁盘、KVM、ADB 设备清单。日志不得含凭据。先识别同一专项断点和仍在运行的进程。只允许一个 Main 写入者，已有运行则先核对其归属并接续对应任务，禁止并发重复开发。
2. V10.1 工作根 `~/yujian-v101`、分支 `codex/fish-recognition-flow`、该任务的私有文件、会话、设备、ADB 服务、缓存、后台脚本和 CI 均不接管。不读它的私有台账，不向它发指令，不拉取、合并、更新或推送它的工作树。可以通过 GitHub API 只读获取远端提交和变更文件名。禁止用共享的 `/tmp/r161run` 指针或别的任务的 `current` 文件作为写入目标。
3. 使用本任务独立的私有 RUN、Gradle 用户目录、临时目录、AVD 数据目录、日志和构建输出。SDK 与经过校验的只读依赖可复用。只使用能证明归属 Main 的独立模拟器，无法确认归属就新建专用 AVD 并选择未占用的偶数 console 端口及其配对端口。每次恢复核对序列号、AVD 名、进程和归属。不能凭 `emulator-5580` 等历史序列号认领。每条设备操作显式 `adb -s "$SERIAL"`，Gradle 设备测试锁定唯一目标，无法排他时用明确指定设备的 am instrument 命令。不得对其他设备发送任何修改命令。
4. 禁止 `adb kill-server`、全局 Gradle 停止、回收其他 AVD、擦除别人的 APP、修改共享 SDK/模拟器配置、杀进程、全局清理、重启宿主或改 GCP。Main 最多两个 Gradle workers、一次一个构建、一次一个 AVD，优先低 IO/CPU 占用。资源紧张时 Main 降至一个 worker、串行或暂让设备，继续台账和源码工作。不得同时在 VM 上跑两个 Main 模拟器。API 28 可串行本地复现，最终独立 CI 必须执行。若共享 ADB 已运行，沿用现有兼容客户端并严格选设备，不替换或重启服务端。严禁修改 V10.1 的运行参数。
5. **分支隔离还要检查文件交集。** 读 `harness/task_authorizations/YUJIAN_FISH_RECOGNITION_FLOW.json`、配套合同及 `scripts/validate_control_plane_admission.py`。日常准入会按共同祖先比较双方改动的完整路径，即使不同代码行也可能触发 `FISH_FLOW_SHARED_FILE_REQUIRES_SYNC`。开工前、每轮封包和最终推 Main 前均复核文件交集。禁止改受信任的工作流、准入脚本、授权、公共控制面规则与验收门槛。
6. P0 的 `YujianApp.kt`、`application-core/.../catches/` 属于潜在共享路径。优先将归属判断、迁移协调、兼容渲染、测试放在 Main 专用独立文件，入口只做必要接线。避免改动识鱼专属文件。不要为了绕开交集伪造文件归属或只在 UI 隐藏数据。通过 GitHub 同步比对两边已推送路径，另结合已有明确的在途写集或协调信号，远端无变更不能证明云机没有本地改动。
7. 一旦确认存在交集，或本次必须改动 V10.1 正在写的共享入口而无法排除冲突，先完成 Main 独立本地工作和复验，按授权保留本地提交和补丁。仅延后可能让 V10.1 准入失效的推送。可在 V10.1 已完成当前推送及 CI、进入安全交接点后，结合双方实际变更重新检查。没有安全窗口则报告精确重叠路径、受影响的准入和待推 SHA，不能擅自让 V10.1 同步、取消其任务、强推或未经复验拆掉 P0 修复。互不冲突时直接推进，不要求 V10.1 先完成。

## 04　G0　恢复、准入、冻结原始清单

先在 Main 专属 shell 核查，变量在每个执行环境中重新显式设置。下列为命令模板，建议在专用子 shell 执行，遇到不一致先保护现场，核实后再继续。将变量和恢复方式写到本次仓外私有断点，不存令牌。

```bash
set -euo pipefail
umask 077
BASE="$HOME/yujian/main-long"
SRC="$BASE/app-main"
REPO="pan277942135/Yujian_App_Aistudio"
BATCH="YJ_MAIN_STABILITY_157_20261227"
RUN="$BASE/delivery/Main-Stability-157/$BATCH"
test -d "$SRC"
cd "$SRC"
test "$(git rev-parse --show-toplevel)" = "$(pwd -P)"
test "$(git branch --show-current)" = main
git status --short --branch
git worktree list
git rev-parse HEAD
git remote
git log -4 --oneline
git ls-remote --exit-code origin refs/heads/main
gh repo view "$REPO" --json nameWithOwner,defaultBranchRef
df -hT "$BASE"
free -h
tmux list-panes -a -F '#S:#I.#P #{pane_current_command} #{pane_current_path}' || true
```

- 确认 origin 确为目标仓，无其他主干任务写入。只抓取 main，`git fetch origin refs/heads/main:refs/remotes/origin/main`。本地干净且仅落后时允许 `git merge --ff-only origin/main`。本地领先、分叉或有改动时先判明归属和现场断点。禁止 `reset --hard`、`clean -fd`、盲目 stash、改写历史、全仓暂存。无需重新合流识鱼。
- 检查 RUN 父目录无指向其他任务的软链接。已有 RUN 就恢复并核验，不重复初始化。首次才建立。使用私有互斥锁防止多个恢复任务同时运行。确认 Android 环境脚本是已知 Main 环境配置后在子 shell 加载 `~/yujian/android-env.sh`，重新指定本任务目录和专用环境变量。使用 JDK 21、Platform 35、Build Tools 35.0.0、仓库 Wrapper 与装好的 SDK。缺权限仅申请本项必要权限，不修改宿主安全策略。
- 先读 `AGENTS.md`、`CONTROL_PLANE_REGISTRY.yaml`、其指向的权威文件、`PROJECT_MASTER_STATE.yaml`、`WORK_EXECUTION_STATE.json`、`harness/FAST_DEVELOPMENT.md`、`harness/STATE_UPDATE_PROTOCOL.md`、原合同、适用目录规则与原断点。工作树符合要求后从仓库根运行 `python3 scripts/validate_control_plane_admission.py`。必须确认 canonical main 和真实通过。不得传入识鱼任务 ID、伪装 CI 事件或用分支准入代替。
- 若旧检查点尚显示第三轮运行中，依据经核实的封存成果和本次用户决定，按协议单独记录旧期收口及新整改状态，保留原任务及旧三轮记录。仅按现行规则写动态主干状态与日志，使用真实授权标识和上游 SHA。若需静态规则变更才能推进，保留证据并单列，不能改公共规则通关。准入失败先完成不依赖写权限的只读诊断。

### G0.1　找回 157 条及上期证据

仅在 Main 的下列位置查找原件，先读指针文本并验证解析后的路径仍在 Main 范围内。历史脚本只能阅读，不直接执行。私有文件留在云机。

- `~/yujian/main-long/delivery/Main-All-R2/` 下的 `recovery-current`、`20261226T170800Z`、`recovery-20261226T230538Z`，以及相应第三轮目录、`functional-rounds.json`、最终用例表、首败索引、`RESUME.md`。
- `~/yujian/delivery/Main-All-R2/20261226T230538Z/`，查找 `Handoff.md`、`JOINT_DIAGNOSIS.md`、`API28.md`、`Yujian-evidence-f28920f.zip` 与摘要清单。先核 SHA256 和 ZIP CRC。报告和 ZIP 可在不同位置，不依赖上个会话的临时链接。
- 原计划规范化 SHA256 为 `b7e81a3b07c15ce1d83267d57d21795a494e855fa250b2010100c0b8fdb5afef`。核对完整 plan 对象、157 个唯一 ID、每个 ID 的原始断言、每轮绑定的 APK、证据位置及最后 54/15/88/0。找不到单一文件时可从同一封存批次的分表、索引、原始 JSON 和校验清单无损还原，并说明来源。不得根据合计数编造任何一行。
- `qa/cases.csv` 共 135 条，其中 125 条 EMU、5 条 AUDIT、4 条 EXTERNAL 和 1 条 HOLD。该表仅作需求来源。不能拿 135 条补 22 条凑数，不能将 125 条模拟器种子当成最终 157 条。按实际映射单列审计、外部待验和 H-S12。原 `qa/routes.csv` 的 23 个主路由及 20 个嵌套或待核验入口逐项映射到测试断言。
- 若一时缺失原件，先查备份、保留只读诊断，推进已能独立确认的 P0 修复与定向验证。缺准确计划不得冻结首轮，不得声称全量复验。缺旧逐条结果时先查交接记录，仍须实测已核验的 157 项。无法核对的历史项明确标记 `BASELINE_EVIDENCE_MISSING`，新成绩与历史关闭判定分开。

原资源优先复用完整且摘要正确的私有副本。缺失时从 `pan277942135/Yujian_Visual_QA` 同一固定提交 `ff26074b47ad52854f36483fbb93cbd5909ddd8d` 读取，先核下表，内容冲突不可直接执行。下载只在新的私有目录，以临时文件写入，校验后再使用。安全解压，拒绝越界路径、软链接及冲突覆盖。校验外层、合并后清单和内层首页包。原 Demo、视频和 PDF 用于行为、视觉和性能比对。旧 START、补丁、`tools/rounds.py init` 和无限轮次策略失效。

| 固定文件 | SHA256 |
|---|---|
| `Yujian_Main_01_Dev.zip` | `356f1f3dd82fa2e09c4075f5ae9a1e3d593367b91c10db2132cdf3553e783823` |
| `Yujian_Main_02_Experience.zip` | `fbbb78ee4e3206a30193c8784aeb193caf801ad9491bea51c0d5793e45752041` |
| `Yujian_Main_03_Core.zip` | `a8fcd636308c7588bce5f9730e1cec8e9e1188e0bd94a4e0eb2c8b40641d9376` |

### G0.2　新台账与优先级

1. 仓外生成 `baseline-157.csv`、`failed-15.csv`、`blocked-88.csv`、`guard-54.csv`、`issues.json`。保存原编号、路径、前置、预期、原状态、首败、问题 ID、原因、影响范围、需要补的证据。统计重叠和缺失，按旧 ID 并集核对 157。先独立核验历史 P0、8 条插桩失败和 API 28 七组，建立多对多关联，未匹配项另表。
2. 对 88 条逐行找出**第一个没有满足的前置条件**。区分应用缺陷、测试定位、资源与数据、权限和系统限制、设备与服务、取证失败、前序路径中断。按相同根因归组，并标明每组解除后可独立复测的 ID 数。先处理两个 P0，随后修复能解除最多主链阻塞的真实共因，再处理其余失败、视觉、性能和适配。不能把修复前置条件等同于下游通过。
3. 使用附录 A 辅助核对。新 `functional-rounds.json` 保留原 157 个 ID 和原文，绑定旧 plan 摘要。`max_rounds` 必须为整数 3，私有新计划摘要另算。原 157 项之外的新 P0 断言、补充回归和独立 CI 各自建表、逐轮复测，不能扩大或缩小原分母掩盖失败。
4. 先运行 `python3 scripts/check_functional_rounds.py "$RUN/functional-rounds.json"`，每轮封存、集中修复前、SSH 恢复和最终交接均重跑。明确处理退出码。`1` 表示安排首轮或下一批，`0` 表示功能台账通过，`2` 表示校验异常须纠正记录，`3` 表示联合诊断停止自动修复。不能因 shell 的 `set -e` 把正常的 1 当作崩溃，也不能吞掉 2、3。任何更早的安全限制优先。
5. 旧问题用原 ID，已无 ID 的新症状才新编。每条结果含 `status/evidence`。仅 `FAIL` 填非空 `issues` 数组，`BLOCKED/NOT_RUN` 填 `reason`，关联阻塞问题另存映射表。问题表含 `priority/symptom/steps/expected/actual/location/cause/first_evidence/analysis`，根因等级用 `CONFIRMED/PARTIAL/HYPOTHESIS`。另记录旧问题未重新观测的状态，受阻不算关闭。

## 05　G1　先复现并修两个 P0

先在允许的本地隔离环境以旧版本或同源已有失败证据重建最小失败路径。每个 P0 先补能在旧行为失败的回归断言，再实施最小生产修复。保留旧证据。定向复现不用再全跑旧包，不能用定向测试替代首轮 157 条。

### P0-A　GUEST-OWNER 游客迁移与档案归属

**已核实的起点**　参照主干 `app/src/main/java/com/yujian/ai/YujianApp.kt`。登录和注册写入 session 后调用 `adoptGuestArchive`。旧版把 `guestMigrationPending` 置为 true，失败路径可能未退出。档案加载函数按当前登录 ID 建立 `archiveOwnerKey`，却在 `active == null || guestMigrationPending` 时读取本机游客记录和统计。即使成功迁移，等待窗口也存在串档风险。只在 finally 清布尔值不能解决竞态。

**修复要求**

- 区分“当前可见档案属于谁”和“后台在为谁迁移”。登录后只允许读取当前账号来源的数据。迁移中、出错或离线时显示同账号已验证缓存、加载或重试态。空数据与未解析分开。切换用户立即失效旧快照，包括首页统计、详情、筛选、日历、鱼鉴点亮、手账、媒体、鱼境缓存、保存飞入及首次鱼获判定。禁止把游客记录换标签显示给登录账号，禁止用清空本地数据解决。
- 从 `ui/home/CatchArchiveState.kt` 的 `beginLoad/failLoad`、`application-core/.../catches/GuestCatchRepository.kt` 的 `migrateToRemote`、`CatchLocalOverlayStore.kt` 和 `UserSessionManager` 追踪读写。核对用户名空间与既有 `guest:`、`auth:`、裸 userId 的对应关系。不可盲改存储键使旧档丢失。核查手记、媒体、几何和迁移映射仅按记录 ID 查询造成的跨账号风险。旧记录无法证明归属时安全保留并隔离。
- 迁移任务绑定源游客、目标账号、会话代次和请求代次。新旧账号切换、退出、重登、401 和后台返回时校验当前所有者。取消传播正确，旧响应不能更新新账号、关闭新任务、弹错提示、触发旧会话退出或误删本地资料。登录和注册两条入口走同一规则。
- 保留幂等 clientRecordId 约定和逐条迁移。上传后服务端回读、身份及元数据匹配、映射持久化和必要的本地附件迁移成功，才允许移除对应的已验证本地内容。中断、部分成功、旧映射 404、重启与重复点击可恢复，已写远端不能二次新增。归属未确认的残余记录不得自动迁给另一个账号。保持原照片、真实 Mask 和业务记录，不跑线上真实迁移。
- 诊断只记录匿名 owner 类型、会话代次、来源、条数和结果，不记录账号、令牌、照片路径和位置信息。

| 必测分支 | 核心断言 |
|---|---|
| 游客有两条记录，A 有一条，B 无记录 | 迁移前、中、失败后每次发射状态和可见帧均无串档，包括统计、详情深链与媒体 |
| 首条失败、首成次败、全部成功、映射写入失败 | 只清理已验证且可恢复的记录，失败条目和照片仍在，重试只补未完成项 |
| 游客→A→退出→B、A→退出→A、登录和注册入口 | 旧成功、旧失败和迟到 401 都不能污染新会话 |
| 网络中断、取消、旋转、进程死亡、重启、离线 | 无重复迁移、跨账号读取、错误统计、数据丢失或永远 pending |
| 同记录号跨账号、双击保存、重复提交 | 编辑、手账、影像、鱼境和统计均以正确身份回读，保存至多一次 |

**关闭条件**　旧版实证或可重复的失败测试、新版自动测试、独立 API 36 真实应用 UI 路径、持久化快照及重启核对全部成立。使用私有测试数据、可控测试服务或仅测试源集的故障注入，必须走真实生产归属与存储代码。桩只证明对应层，真实账号端到端另列。仍有任何无法排除的跨账号显示或删除风险时保留 P0，禁止向用户推荐安装。

### P0-B　API 28 有鱼获首页崩溃

**已核实的起点**　`app/src/main/java/com/yujian/ai/ui/home/aquaglass/AquaGlassUnifiedMaterial.kt` 约第 56 行。旧版已在构造前判断 SDK，但公共 Compose 路径中的 `remember` 结果类型仍可产生对 `android.graphics.RuntimeShader` 的 DEX 类型解析。独立 CI 的 `data-sanitization` 进入有数据首页时进程崩溃。

**修复要求**

- 拆出独立 API 33+ 渲染实现，入口先依据系统版本、硬件画布、资源有效性选择安全路径。旧系统可能加载到的公共类、字段、方法签名、泛型返回、类型转换和 Compose 生成 lambda 中不能提前解析 API 33 专属类型。检查 `remember`、Paint、RenderEffect、R3 水体、气泡、玻璃和快门路径。不能仅加注解、包一层 try/catch、改 minSdk 或跳过首页。
- API 24–32、软件绘制、shader 创建/编译失败、无效纹理走正式 Canvas 降级。保留水体与玻璃层次、照片裁切、数据、所有控件和触控。API 33+ 恢复原生光学效果。禁止全局禁用 AGSL、移除材质或使用空白占位过关。
- API 28 必须复验冷启动、有记录首页、滑卡、详情往返、返回相机、后台恢复和重启。主动模拟着色器故障和软件路径。API 36 验证正常硬件路径及异常回落。按原合同补可用的低版本边界。检查实际 DEX 的可达公共路径和崩溃堆栈，允许受保护的新系统独立类持有新 API 符号，不能以全 APK 搜不到字符串为验收条件。
- 关闭至少需要 API 28 实际进入有数据首页、原崩溃断言和数据展示断言执行完、API 36 主路径无回归。另核对最终 SHA 的独立 CI。只有本地证据时标明 CI 待验。严禁给出“华为已实机验证”的替代结论。

## 06　G2　解除旧失败与阻塞，修复测试链

对对上期 15 条失败逐 ID 重现，不能以 API 28 七组主日志的 14 个异常记录代填。每个失败至少有可复验步骤、异常首帧或日志、影响范围、根因假设、代码位置、修复差量、对应新测试、复测状态。88 条阻塞逐一填写解阻路径与实际复跑结果。每条无法解除的阻塞必须有最小复现、具体缺什么、已尝试什么以及还能做什么。

**对照上次独立 API 28 的七个必跑组。** 以下是排查起点，执行时读取最新工作流、`scripts/run_android_runtime_gate.sh`、`scripts/android_runtime/gates/`、测试源码、归档内 `runtime_gate_result.json`、`instrumentation.log`、模块结果和原始日志。旧运行的任务可用 `gh run view 52034842066 --repo "$REPO" --json jobs` 获取。不把局部测试成功当作整组通过。

| 组别 | 历史首败与本轮动作 |
|---|---|
| `data-sanitization` | 先解决 RuntimeShader 崩溃，再实际验证脏值隐藏及合法地点保留。应用不崩溃只完成了一半。 |
| `normal-home-v1` | 22 项中 4 失败。核查 `home_normal/fish_record/sample_recent_catch.jpg`、`normal_home_runtime_v1/config/runtime_manifest.json` 属于退役路径、测试夹具或合法运行资产。修复实际快门图像边界测量与多竖屏比例等待。不得把缺失样图塞入生产包。 |
| `camera-runtime-v1` | 首页自动化未找到真正的拍照入口。核查空/有数据首页、可见性、权限、语义和稳定时机。点击实际控件，验证 CameraX 生成 JPEG、解码、方向、进入识别。相册成功不能替代拍摄成功。 |
| `recognition-frozen` | 核查 `RecognitionFirstCaptureGuideRuntimeTest`、`RecognitionFrozenFlowEmulatorTest` 类是否移除、更名或未打包。修复旧 runner 与真实现行覆盖的映射，绝不恢复退役引导或创建空测试。复核夜间样本预期 CCW90 实得 ORIGINAL、三项检测金标缺失、API 28 相册预检写媒体库权限和 `contourFollowsConnectedMaskAndBuildsOneClosedSmoothPath` 失败。这些属于不同检查层，独立留证。 |
| `fish-guide-v1` | 17 项中 5 失败。逐一复验零鱼获安静态和未筛选拍摄入口、知识和真实数量、减少动画仍可滑动、点亮与未点亮可交互、五位置知识轮播有边界。复查列表滚动节点、可见范围、触控注入、语义与数据加载，区分产品不可操作和测试脚本失配。 |
| `login-v2` | 原定 26 项，9 项成功后整组 180 秒超时。定位注册错误与加载态、键盘焦点和异步等待。补齐每项终态，避免一个挂起吞掉其余用例。优先去除不受控等待、隔离状态、缩短初始化。如需拆组必须保持完整发现清单与总失败传播。 |
| `empty-home-v2` | 主测试通过，`EMPTY_HOME_V2_EVIDENCE_COMMAND_FAILED`。检查启动、进程、取证命令、权限、传输、文件大小、PNG 实际解码、视频帧与时间戳。原测试和取证都成功后才能关闭。 |

### 测试设计与修复底线

- 追到实际画面、数据、动作和时序，先确定是产品回归、过期测试、资源、测试数据、环境还是证据问题。旧断言只有在冻结合同明确替代时才可等价迁移，留存旧测项→新测项→同等或更强断言的映射。复查测试发现列表、实际执行数、每项结束回执、失败及跳过数。禁止减断言、无条件放宽超时、跳过失败、伪造点击、吞异常、忽略空套件或让不产证据的组通过。
- 测试夹具只进合法测试源集或测试私有目录。测试授权与正式权限分离，API 28 的媒体注入用测试侧适配方案。不扩大普通 APK 权限。恢复金标需找回可信原始输入、版本与预期，不能把当前错误输出录成金标。方向和轮廓问题先还原 EXIF、坐标变换和真实输入，保护原模型、Mask、强弱阈值与判定协议。若根因确属 V10.1 独占实现，提交可复现实验和交接清单，禁止跨分支修复。
- 自动化定位优先稳定语义与可见控件，检查实际动作后果。按状态和首帧回执等待，避免固定 sleep、大量坐标点击。可串联多个用户场景减少冷启动，每条用例保留独立断言及证据时间点。断在上游时，保留原阻塞，使用隔离的合法前置状态验证独立下游。上游恢复后必须重新通过完整原入口才可关闭对应全链用例。
- 只记录必要 Debug 诊断。用本轮随机匿名标记关联 attempt、owner 代次、页面、记录、保存与回读、事件耗时和首次失败。限定采样频率，错误要可定位到文件及函数。不得把原始私照、身份、Token、经纬度或含隐私的 logcat 放入 GitHub。

## 07　G3　每轮必须完成的 157 项复验

原清单是执行依据。以下是穿过多条用例的真实操作路径，用来组织执行，不能取代逐行测量。将每条 ID 关联前置数据、输入来源、路径、断言、复验脚本、证据与负责人。每轮按同一冻结配置涵盖历史成功、失败和解除阻塞后的全部可执行项。

| 路径 | 验证重点 |
|---|---|
| 01 空首页 → 首获 → 有数据首页 | 游客合法样本、空态、统计 0→1、首张主卡、详情 ID、重启 |
| 02 相册历史补录 | 真实横图、竖图、极端比例、人鱼合照、EXIF、手动改历史日期，B 面回 A 后「保存并补充」，编辑、返回、重新打开 |
| 03 快门与实拍 | 首页 540 ms 双波、权限拒绝与恢复、快速连点、转场中返、横竖拍摄、闪光、重拍、相机返回 |
| 04 水色流光与正式识鱼 | 长短等待、四角、双段、取消重选、前后台、无鱼/低可信/无有效 Mask、两圈真实轮廓、凝字、庆祝与结果接续 |
| 05 双保存 | A/B 两面，「保存鱼获」返首页、飞入及统计只增一次。「保存并补充」进详情。验证空长重、真实长重、重复点按、失败重试与撤销 |
| 06 有数据首页 R3 | 单卡、多卡、左右滑动、气泡/水体/玻璃、冷加载、无错图、缺图、点击和回到原记录 |
| 07 结果、详情与原图 | A/B 连续翻转、蒙板层级、全屏原照双击/捏合/下拉、滚动、编辑、保存后重启回读，无矩形贴片和主图闪失 |
| 08 我的鱼获与筛选 | 历史搜索、无结果、跨月吸顶、鱼种/日期/长重、草稿取消、确认重排、清空、锚点恢复。使用独立数据核对 17→7→17 |
| 09 日历与手账 | 跨月跨年、空日、选日、改日期后统计与排序，手账 R4 展开、保存、取消、重启 |
| 10 鱼获记忆 | 补图、视频、拍照、播放、重拍、取消、权限、失效文件、移除确认及关联保护 |
| 11 鱼鉴与知识 | 五个历史失败项目逐一复跑，包含关闭动画、弱网、空态、真实鱼获关联及返回 |
| 12 账号、安全与隐私 | 游客与已登录测试状态、注册、账号校验、头像裁剪、昵称边界、统计三入口、授权撤回、隐私协议、密码与退出确认。禁用真实个人账号迁移 |
| 13 跨页面和异常 | 多尺寸、键盘、大字体、无障碍、拖动打断、旋转、分屏、低帧、离线、迟到回调、强停重启、连续使用及内存回收 |

**真执行标准**

1. API 36 主验建议 720×1592、315 dpi、字体 1.0。记录 AVD、Android 版本、ABI、图形后端、内存、Insets、输入数据版本、包名、实装摘要和开关。安装确认唯一目标，不覆盖旧测试者数据。低版与尺寸测试用同一候选，按合同另外记录环境和差异。对专属测试设备做的临时系统设置在 finally 恢复。
2. 优先使用既有获准测试图片，以真实相册和真实 CameraX 入口分别进入，覆盖不同鱼种和困难照片。无可用鱼景时，CameraX 拍到无鱼只能计为拒识出口通过，另测真实相册正例。严禁固定识别结果、塞样图、直接跳结果页、强制绘制/起游，或把空帧、仅有回调和单测截图当成端到端通过。
3. 正式识鱼演出从 S0 单独计时，目标 6200 ms。模型等待、等待流光、两圈绘制、结果首帧、首个可操作时刻分别记录。测量快门双波 0–540 ms、详情照片约 395 ms、翻面约 890 ms、最后 520 ms 交接、滑卡和弹层，按原合同判断。性能与录屏分开，不能靠延长时钟或缩短冻结视觉消除失败。
4. 原版基线优先复用已校验的同源历史影像，缺关键段再补录。新首轮和最终轮各收一次完整代表主链原速录像，可分段接续，中间轮补录变化与首败。合同要求的其他必录段照做。按真实 PTS 解码，保存逐帧索引、对照图、首异常帧、持续时间和图层。按同一业务事件对齐冻结 HTML、MP4、PDF 和 APK，逐帧检查角落流光、双波、照片接力、翻面蒙板、吸顶、触摸反馈。截图相似或静帧通过不能代替运动验收。
5. 按合同复验 320×713、390×844、430×932、768×1024 逻辑尺寸、横屏、868×1920 与 1080×2400 物理尺寸，字体 1.0、约 1.15、至少 1.3 以及手势/三键导航。低版本和关闭 shader 独立验证。无录屏测冷首按、10 轮热按、连续滑卡、反复相机/原图、静置、P95 帧耗、超帧率、峰值 PSS、首个可交互时刻及 APK 体积。报告样本量、设备和与基线的差值。模拟器不能代签触感、华为实机和性能验收。
6. 每项必须记录 `case_id / round / build / input / precondition / action / expected / actual / assertion / status / evidence / first_failure / issue_ids`。按原标准判断，未到达和缺必需证据均不能 PASS。每轮输出 `PASS+FAIL+BLOCKED+NOT_RUN=157`，实跑数为 `PASS+FAIL`。原 54/15/88 三组分别输出状态迁移矩阵。只有解除原阻塞并实际得到 PASS 或 FAIL 的项目才计入解阻数。另报其中真正通过数。用例数、唯一缺陷数、JUnit、API 36 插桩、API 28 CI、视觉、性能、外部验收分栏，不能相加混算。

## 08　三轮机制　第一轮修透共因，后两轮验证收敛

**每轮开始前**　先完成针对性修复和必要定向自测，再冻结单一候选。候选冻结后不可边跑边改应用、测试代码、配置、样本预期或脚本。每轮记录 source SHA、配置、测试 APK、主 APK SHA256、设备和 run_ref。ADB/SSH 中断或证据传输失败时，保留同轮首败并续跑欠项，不能抹去有效失败。封存后只读。同轮禁止拼候选、跨轮借 PASS。改产品或改变测试判定的重新构建必须用下一轮完整重验。不能把修复批次藏在所谓冒烟测试中。

| 整轮 | 封包前集中工作 | 封包后验收重点 |
|---|---|---|
| R1　修 P0 与解阻 | 基线复现、两项 P0、解决 15 条已知失败中可定位问题、清除 88 条共同前置、恢复测试数据和取证。在首包前完成能做的修复，禁止仅重复旧报告 | 原 157 条全部过表并实跑，先测 P0 和历史首败，再按共享路径覆盖全部。补日志、取首败、建立剩余根因表。这里的补日志限已冻结的可配置采集工具 |
| R2　集中修复 | 基于 R1 实证合并同根问题，处理卡住用户主链的剩余缺陷、测试根因和视觉回归，补缺失埋点。先定向验证再冻结 | 从头完整复测全部 157 条，含 R1 通过的项目。加强账号快速切换、旋转、重启、重复保存、权限、弱网、旧版及多尺寸，验证旧问题是否复发 |
| R3　严格收口 | 基于 R2 首败完成最后一批集中修复，不新增设计，先检查两项 P0、测试完整性和候选可交付性 | 再跑 157 条、全部新增回归及原合同强制项，核对视觉和性能。封包后只采证和分析，不能修改产品或新建第四个候选 |

- 前两轮也要满足原有必测标准。逐轮加深的部分是挑战条件和取证精度。目标为 157/157 可判定且通过，两项 P0 均关闭，旧 15 条逐一有结论，88 条均解除并实测，原 54 条无复发。不能凭平均分或自设百分比放行。
- 每轮先审计，再一次性追加真实结果。输出 `run_ref`、单轮缺陷 ID、各级数量、净变化、新增/持续/复发/关闭、每组状态流向、未验证映射及下一批修改依据。老问题变 BLOCKED 仍是未关闭。已有成绩若未改善，必须换诊断方法、说明已排除假设，不重复盲测。
- 发现新 P0 立即停止危险动作并保全现场。遵守同一门禁首次尝试加最多两次自动修复的上限，按 task_id + source_sha + gate_id 与历史记录判定。按评估器及安全条件取先到的停止点。若只剩受阻项且脚本给出 `INCOMPLETE_COVERAGE`、连续停滞、失败预算耗尽、无安全执行路径或已到第三轮，则停止自动产品修复并联合诊断。不得为继续跑而虚构失败。全部通过可提前交付。提前停时写清原因、已用轮次及缺口，不强凑三轮。
- 整轮停止后允许按授权核验已有代码、观察 CI、下载核实产物、整理证据。需改代码的 CI 失败仅在还有合法下一轮时编入该轮，先修后全量复测。已达上限或收到停止判定就保留证据并报告。不能把变化后的包当成已验候选。

## 09　G4　软件门禁、提交与 V10.1 交集复核

1. 复核仓库要求的准入、控制面、功能矩阵、资源与健康检查，使用现场 Wrapper、JDK 21 及原 CI 配置。最少运行下列软件检查，并补运行涉及模块的 AndroidTest、资源打包、运行时合约、截图/录屏可用性及本轮新增的测试。保存 XML、逐项退出码、通过/失败/跳过及缺失类清单。禁止在同一输出目录并行 Gradle 构建。

```bash
python3 scripts/validate_control_plane_admission.py
python3 -m unittest discover -s tests -p 'test_functional_rounds.py'
./gradlew --version
./gradlew --max-workers=2 projects
./gradlew --max-workers=2 test
./gradlew --max-workers=2 :app:lintDebug
./gradlew --max-workers=2 :app:assembleDebug :app:assembleDebugAndroidTest
```

2. 在本地保存精确候选，遵守源码门禁。必要时使用合规的仅本地 main 候选提交绑定本轮。若制度要求先验再提交，则保留基准 HEAD、整份差量摘要（含新增文件）、配置、构建日志、dirty 标记并在提交后重建核对。不得把旧二进制冒充新提交。`SOURCE_SHA` 必须是构建时真实 Git SHA。编译成功和 AndroidTest 已安装均不代表执行通过。
3. 只暂存精确核准路径。核对 `git diff --check`、已暂存范围、测试资源、密钥和私照。源码提交与其后的状态检查点分离。按 `STATE_UPDATE_PROTOCOL` 和当前校验器，必要时只在 `PROJECT_MASTER_STATE.yaml`、`WORK_EXECUTION_STATE.json`、`harness/build-log.md` 中记录真实进展。`source_sha` 必须指向已验证的真实祖先，检查点不可自引用。状态提交后验证来源与状态之间无未验代码、配置或合同变动，重新运行主干准入。分别记录代码 SHA、状态 SHA、推送 SHA 和 CI 的 head_sha。
4. 远端推进时先保全本地候选及补丁，判定是否有产品或协议变化。不得强推、rebase、覆盖他人提交或自动处理交集。只有能按授权安全同步并在剩余预算内重新验证时才更新基线。超出预算则留差量和精确冲突报告。不得绕过仓库规定的必需检查。未达正式发布不是放弃开发验收包的理由。

**推送前做以下对照**。只读获取远端识鱼分支提交及共同祖先，使用 GitHub 比较或 Main clone 内只读获取对象，不写另一个工作区。使用 NUL 分隔路径，不能靠截断的 GitHub 文件列表放行。

- 以最新远端识鱼 tip 与拟推 Main tip 的唯一 merge-base 为起点，双方分别 `git diff --no-renames --name-only -z BASE TIP --`。比较路径交集和禁改的受信任文件，记录现存与本次新增交集的区别。若识鱼 tip 仍是 Main 祖先，远端独有路径可能为空，还需考虑未推送在途写集。
- 读取 GitHub 中现有识鱼 CI 的状态，避开其正在执行依赖当前 Main 的准入检查、合流验证或共享文件写入窗口。存在确认冲突时保留本地交付，先完成不冲突的准备，按第 03 节处理。绝不在别人的仓内操作、替它同步或改变它的 CI。没有交集也不能承诺对不可见的未推改动绝对无风险。
- 新候选符合主干所需的准确源码门禁、已排除危险数据路径、没有阻止推送的冲突后，按已授予范围使用 `git push origin HEAD:refs/heads/main` 普通快进推送。避免每轮反复推送，优先本地收敛后一次推送。主干推送受保护时按真实策略记录，不能借用识鱼分支打包或降低保护。

## 10　G5　GitHub Actions 生成华为真机验收 APK

**只认最终准确提交。** 读取最终 SHA 的 `.github/workflows/android.yml`、`.github/workflows/control-plane-admission.yml`、`scripts/ci/package_v21_build_only_apk.py` 和当前 ABI 合同。下列输入已对照上期两次运行。若工作流已变，重新核实实际定义，禁止猜工作流或改受信任文件。先观察同 SHA 的主干常规 Android CI 和控制面 CI，再串行完成以下两次手动任务。不要向 main 推送只为了打包的空提交。

### 10.1　区分两个工作流输入

```bash
REPO=pan277942135/Yujian_App_Aistudio
FINAL_SHA=$(git rev-parse HEAD)
test "$(git branch --show-current)" = main
test "$(git ls-remote --exit-code origin refs/heads/main | cut -f1)" = "$FINAL_SHA"
gh run list --repo "$REPO" --branch main --commit "$FINAL_SHA" --limit 50 \
  --json databaseId,workflowName,event,headSha,status,conclusion,url
```

先记录已有 ID。已存在完全一致且有可核验证据的成功运行就复用，正在运行则跟踪，不能重复触发。每次新触发前再次核对远端 main 和预期 SHA，记录 UTC、输入和已有运行。`--ref main` 绑定分支当前值，不能假定它永远等于本地 HEAD。

**A　API 28 独立运行**。仅须执行时触发一次。

```bash
gh workflow run android.yml --repo "$REPO" --ref main \
  -f build_only=false -f runtime_backend=github-hosted \
  -f run_runtime_parity=false -f run_kf00_visual_runtime=false \
  -f run_recognition_result_handoff=false -f api36_kvm_preflight_only=false
```

找到对应运行，等待结束，读取七个必跑组的实跑、收尾和工件。逐组检查异步任务、取证、断言和跳过，不能只看工作流总色。历史可选组保留原规则，若另有合同强制要求则单独满足。API 28 失败时区分新产品问题与独立设施问题。确认新 P0 时暂停推荐安装，保留原始诊断。禁止再开未授权轮次。

**B　华为 ARM64 NORMAL Debug 打包**。与 A 串行，同一个最终 SHA。通过仓库必需门禁并允许在该提交构建后执行。独立证据不足时仍可在已授权、已推送的安全提交上保留 CI 诊断制品，不得把未过关的包宣传为已验收。生成 APK 是交付目标，真机验收由用户在拿到包后执行，不能把待真机回传当作打包前置条件。

```bash
gh workflow run android.yml --repo "$REPO" --ref main \
  -f build_only=true -f runtime_backend=github-hosted \
  -f run_runtime_parity=false -f run_kf00_visual_runtime=false \
  -f run_recognition_result_handoff=false -f api36_kvm_preflight_only=false
```

该模式按现行工作流添加 `-PyujianAcceptanceAbi=arm64-v8a`，跳过设备任务。绝不能以 B 的绿色结果抵消 A 的失败。不要开启 V10.1 九开关、PreQA、旧实验开关或物理设备专用任务。保留 Main 正常包的默认行为，包括水色流光与首页实际开关。

### 10.2　锁定 run 并核验交付

- 以仓库、工作流路径、`workflow_dispatch`、分支 main、UTC 窗口、新 ID、head_sha 和 build 作业日志里的 `WORKFLOW_DISPATCH_INPUTS` 匹配。两个 dispatch 使用同一个 yml，以 `build_only` 值区分。多个匹配时检查每个 ID，禁止直接拿 latest。等待到终态。网络断线恢复时检查已有 run，不重新触发。不得取消其他任务的工作流。
- `gh run view "$RID" --repo "$REPO" --json headSha,headBranch,event,conclusion,jobs,url` 确认，查看 `gh api "repos/$REPO/actions/runs/$RID/artifacts"`。只下载本次打包运行 `YUJIAN-V32-DEBUG-APK-<完整FINAL_SHA>`，确认未过期、唯一、源码一致。取证保存 build-only 任务的 ABI 输出和 `ACCEPTANCE_APK_CONTRACT=PASS`。使用附录 B 复核，拒绝用通用包、上轮包、Release 或本地包替换。
- 核实 ZIP、`SHA256SUMS`、`apk-provenance.json`、APK 实际 SHA256、字节数、AndroidManifest、签名证书指纹、`com.yujian.ai.uiv2`、只含 arm64-v8a 原生库、正常模型和资产、无私有素材/测试夹具。核对 CI 源码、编译参数、默认开关和实际产物的一致性。对比原始 arm64 与本次测试 x86_64 的来源和允许差异，两种 ABI 不要求 APK 二进制相同。
- 只给一个推荐下载入口。用 API 返回的仓库、实际 RUN_ID 和 ARTIFACT_ID 生成 `https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/<RUN_ID>/artifacts/<ARTIFACT_ID>`，同时提供运行页备用链接、实际到期时间（北京时间）、解压后文件名和 SHA256。说明登录有权限的 GitHub 账号，下载的是 ZIP，解压后安装 APK。不给虚构直链、带令牌链接和未经授权的公网分享。调试签名不同保留旧应用，在隔离设备或系统空间测试，禁止为方便安装直接卸载旧应用。
- 两项 P0 无充分证据排除或有高风险时只能标 `DIAGNOSTIC_ONLY / DO_NOT_INSTALL`，不给普通用户推荐安装。若因未达到推送前置、分支交集、CI 权限或制品不匹配而无法生成有效包，明确写 `CI_APK_BLOCKED`，附具体错误、保留成果和可续做动作。不得用本地构建冒充 GitHub CI。未完成或未通过的检查逐一保留。

## 11　G6　恢复、交付和最终汇报

每次关键节点及约每 15 分钟将恢复点原子更新至本期 RUN。写入批次、旧台账来源与摘要、原/新计划摘要、当前轮次、已用与剩余预算、设备与构建身份、已验/未验 ID、首败索引、未提交差量、CI ID、下一动作。维护独立阶段记录，禁止依赖 `/tmp` 或终端滚动历史。断线时先核现有进程，再查看 RUN 内的 `RESUME.md` 与累计台账，遵守原轮次和精确候选。

最少交付下列文件，全部保存在本期仓外私有目录。方便我复盘的脱敏报告与 CSV 另打一个小包，原始视频、日志和设备信息保留本机。仅用户明确批准的测试材料可进入适当的 CI，禁止推私照与私有证据。

| 内容 | 文件 |
|---|---|
| 恢复与来源 | `RESUME.md`、`Handoff.md`、`Source_and_CI.json`、`V101_Isolation.md`、变更和回退说明 |
| 完整用例 | `baseline-157.csv`、`failed-15.csv`、`blocked-88.csv`、`guard-54.csv`、`functional-rounds.json`、`Round_01/02/03` 各实际完成轮次的逐行结果 |
| 诊断 | `P0_GuestOwner.md`、`P0_RuntimeShader.md`、`Issues.csv`、`API36_Instrumentation.csv`、`API28_7Gates.md`、`CoverageTransitions.csv` |
| 视觉和性能 | `FrameIndex.csv`、`VisualDiff.md`、`Performance.md`、设备与实装包清单 |
| 华为验收 | `Huawei_QA.md`、工件链接与有效期、原签名核验、原始 CI APK 及摘要、`SHA256SUMS` |
| 可分享摘要 | `Main_Stability_157_Redacted.zip`，含完整脱敏 157 行、两项 P0、失败及解阻明细、重要证据索引、交付和断点。重开校验 CRC 和摘要，禁止公开上传 |

`Huawei_QA.md` 先列能否安全安装与数据保护，再给普通用户可直接操作的 10 分钟路线。至少包含空首页、真实相册识鱼、水色流光、首次保存、主卡滑动、快门双向水波、实拍与权限、双保存、详情翻面、原图、手账、筛选、鱼鉴和重启。每步写预期、失败标志和需要回传的最少脱敏材料。登录迁移风险未解除前严禁让用户用真账号试错。API 28 的通过由开发方取证，不能交给华为 Android 16 用户验证。

最后只给用户一屏结论，详细证据进文件。报告至少含以下信息。

1. 主干实际推送 SHA、Android 源码 SHA、三轮已用次数与停止条件，V10.1 交集和隔离结论。
2. 两项 P0 各自的修复、旧版失败与新版通过证据，是否仍有安装限制。
3. 每轮 157 项的四类结果和实跑比例。原 15 条修好几条、原 88 条中多少真正开始执行及多少通过、原 54 条保持几条，分别列剩余 ID。新增问题单列。
4. 真实相册和拍摄主链、JVM、API 36、API 28 七组、逐帧及性能、GitHub 各类 CI 分开报告，不使用一个 PASS 盖过其他失败。
5. `FUNCTIONAL_PASS / JOINT_DIAGNOSIS`、`CI_APK_READY / DIAGNOSTIC_ONLY / CI_APK_BLOCKED`、`HUAWEI_DEVICE_PENDING` 和 `RELEASE_NOT_AUTHORIZED` 各按实情。允许安装时提供唯一推荐 CI 包和验收单，未完时给三个最高影响根因与最小下一实验。不启动第 4 轮。

**执行从现在开始。先做 G0，随后按依赖自主推进到真实可交付边界。下列附录只提供本机核验辅助，禁止执行旧包内改变策略的脚本。**

## 附录 A　复用原始 157 条、校验新旧台账

将本节 Python 代码单独保存为本次 RUN 的 `reconcile157.py`，只操作本期仓外文件。`OLD` 指向已核验旧版完整三轮 JSON，`NEW` 指向本次 RUN 下的 `functional-rounds.json`。先只读执行 `python3 "$RUN/reconcile157.py" "$OLD"`。首次且新台账不存在时才运行 `python3 "$RUN/reconcile157.py" "$OLD" "$NEW" --init`。恢复与封存只运行 `python3 "$RUN/reconcile157.py" "$OLD" "$NEW"`。若旧数据分散则无损转录并保留来源、差量和原件，绝不改动原件或编造旧轮次。脚本校验身份与统计，真实证据仍须核查，仓库评估器仍须另跑。

```python
import argparse, collections, hashlib, json, os, pathlib

FROZEN = "b7e81a3b07c15ce1d83267d57d21795a494e855fa250b2010100c0b8fdb5afef"
STATES = ("PASS", "FAIL", "BLOCKED", "NOT_RUN")
def check(ok, msg):
    if not ok:
        raise SystemExit(msg)
def unique(pairs):
    obj = {}
    for key, value in pairs:
        check(key not in obj, "duplicate key " + key)
        obj[key] = value
    return obj
def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
def statuses(row, i, key, cases):
    check(row["round"] == i and row["plan_sha256"] == key, "round or hash mismatch")
    check(set(row["results"]) == set(cases), "missing or extra case IDs")
    result = {k: v["status"] for k, v in row["results"].items()}
    check(set(result.values()) <= set(STATES), "bad status")
    return result
def counts(values):
    c = collections.Counter(values)
    return tuple(c[s] for s in STATES)
ap = argparse.ArgumentParser()
ap.add_argument("old", type=pathlib.Path)
ap.add_argument("new", type=pathlib.Path, nargs="?")
ap.add_argument("--init", action="store_true")
args = ap.parse_args()
old = load(args.old)
base = old["plan"]
check(digest(base) == FROZEN, "legacy plan digest mismatch")
cases = base["cases"]
check(isinstance(cases, dict) and len(cases) == 157, "expected original 157 cases")
check(len(old["rounds"]) == 3, "missing sealed rounds")
for i, expected in enumerate(((29,15,113,0),(53,3,101,0),(54,15,88,0)), 1):
    prev = statuses(old["rounds"][i-1], i, FROZEN, cases)
    check(counts(prev.values()) == expected, "legacy totals conflict")
print("verified legacy plan and three rounds", FROZEN)
if args.new is None:
    check(not args.init, "new path required")
    raise SystemExit(0)
check(args.old.resolve() != args.new.resolve(), "must not update legacy file")
plan = dict(task="YJ_MAIN_STABILITY_157_20261227",
            scope="MAIN_STABILITY_GUEST_OWNER_API28_FULL_157",
            max_rounds=3, override_ref="OWNER_20261227_MAIN_STABILITY_157_3R",
            parent_plan_sha256=FROZEN, cases=cases)
if args.init:
    os.umask(0o077)
    with args.new.open("x", encoding="utf-8") as f:
        json.dump(dict(plan=plan, issues={}, rounds=[]), f, ensure_ascii=False, indent=2)
new = load(args.new)
key = digest(plan)
check(digest(new["plan"]) == key and len(new["rounds"]) <= 3, "plan drift or round limit")
print("new plan", key, "columns", STATES)
seen_source, seen_apk, seen_run = set(), set(), set()
for i, r in enumerate(new["rounds"], 1):
    result = statuses(r, i, key, cases)
    for k, seen in (("source_sha",seen_source), ("apk_sha256",seen_apk), ("run_ref",seen_run)):
        check(r.get(k) and r[k] not in seen, "candidate or evidence repeated: " + k)
        seen.add(r[k])
    print("round", i, counts(result.values()))
    for group in STATES[:3]:
        print("old", group, "to", counts(result[k] for k in cases if prev[k] == group))
```

## 附录 B　只读核验 CI 产物示例

仅在取得打包运行 ID 后执行。已核对任务输入 `build_only=true`，`RID` 为本次准确的打包 run ID，`FINAL_SHA` 为已推的完整 SHA，`RUN` 为本次私有目录。先检查目标目录是否已有已验文件，有则复核并复用。若此前下载中断，保留中断目录，在新建的恢复目录重取同一运行的工件。示例在独立子 shell 中执行，不覆盖文件。与最终工作流实际结构不一致时先审查变化。此代码不发起 CI、不安装 APK。

```bash
(
set -euo pipefail
umask 077
REPO=pan277942135/Yujian_App_Aistudio
: "${RUN:?}" "${RID:?}" "${FINAL_SHA:?}" "${ANDROID_HOME:?}"
[[ "$RID" =~ ^[0-9]+$ && "$FINAL_SHA" =~ ^[0-9a-f]{40}$ ]]
D="$RUN/ci-arm64-$RID"
mkdir "$D"
cd "$D"
gh api "repos/$REPO/actions/runs/$RID" > run.json
gh api "repos/$REPO/actions/runs/$RID/artifacts?per_page=100" > artifacts.json
python3 - "$FINAL_SHA" "$RID" <<'PY'
import json, sys
sha, rid = sys.argv[1:]
r = json.load(open("run.json"))
if (str(r["id"]), r["head_sha"], r["head_branch"], r["event"], r["conclusion"], r["path"]) != (
    rid, sha, "main", "workflow_dispatch", "success", ".github/workflows/android.yml"):
    raise SystemExit("run identity or result mismatch")
a = json.load(open("artifacts.json"))
if a["total_count"] > len(a["artifacts"]):
    raise SystemExit("paginate artifacts before selection")
hits = [x for x in a["artifacts"] if x["name"]=="YUJIAN-V32-DEBUG-APK-"+sha and not x["expired"]]
if len(hits)!=1 or hits[0].get("workflow_run",{}).get("head_sha",sha)!=sha:
    raise SystemExit("artifact identity mismatch")
json.dump(hits[0],open("selected.json","x"))
print("artifact", hits[0]["id"],"expires",hits[0]["expires_at"])
PY
AID=$(python3 -c 'import json;print(int(json.load(open("selected.json"))["id"]))')
gh api "repos/$REPO/actions/artifacts/$AID/zip" > artifact.zip
python3 - "$FINAL_SHA" <<'PY'
import sys,json,hashlib,zipfile,pathlib,shutil
sha=sys.argv[1]
def need(value,msg):
    if not value: raise SystemExit(msg)
def hash_file(name):
    with open(name,"rb") as f: return hashlib.file_digest(f,"sha256").hexdigest()
zinfo=json.load(open("selected.json"))
need(pathlib.Path("artifact.zip").stat().st_size==zinfo["size_in_bytes"],"wrong ZIP size")
if zinfo.get("digest"):
    need(zinfo["digest"]=="sha256:"+hash_file("artifact.zip"),"wrong artifact digest")
apk="YuJian_V32_arm64_debug_"+sha[:12]+".apk"
expected={apk,"apk-provenance.json","SHA256SUMS"}
with zipfile.ZipFile("artifact.zip") as z:
    need(len(z.namelist())==3 and set(z.namelist())==expected,"inspect changed artifact layout")
    need(z.testzip() is None,"bad archive CRC")
    for name in expected:
        with z.open(name) as src,open(name,"xb") as dest:
            shutil.copyfileobj(src,dest)
manifest=pathlib.Path("SHA256SUMS").read_text().splitlines()
need(len(manifest)==2 and set(manifest)=={hash_file(n)+"  "+n for n in [apk,"apk-provenance.json"]},"checksum mismatch")
d=json.load(open("apk-provenance.json"))
keys=dict(source_sha=sha,apk_file=apk,apk_size_bytes=pathlib.Path(apk).stat().st_size,
          apk_sha256=hash_file(apk),application_id="com.yujian.ai.uiv2",packaged_abis=["arm64-v8a"],
          build_variant="debug",acceptance_contract="PASS",violations=[])
need(all(d.get(k)==v for k,v in keys.items()),"provenance mismatch")
with zipfile.ZipFile(apk) as z:
    need(z.testzip() is None,"bad APK CRC")
    need({n.split("/")[1] for n in z.namelist() if n.startswith("lib/") and n.endswith(".so")}=={"arm64-v8a"},"wrong ABI")
print(apk,d["apk_size_bytes"],d["apk_sha256"])
PY
sha256sum -c SHA256SUMS
APK="YuJian_V32_arm64_debug_${FINAL_SHA:0:12}.apk"
BT="$ANDROID_HOME/build-tools/35.0.0"
"$BT/apksigner" verify --verbose --print-certs "$APK" > certificate.txt
"$BT/aapt" dump badging "$APK" > badging.txt
python3 - <<'PY'
import json,pathlib,re
d=json.load(open("apk-provenance.json"))
cert=pathlib.Path("certificate.txt").read_text()
m=re.search(r"Signer #1 certificate SHA-256 digest:\s*([0-9a-fA-F:]+)",cert)
badging=pathlib.Path("badging.txt").read_text()
if not m or m[1].replace(":","").lower()!=str(d["signing_certificate_sha256"]).replace(":","").lower():
    raise SystemExit("certificate mismatch")
if "package: name='com.yujian.ai.uiv2'" not in badging:
    raise SystemExit("package mismatch")
print("artifact integrity verified; review real build flags, test evidence and safety separately")
PY
printf 'https://github.com/%s/actions/runs/%s/artifacts/%s\n' "$REPO" "$RID" "$AID"
)
```

上期华为 APK 的 SHA256 为 `8a72ee2ea14a0960bf6a28ca3afcc2b9ec7956cf7c7ed818cfc456476b386014`，只用来识别误取旧制品，禁止当成新包的期望摘要。附录 B 使用 Python 3.11+。校验失败时保留原件，检查是否为 API 返回、工件层级、签名或合同变化。不得删除验证步骤或复用旧包来获得绿色结论。
