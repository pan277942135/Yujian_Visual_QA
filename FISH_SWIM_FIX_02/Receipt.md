# 成败登记、主干提交和 CI 终态

## 两份相互对应的记录

复制 ledger.empty.json 与 report.tsv 到私有证据目录，保留原始模板。report.tsv 每个阶段 14 行。执行前用真实证据绑定用户本轮两次验证授权、历史台账索引、基线 B、设备和运行目录。按仓库规范在冻结计划前核实历史同因和需要继承的次数。本轮精确授权保留在 authorization_ref，不能通过改名跳过旧停测。执行 python3 scripts/check_functional_rounds.py "$RUN/ledger.json"，读取输出 plan_sha256 和 decision。待执行 RUN_SCOPE 可能返回 1，PENDING_EVIDENCE 为 4，JOINT_DIAGNOSIS 为 3，格式错误为 2。按实际脚本解释，不能把非零一概当测试失败。

- 候选记录含 round、plan_sha256、真实 source_sha、必要时 patch_sha256、apk_sha256、device、run_ref、real_entry_ref、clip_ref、keyframes_ref、results。每条 T 编号写 status、evidence、actual、expected。PASS/FAIL/BLOCKED/NOT_RUN 之和为 14。阻塞或未测写 reason。FAIL 用 issues 关联稳定问题 ID，登记 priority、symptom、steps、expected、actual、location、cause（CONFIRMED、PARTIAL、HYPOTHESIS）、first_evidence、analysis。
- R1 报告封存后，针对问题改一批，R2 新候选记录 changes、diagnosis、hypothesis、fix_evidence 和真实新源码及包摘要。只有仓内决定允许追加新候选时才向累计账追加。首轮通过或仅补证而无代码修复时，仍按用户要求对同包做一次独立回归，存入 report.tsv 的 R2 和独立回归证据，按同候选规则关联到原轮，不能虚构新 SHA、向已关闭的账硬加轮次或把回归省略。第二阶段意外失败也须公开摘要，不能沿用首轮成功作最终结论。若有真实停测指令或环境阻塞，保留未执行位置、原因及独立检查。
- 每轮展示两个样本的来源、路线等级、首拒、转角、体长/W、净移/W、沿头向推进、尾摆周期、最后窗口、最大间隔、送绘偏差、背景对、保存增量和冷读。另列受控覆盖、模拟器、手机、人审未验。提交摘要无人物、坐标、原始日志、密钥、设备序列号或私有目录。原片只在获授权的 QA 资源包内。

## 直接 Push main

在原 Android 工作区写生产代码、最小测试与本轮脱敏成败回执。使用仓库认可的源码提交 S 和单独状态检查点 H，记录真实受测补丁与 S 对应关系。按最新结构追加本任务到 WORK_EXECUTION_STATE.json 和必要状态文件，引用已存在的源码 SHA，不自引用。保留其他任务和失败证据。核查 diff、01 保护差异、任务范围、准入、B 与 origin/main 祖先关系。远端前进时保全他人改动，核对冲突及受测差异，未覆盖的变化标待验。

无论体验达标、失败、阻塞还是部分未测，均把本专项实际代码、必要测试及记录按 BASIC_PUSH 正常直接推到 main，不开启自动合并、不改流程、不强推。不得因为验收未过仅留本地，也不得提交无关改动或伪造通过。不可绕过真实仓库保护、冲突或权限限制。若被拒，准确报告本地提交、远端状态、首个错误与未推部分。一次推送覆盖源码和检查点，避免为 CI 状态再造推送循环。

~~~bash
git push origin HEAD:main
H=$(git rev-parse HEAD)
git fetch origin main
git merge-base --is-ancestor "$H" origin/main
git rev-parse origin/main
~~~

## 不在排队时结束

只查产品仓本次实际 push 顶端 H 的 Android CI，不能用 01、合同仓、PR、workflow_run、手工 dispatch 或 control-plane-admission 的绿灯替代。提交前台账先写 CI 待推后回填。以下 KIT 与 RUN 分别是合同目录和私有证据目录的绝对路径。

~~~bash
gh api --method GET repos/pan277942135/Yujian_App_Aistudio/actions/workflows/android.yml/runs \
  -f branch=main -f event=push -f head_sha="$H" -f per_page=30 > "$RUN/android-push.json" &&
python3 "$KIT/tools.py" ci "$H" "$RUN/android-push.json"
~~~

未匹配（3）在索引延迟后复查并核实触发路径，不能自动补发构建。排队/执行中（4）回报 Run ID 后继续跟踪，可用 gh run watch "$ID" --repo pan277942135/Yujian_App_Aistudio --interval 45 --exit-status，再取上面的最新响应复核。成功（0）或其他终态（5）均写入独立私有 CI 回执与最终交付消息，记录 run_attempt、链接、SHA、时间、status、conclusion 和首个失败 job/step。检查脚本输入错误（2）先纠正。无 gh 则通过 GitHub 连接器查询同一提交和事件，字段不足时用运行详情交叉确认。无权限或确实未触发标明证据与阻塞，禁止猜测、取消他人队列或以排队代替结论。

## 最终简报

按目标 V10 / MOVE / KEEP 分项给结论。逐轮成败数、首败与修复、仍未通过项、两条鱼数据、01 新增退化与遗留分列。给 B、R1/R2 受测摘要、S、H、远端 main、提交链接、台账路径及 CI 终态。设备未执行、真机待验、未获发布授权均写清。到此结束。
