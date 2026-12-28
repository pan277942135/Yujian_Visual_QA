# FLOW_R2 执行手册

## 1　开始与续接

两个窗口优先使用同一台 yujian-avd36 主机、同一系统用户，各自在独立路径工作。共享目录位于产品仓外，权限 0700。角色按启动指令选 MAIN 或 VISUAL。先记录用户指令中固定的 QA 提交为 QA_SHA，别用 Android SHA 替代。

```bash
umask 077
export BUS="$HOME/.local/share/yujian/FLOW_R2"
export ROLE=MAIN   # 视觉窗口设为 VISUAL
export SRC="$BUS/$ROLE/android" K="$BUS/$ROLE/kit" RUN="$BUS/rounds"
mkdir -p "$BUS/$ROLE" "$BUS/exchange"
```

若资源未还原，优先在私有新目录获取固定提交的 `FLOW_R2/restore.py` 并核读。QA_SRC 是下载位置。脚本在同目录找到核心包、证据和 Frozen 时完全离线；只有脚本时按参数取固定提交，冻结大文件从原不可变版本下载。两个窗口可复用对方已校验的只读还原目录，不能并发写同一个还原目录。仅在首次还原时运行。

```bash
QA_SRC="$BUS/$ROLE"
curl -fLsS --retry 3 "https://raw.githubusercontent.com/pan277942135/Yujian_Visual_QA/$QA_SHA/FLOW_R2/restore.py" -o "$QA_SRC/restore.py"
python3 "$QA_SRC/restore.py" --ref "$QA_SHA" --out "$K"
```

可替代方案为固定提交的完整目录执行 `python3 restore.py --offline --out /全新绝对路径`。不使用浮动 main 的局部资源拼接。原件包含大包，优先复用同机缓存，校验出错另存重取对应文件。还原只做文件和工具核对。正式消费设计、实施、产品检查在产品准入后进行。资料取得后读合同全文、两组边界、历史报告、核对表和对应设计，不运行旧启动单。

接续先找 `$BUS/rounds`、各角色工作目录、候选快照及交接清单，读最新状态。不得重新 init 产品工作区或覆盖保存文件。首次开工可从已同步、对象完整的本机产品仓 git clone --no-hardlinks --branch main 到各自新目录，再把新克隆的 origin 指回核实的官方产品仓并 fetch。也可直接从官方仓克隆，避免浅克隆缺少历史对象。不得在用户原有脏工作区做还原、清理或重置。两个克隆都保持本地 main，Visual 禁止 push。

```bash
cd "$SRC"
git status --short --branch
git remote -v
git fetch origin main
git rev-parse HEAD origin/main 'HEAD^{tree}'
# 完成 AGENTS、六层、状态与失败账本审阅
python3 scripts/validate_control_plane_admission.py
# 仅首次。先检查输出，再在干净独立目录运行 --apply
python3 "$K/tools/splice.py" replay "$SRC"
python3 "$K/tools/splice.py" replay "$SRC" --apply
python3 "$K/tools/splice.py" status "$SRC"
```

`splice.py` 使用临时 Git 索引，完整校验补丁、树和11个文件。重复还原识别已有候选；混合改动保全、另建新克隆。不要用 git checkout 63bf1eb2。若候选以后的工作已开始，直接用 status/audit 验证并从断点恢复，勿再调用 replay。

**主线提前变化**。先对原基线建私有临时索引验证 DEV5 重放，检查原提交是最新 main 祖先，逐个文件分辨上游已有、可迁移及冲突。Main 在新基线只移植未覆盖增量、保留上游并复验，向 V 发送新的共同树及相对新 main 的完整初始化差异、摘要和冲突说明。双方在独立干净副本校验并应用同一差异。可用临时 `GIT_INDEX_FILE` 从 HEAD 建索引，仅 add 审核文件后 write-tree。后续均显式传 `--base-tree 实测共同树`，不把新树写成 DEV5 原树。旧提交不存在、上游分叉或出现无法判断的重叠，保护现场，先完成可独立的审计并说明冲突。

