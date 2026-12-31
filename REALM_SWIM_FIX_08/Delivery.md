# 执行 Codex 的启动、记录及推送规程

## 1　固定合同与现场

本包来自 pan277942135/Yujian_Visual_QA，固定下载时的完整提交 Q，在应用仓外使用目录或同提交的根 ZIP。记录 Q、外层摘要和启动版本。应用仅 pan277942135/Yujian_App_Aistudio 当前 main。取得最新 B，确认不是合同仓、旧项目或其他分支，检查上游并安全快进，保留未提交及并行工作，不 reset、不 stash 他人代码、不新建分支、不发 PR。恢复时沿用原 RUN 与既有封账。

~~~bash
# 在应用主仓执行。KIT 预设为含 Contract.md 的绝对目录
export APP="$(git rev-parse --show-toplevel)"
git remote get-url origin
git status --short --branch
git fetch origin main
git rev-parse HEAD origin/main
export B="$(git rev-parse origin/main)"
# 确认工作区可安全快进及分支正确后执行
git merge --ff-only origin/main
umask 077
export RUN="$(mktemp -d)"
python3 "$KIT/tools.py" verify
python3 "$KIT/tools.py" protect "$APP" "$B"
python3 scripts/validate_control_plane_admission.py
cp -n "$KIT/ledger.empty.json" "$RUN/ledger.json"
cp -n "$KIT/report.tsv" "$RUN/report.tsv"
cp -n "$KIT/CI.receipt.json" "$RUN/CI.receipt.json"
python3 scripts/check_functional_rounds.py "$RUN/ledger.json"
~~~

轮次检查器按 JSON 的 decision 分流。RUN_SCOPE 或 FIX_SCOPE 可返回退出码 1，表示进入执行或修复。2 是输入错误，3 是 JOINT_DIAGNOSIS，4 是 PENDING_EVIDENCE。不能用全局自动遇错退出把正常开工误认为失败。

读取最新 AGENTS.md、CONTROL_PLANE_REGISTRY.yaml 注册的六层权威、当前 Work、harness/FAST_DEVELOPMENT.md、tools/visual_dev 的 README 与 START。沿用路径、准入、原始证据和真实提交约束。按最新仓规完成现场准入和缺陷基线复现。无设备则按实际可复现的生产组件和源输入推进，列明缺少实屏，遵守仍有效的停测范围。保护控制面，不可为本单禁用验证器。

签发模板经 B0 原检查器核验，plan_sha256 为 `5a6929dcaa725ad9dac65c05a2d26bd5f0c8800b576f97b5ba9a8055983c998d`，初始决策 RUN_SCOPE，剩余 2，未授权发布。此为全新 08 空模板。若已开始 08 直接续接，不能复制空表清零。读取相关私有历史，沿用稳定 issue、首次证据与实际 prior_attempts 后冻结执行摘要。公开汇总没有逐症状次数时不臆造。原 02、05、05.1 等已停测范围不重新起算。保持历史原判，尤其 D05-PREP、D05-DIRECT，不重开既有测试专项。08 只运行独立主目标及获准的相邻保护。

## 2　改代码与锁两次候选

1. 先出 B 的同机对照与故障树，记录第一处分歧。检查 app、recognition-ui、recognition-result-ui 等实际模块和变体。以 MotionIsolationTest、MotionHeadingTest、BodyProfileTest、Swim02MotionTest、SwimTest、PondR2Test、JointRealmTest、RealmArchiveRecoveryTest、HomeRealmMotionTest 和交接测试为入口，按 B 的真实类名和可用 Gradle 任务选择。补充新反例和真实 UI 测试。不要只验证 JS。普通相册和相机链必须走到修改代码。快照开关只能存在于测试层，不可进发行表现。
2. 实装 Contract.md 三个主目标。定向编译与小范围开发检查沿用仓规，正式计轮以实际候选和现有台账为准。冻结自测候选 R1，记录相对 B 的精确文件清单、真实 source_sha、含新增文件的 Git 二进制差异摘要、APK SHA-256、设备和同一会话证据。工作区未提交时用 B 与精确补丁标识，不能凭空写版本。精确暂存仅本单源码和测试，以 `git diff --cached --binary "$B" -- <本单路径>` 生成补丁，迟写报告和状态单独核对。
3. R1 全部 36 项逐条写表。首个失败对应稳定 issue、首证、发生阶段、重现、期望与实际、归因级别、影响和修复假设。只允许一次集中、针对性修复。本单越界问题写入遗留，不代改 07 配置、05 动画、04 表单和首页群游。
4. 冻结 R2，在同设备、同用例、同来源和同量测定义下全表回归一次，包括 R1 已通过项。写清变更、诊断、修复证据、转变及新问题。不得仅测失败子集。若首轮全过或仅缺证，无需制造改动，使用同一候选独立复核，在报告注明复核；原 checker 拒收同包重复轮时保留原台账，不伪造新摘要。PENDING_EVIDENCE 按同候选补证；JOINT_DIAGNOSIS 按触发范围停测，不追加第三轮。中断恢复不是新轮次。
5. 若无法构建，工程栏写实际首错和失败命令，受影响实屏项逐行 BLOCKED 或 NOT_RUN，不造 APK 摘要。R2 未能执行也要在报告列出对应原因，不能用 R1 复制充数。开发、工程、真机、数据、视觉与 CI 分列，不以 CI 通过代替实测。

