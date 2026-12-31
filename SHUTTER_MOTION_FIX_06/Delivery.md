# 执行、双轮台账、直接推送与 CI 回执

## 启动

应用仓外准备 KIT 和私有 RUN。先看当前远端、分支、工作树和既有任务，保护其他改动。对照 AGENTS.md 及最新准入要求和已有停测记录。先确认远端 main 是授权的应用仓，正常快进到最新并记录完整 B，若有并行变化保留对方工作。禁止清空工作区、倒退 main、重置以前轮次或恢复其他任务。读取实际报告与 01–05.1 保护清单，落实同一设备同入口对照。

~~~bash
export APP="$(git rev-parse --show-toplevel)"
export RUN="$(mktemp -d)"
git fetch origin main
git status --short --branch
git rev-parse HEAD origin/main
export B="$(git rev-parse origin/main)"
python3 "$KIT/tools.py" verify
python3 "$KIT/tools.py" protect "$APP" "$B"
cp -n "$KIT/ledger.empty.json" "$RUN/ledger.json"
cp -n "$KIT/report.tsv" "$RUN/report.tsv"
python3 scripts/check_functional_rounds.py "$RUN/ledger.json"
~~~

仅无本项已有台账时初始化，重复启动恢复原 RUN。先核 HEAD、基线、上游变化和实际受保护文件。按当前仓规运行准入。计轮与继承按 Acceptance.md，先核历史再冻结本轮摘要。ledger 模板已用出单时主仓的 checker 和状态机验证，tier C、范围三项、双轮。首次 RUN_SCOPE 可退出 1，按 JSON 决策而非单看退出码。空模板计划摘要 d9835943a97e58a826be6378bd3577dcb992532fb5fd33670c32cff4a0068045。保持计划一致，不能为了通过而删减用例。

## 真实准入与止损

读取 AGENTS.md、CONTROL_PLANE_REGISTRY.yaml、其登记的六层文件、harness/FAST_DEVELOPMENT.md 和 tools/visual_dev 的 README、START。用 python3 scripts/validate_control_plane_admission.py 做真实准入。前述示意仅供首次初始化，应用 HEAD 先与 origin/main 安全同步。已有 RUN 时加载该 RUN，不重新建账。保护其他工作区，禁止重置、清理或混入他人改动。对照 prior_attempts 与历史门禁，本包是新增专项的空白计划，不重置同一问题次数。若有既往同症状，按真实记录同步后重算摘要。遇控制面或强制停测只记录具体受限动作，独立项继续，禁止重签或改验证器。
 
计轮结果按实际仓规处理。RUN_SCOPE 做首次实现与一轮自测，FIX_SCOPE 只集中修复直接相关项并执行一次回归。若 SCOPED_PASS 无补丁，则第二次按同候选独立复核记录在 report.tsv，不能伪造不同包。PENDING_EVIDENCE 仅补原候选证据。JOINT_DIAGNOSIS 已停范围记录最后首错、证据、已试、下一假设和恢复方式，不擅自多做一轮。未执行填原因，禁止滚动加测到绿。B0 未含 05.1，执行和推前各核验一次。

## 留证与成败

每轮记录实际 source_sha、相对 B 的完整补丁摘要（含新增文件）、计划摘要、APK SHA、运行环境、设备、普通入口、短视频与逐帧路径。可按明确的本项文件清单暂存后用 git diff --cached --binary "$B" -- <限定路径> 冻结受测源码，排除随后补录的报告及状态。未提交候选用真实基线 SHA 加差异摘要，不虚构提交。每轮保留不同 run_ref、real_entry_ref、clip_ref、keyframes_ref。私有原件置于 RUN。截图、录像、人脸、水印、位置、账号、密钥和完整日志不提交到应用仓。

- report.tsv 两轮各 28 行，按 PASS / FAIL / BLOCKED / NOT_RUN 分开。FAIL 须有问题ID、首坏帧/首错、原因及证据，BLOCKED 与 NOT_RUN 填真实原因和证据索引。R2 每行写 change，未改写“未改，复验”及依据。禁止把历史问题、新增回退和环境缺证混为一类。任一必要子项失败即该项 FAIL；缺证不可 PASS。报告结构完整不授予通过。
- 按仓内 checker 写 issues 和 rounds，保存每轮输出，复测记录 changes、diagnosis、hypothesis、fix_evidence。已结账、无新候选或同 APK 的独立回归在 R2 报告关联原轮，不伪造新包、不重复累计。不轮询测到绿。无设备则继续源码和可执行验证，明确真机/模拟器未测。
- 提交前执行 git diff --check、暂存差异检查、受保护文件及共享函数审阅。tools.py protect 比对 B 中锁定源码及 13 份固定资产，只列出共用修改文件，仍需人工审查全部变更。先核上游差异，不覆盖更新。assets 需传包含资源的完整单 APK，若实际为拆分包，改为对安装集合逐成员取证，不能以缺文件判通过。