## 2　并行开发与补丁

- Main 写 `$BUS/exchange/interface.md`，V 可先按合同约定改 UI。含产品 HEAD、共同树、交接字段、单位、可选参数和测试夹具。禁止共享 Gradle 构建输出、索引和设备写操作。复用 Wrapper 和缓存；资源紧张则错峰构建，开发、对照与测试代码编写可并行。
- `spec/files.csv` 有123项预分工。新增 Kotlin 文件限原有模块中 com/yujian/ai 包及其子包，命名 FlowR2Main…kt 或 FlowR2Visual…kt。视觉组可新增 app 对应 drawable/flow_r2_visual_*.xml。新资源优先现有组件。其他需要的修改走 Main 单独审查。若自动工具拒绝未列路径，先隔离新增范围，按原有清单合流，再由 Main 单独审阅、测试和记录扩展差异，不能把越界改动藏入视觉补丁。
- V 独立验证后创建不可覆盖版本 `V01`，完成后放入同名审查单与 READY 标记。Main 可在首批工作中持续处理其他任务，完成后检查交接；未收到时交付本组中间结果和可续接状态，不声称已集成，不占用不完整的首轮。若两进程同机，读共享目录发现 READY 后自动接入。不同主机仅通过已有获准的私有交接通道传递完整目录及对应摘要，禁止自动公开源码、APK或测试素材。

```bash
DROP="$BUS/exchange/V01"
# VISUAL 在自己的克隆执行
python3 "$K/tools/splice.py" export "$SRC" --drop "$DROP"
# 补 visual-review.csv、interface.md、测试结果后写 READY，包含 manifest.json 的 SHA-256
(cd "$DROP" && sha256sum manifest.json visual.patch visual-review.csv interface.md >READY)
# MAIN 在其独立克隆，先校验并查看每项变更
(cd "$DROP" && sha256sum -c READY)
python3 "$K/tools/splice.py" receive "$SRC" --drop "$DROP"
# 审查通过后
python3 "$K/tools/splice.py" receive "$SRC" --drop "$DROP" --apply
python3 "$K/tools/splice.py" audit "$SRC"
```

导出只包含相对共同树的 V 增量。Main 接收时重建视觉树校 SHA 和写集，确认 Main 增量未越界。重复接收不重贴。下一批以最新共同集成树为起点，保存审核过的相对 HEAD 的二进制完整差异、SHA-256 与写树指令，V 在干净新克隆还原同树，export、receive、audit 均加 `--base-tree`，交接目录依次 V02…，批号并非整轮号。若无视觉代码差异，交审核单、证据和明示 NO_DELTA，无空提交。Main 在集成报告中确认采纳/退回的每个文件和原因。

## 3　设备前检查和可执行验收

环境按仓库 JDK21、SDK35/Build Tools35.0.0、Wrapper。实际以当前主线为准。两组均运行针对改动与调用方的行为测试、模块边界和真实装配检查。V 至少编译 app、recognition-ui、recognition-result-components 和实际受影响依赖，含 Debug、受影响 Release 及其单测，不能只验源码字符串。Main 合流后执行所有要求的准入、资源、模型、许可证、敏感信息扫描和软件检查，按当前工作流核对名称与参数。

```bash
git diff --check
git diff --cached --check
python3 scripts/validate_control_plane_admission.py
./gradlew --version
./gradlew projects
./gradlew test :app:lintDebug :app:compileReleaseKotlin :app:assembleDebug :app:assembleDebugAndroidTest
```

检查旧测试 XML 不被重复计数，逐模块列真实分母、失败、错误、跳过、构建参数和 APK 路径/摘要。检查 AVD API36、KVM、ABI 支持与 native 库、可用空间、电源、认证测试数据和帧采集能力。无 KVM 不长跑 TCG，不在旧故障现场 wipe、卸载、清数据。普通 Debug 默认开关，从 APK 读应用 ID、签名与版本，安装后读回 base.apk 对照。安装失败、构建与采集条件不足时先修环境并保留记录。