## 3　逐项落库与提交

- 在应用仓 `harness/reports/REALM_SWIM_FIX_08/REPORT.md` 和同目录 `report.tsv` 写脱敏结果。报告含 Q、B0→B 差异、R1/R2 指纹和实测、历史继承、修复清单、反例、最差帧、量测链接、每轮总计和每一项状态变化。每轮 PASS + FAIL + BLOCKED + NOT_RUN = 36。分母始终保留 36，同时列已执行项比例。任一必测子项失败则 FAIL，未见失败但证据缺失选择 BLOCKED，完全未开展且需说明原因选择 NOT_RUN。禁止汇总脚本把结构有效当通过。
- 完整台账、匿名 trace、录像、图片、日志与回执保留私有 RUN，公开只给可追踪的证据编号。原图、录屏、精确位置、用户身份、设备序列、Key、证书、私有路径、APK、样本及本合同包不得复制进应用仓或生产资源。仓内报告标 CI 待推送核验，同一提交无法预填自身 CI。终态另写私有回执并随最终回复交付。
- Source.tsv 用 B0 逐文件定位。脚本对 LOCK 查真实 B，对 FOCUS/BIND/TEST/IMPORT 列差异，所有新文件和变更块均人工核。上游变名或已替换的资产先标差异，再按最新 B 的已授权版本核，保留原脚本输出，不还原旧资产。assets 对单体 APK 校五套双图、三个识别底图、一份水纹和样本禁入。拆包或资源转码时给等效证据，不略过失败。

~~~bash
git diff --check
git diff --cached --check
python3 "$KIT/tools.py" protect "$APP" "$B"
python3 scripts/ci/verify_android_module_boundaries.py
python3 "$KIT/tools.py" assets "$APK"
python3 "$KIT/tools.py" report "$RUN/report.tsv"
python3 scripts/check_functional_rounds.py "$RUN/ledger.json"
python3 scripts/validate_control_plane_admission.py
~~~

把授权源码、测试及如实成败报告提交为 S。如主仓规约需状态检查点，用真实 S 登记并另提 H，禁止自引用。无检查点时 H=S。推前复查最新远端和差异，有并发安全纳入，不覆盖其他任务，不以旧包冒充合入后的新候选，未经验证的差异写入风险，不加第三轮。**全部通过、部分通过、失败或受阻均普通直推应用 main。** 禁止强推、绕过保护或回滚他人工作。若真实远端权限、不可安全化解的冲突或仓库强制准入阻断，保存本地提交与拒绝证据，说明未推内容。禁止声称推送成功。

## 4　精确推送与 CI 回执

~~~bash
export H="$(git rev-parse HEAD)"
export REPO=pan277942135/Yujian_App_Aistudio
git push origin HEAD:refs/heads/main
git ls-remote origin refs/heads/main
gh api --method GET "repos/$REPO/actions/runs" -f branch=main -f event=push -f head_sha="$H" -f per_page=100 > "$RUN/runs.json"
python3 "$KIT/tools.py" ci android "$H" "$RUN/runs.json"
python3 "$KIT/tools.py" ci admission "$H" "$RUN/runs.json"
~~~

核推送结果与远端 H，若又有新提交则证明 H 位于 main 祖先链。只收同仓、main、push、完整 H、对应路径和名称。两个 workflow 分别为 Android CI 和 control-plane-admission。状态码 0 为成功，5 为其他终态，4 为队列或执行中，3 为尚无匹配，2 为输入错误。各命令独立收集退出码，一项失败不可跳过另外一项。无 gh 时用 GitHub 连接器查询同条件。若只拿到简版结果，补查 run 原始 API。15/30/60 秒复查索引、改动范围和路径过滤，不用其他提交、以前构建或手动事件冒充。不能确认触发写 UNCONFIRMED 及实查时间和原因。不得反复空推、取消其他任务或改 workflow。

~~~bash
# 对两个真实 ID 分别执行，后台运行也必须等终态
gh run watch "$ID" --repo "$REPO" --interval 45 --exit-status
gh api "repos/$REPO/actions/runs/$ID" > "$RUN/$ID-terminal.json"
gh api "repos/$REPO/actions/runs/$ID/jobs?filter=latest&per_page=100" > "$RUN/$ID-jobs.json"
gh api "repos/$REPO/actions/runs/$ID/artifacts?per_page=100" > "$RUN/$ID-artifacts.json"
~~~

watch 非零仍取日志。查询到运行后跟踪到 completed 与 conclusion，保留 attempt、首败 job/step、脱敏首错和时间。若外部服务持续不可读如实写最后状态和未完成原因。只关联同 H 同次最新 attempt 的有效 APK，核 artifact ID、下载地址、归档与 APK SHA-256、变体和资产，实际安装另列。没有 APK 给明确原因，不能替换为 06 或调试包。若 07 地图配置仍阻断，单列它与 08 新失败。不要为回填终态制造无限 CI 提交。

最终交付填好 `CI.receipt.json`。回复至少给出 S/H 与远端、报告、R1/R2 四类计数、修复前后差异、左鱼/右鱼、B 面尺寸和沿头位移、鱼境可达性与恢复、01–07 及 05.1 保护、未验项、两个 Run 地址和终态、APK 证据。无应用发布授权。