~~~bash
python3 "$KIT/tools.py" protect "$APP" "$B"
python3 "$KIT/tools.py" assets "$APK"
python3 "$KIT/tools.py" report "$RUN/report.tsv"
python3 scripts/check_functional_rounds.py "$RUN/ledger.json"
~~~

## 工具输出的适用范围

tools.py protect 是 76 条已知文件与 13 个图像的辅助核验。FOCUS/BIND 必须逐行人工复核，新文件和基线新增项也要看。若 B0 与 B 间重命名或资产升级，记录清单差异，定位等价文件，用 B 及其授权更新后的目标摘要另行比对，不把旧版写回，不把报错当作通过。应用报告至少写入 Q、B、补丁与 APK 摘要、28 行 R1/R2 状态及依据、首错、变化、受保护项、未测与风险。实测 SHA 取真正候选。推送 HEAD 及 CI 结果只写在 push 后回执，禁止自引用。

## 无论结果均普通 Push main

把实际代码、定向测试和 harness/reports/SHUTTER_MOTION_FIX_06/REPORT.md 的脱敏逐项成败一起提交 S。列出 B、两包、补丁、真实入口、问题和未测项、性能、原型版本、QA 合同 SHA、01–05.1 保护情况、风险与回退范围。按当前主仓规则分开做状态检查点 H，在必要的 WORK_EXECUTION_STATE.json / PROJECT_MASTER_STATE.yaml 引用真实 S，保留01 至 05.1及并行任务，不自引用。不得改授权、伪造证据或给自己签发发布许可。推前再查远端和最终准入；发现前进时保留并发提交，核对真实合并差异，必要时按现有轮次预算复核，不声称测过合流后新增内容。

只推已核准的本项 main 提交链，S、H 在同一次普通推送，CI 先记待触发。测试、Lint、视觉或证据未通过也执行。不得跳过安全校验、强推、发空提交、取消他人任务或为此改 CI。如果远端拒绝、凭据不足或冲突不可安全解开，留存本地提交、远端状态和首错，明确未推部分。

~~~bash
H="$(git rev-parse HEAD)"
git push origin HEAD:refs/heads/main
git ls-remote origin refs/heads/main
REPO=pan277942135/Yujian_App_Aistudio
gh api --method GET "repos/$REPO/actions/workflows/android.yml/runs" -f branch=main -f event=push -f head_sha="$H" -f per_page=30 > "$RUN/android-push.json"
python3 "$KIT/tools.py" ci "$H" "$RUN/android-push.json"
~~~

逐条检查退出状态，若远端又前进，证明 H 仍在 main 历史且查询 H。仅认上述应用仓、Android CI、.github/workflows/android.yml、push、main、精确 H，禁止用 QA 仓、旧 run、control-plane-admission 或本地检查替代。

返回 3 暂未匹配，先按 15/30/60 秒复查索引及路径过滤。4 表示排队或运行，先报 Run ID 并继续 gh run watch "$ID" --repo "$REPO" --interval 45 --exit-status，随后重新查询 API 及任务。0 为 success，5 为其他终态，2 为输入错误。按最近 run_attempt 核对重跑结果。无 gh 时用连接器按提交与 push 核实。权限不足或确未触发必须写明查询时间、阻塞和证据，不能把排队当通过。

用 CI.receipt.json 模板将实际 H、Run ID、URL、提交匹配、attempt、时间、结论、首败 job/step、失败摘要、可用构建物写入独立回执并在最终消息返回。应用仓已写入两轮成败，CI 终态另附回执，不为回填形成无止境新构建。工程成功与视觉通过分栏。交付 B/S/H、远端确认、报告链接、各轮四类计数、首因和更改、01–05.1 保护、设备限制、CI 终态及 APK 实际可用情况。

## 补充核验

- 终态 jobs 和 artifacts 另存，列成功、失败、取消、跳过，编译 AndroidTest 不等于实际运行。检查构建产物 head_sha、head_branch、expired、实际包名、大小和下载链接。若能下载，区分归档摘要和 APK 摘要，记录实际签名/变体。构建成功不可代替设备验收，严禁拿旧 #771 或本地包充数。
- 只有 CI 终态或真实权限/基础设施阻塞才可交最终回执。查询失败先换连接器或 gh。索引未匹配要核推送范围、路径过滤、Actions 状态及同 SHA 记录；仍无匹配写 UNCONFIRMED 和最近查询时间，不发重复提交。已命中排队则持续跟踪，不能仅报“已触发”。
- 私有 RUN 保留 CI.receipt.json，最终消息直接列出关键字段和第一处失败原因。保护 05 旧报告及历史计数，不能为了回填 CI 再次 push。若出现并发变动，只处理本项文件、保留他人历史，对实测范围与最后推送差异逐项披露，禁止借合流增加整轮或假称已测。
- 回报顺序为 B/S/H 和报告链接、两轮 28 项四类计数及状态迁移、三项主目标达标与否、两图动效时轴、双鱼路程比、花雨实绘和性能对照、首坏帧与剩余缺证、01–05.1 各自保护情况、设备类型、CI 与 APK。结论区分工程、视觉、真机和发布。不得自动发布。