**完整识鱼证据**。`forms/trace-frame.json` 与 `trace-fill.json` 是空表，字段由实际数据填充。截取脱敏证据不在生产逐帧写大对象。按冻结 events 顺序写实际可见动作，记录合成后裁切、可见像素、有效透明度、帧号、中间进度和证据指针。采用同一时钟的展示PTS，匿名代号只在对应尝试有效。handoffFrames 是可扩展的逐帧序列，覆盖H前、运动、末覆盖、相邻结果首帧、稳定。碰撞像素按可见字形交集实测，不把透明框当墨迹；水带用冻结同窗差分与真实帧复核。两类完整路径分别校验。每段运动至少一个实际中间帧。安全降级/取消/低置信用分支表，不送完整链，缺证据不可填默认值。

```bash
python3 "$K/tools/proof.py" selftest
python3 "$K/tools/proof.py" flow /私有证据/trace.json
python3 "$K/tools/proof.py" saves /私有证据/saves.json
```

保存表保留16个原始维度，填布尔值、证据、原因。时长字段为逻辑档，另报实际耗时、照片字节、落点、记录与统计回读。结构通过没有视觉签收效力。视频用 ffprobe 逐帧读 best_effort_timestamp_time 或等效展示时间，原速检查，再按 PTS 定位。采样不足补同候选证据，禁止插帧。离线 `Review.html` 仅作历史定位。

## 4　Main 窗口独占 R2 台账

仓外私有 `RUN` 全程唯一。使用产品校验器要求的 Python + PyYAML。脚本只管理本地执行记录，既不安装 APK，也不授予发布。仓库原校验器及本工具的正常返回值 1 表示可继续，不能将非零全部吞掉。下列每步分别执行，处理退出码后再进入下一步。

```bash
python3 "$K/tools/rounds.py" init "$SRC" "$RUN"
python3 "$K/tools/rounds.py" status "$SRC" "$RUN"
# 做好设备预检与安装读回，用 forms/bind.json 建本轮私有副本，替换每个空值
python3 "$K/tools/rounds.py" begin "$SRC" "$RUN" --input "$RUN/bind-input-01.json"
# 运行整轮，按 forms/append.json 填写59项和新增问题，再封账
python3 "$K/tools/rounds.py" append "$SRC" "$RUN" --input "$RUN/result-input-01.json"
python3 scripts/check_functional_rounds.py "$RUN/R2.01.json"
```

- 绑定文件记录 source_sha 真实基线提交、tree_sha 实际完整树、相对该提交的二进制差异摘要、应用与测试 APK SHA-256 及实装应用摘要。run_ref 唯一；changes、hypothesis、diagnosis、fix_evidence、scope_impact、visual_review、service_readiness 写入内容或私有记录指针。对比生成包与实际安装包。切勿用树冒充提交。
- begin 占用本轮并生成 `proof-01`。重复相同绑定从断点继续，换包不可占旧轮。录入时每项 evidence 取相对 RUN 的私有文件，如 `proof-01/08.md`，附其 SHA-256，包含操作/期望/实测、子项与来源索引。PASS/FAIL 的 execution 为 DEVICE；BLOCKED/NOT_RUN 与 status 同名并有 reason。FAIL 写非空 issues 数组，其他写空数组。new_issues 只填真正新症状，按原台账的 priority、symptom、steps、expected、actual、location、cause、first_evidence、analysis 九字段。cause 取 CONFIRMED、PARTIAL 或 HYPOTHESIS。旧 ID 复用，补充分析写到证据中。stop_reason 仅强制停止时填写。
- 脚本链校验 `R1.frozen.json`、`R2.00.json` 至 `R2.nn.json` 与对应 result。每轮必须同时阅读 native 和 continuity。不要编辑封账文件，下一轮复用同一路径，替换输入序号。退出0功能表通过，1可继续，2材料错误，3联合诊断。关单还须核原始媒体、真实界面与各子项。若系统限制安装或服务未开放，记录已执行检查、阻塞与可运行续接命令，未测试不得冒签。
