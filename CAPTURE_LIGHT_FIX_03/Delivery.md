# 执行记录和回执

证据目录 RUN 置于产品仓外。复制 ledger.empty.json 为 ledger.json，复制 report.tsv。按真实授权及当前仓内规范核实旧账、计划、任务范围和轮次，不恢复既有停止任务，不重置其他账。执行 python3 scripts/check_functional_rounds.py "$RUN/ledger.json"，按输出决定和 plan_sha256 记账。首次 RUN_SCOPE 可能返回 1，勿误报验收失败。模板是待执行状态。

每轮 17 条。填写源码、补丁、APK、设备、普通入口、样本/路由、期望与实测、首坏帧、证据引用和原因。使用 PASS、FAIL、BLOCKED、NOT_RUN，阻塞与未执行填 reason。FAIL 建 issues，保存首败、问题 ID、优先级、复现、位置、原因置信度和证据。R2 记录 changes、diagnosis、hypothesis、fix_evidence 和同图前后数值。无新候选时同包独立回归保留在 R2 明细，按仓规关联原轮，不伪造 SHA 或硬加已关闭的轮次。台账和回归报告分开保存。

应用仓提交本次实际改动及脱敏成败报告 harness/reports/CAPTURE_LIGHT_FIX_03/REPORT.md，源码与报告提交 S，再依最新仓规在 WORK_EXECUTION_STATE.json 等必要状态文件追加 03 检查点 H，引用真实 S，避免自引用。记录 B 到受测补丁与 S 的对应关系。保留 01/02 记录。截图、人物、位置、原始日志、设备标识与凭据留私有，产品包不含样本、模板和证据。

提交前核实精确源码准入、git diff --check、变更范围、保护差异、远端前进与冲突。差异按实际 B 和最新主干复核，未覆盖的新变化明示待验。一次普通推送包含 S、H，状态先填 CI 待触发。验收失败也推。不得覆盖并行工作、强推、修改保护规则、跳过校验或另造几次空提交。真实拒绝写出本地提交、远端、首错和未推部分。

~~~bash
git push origin HEAD:main
H=$(git rev-parse HEAD)
git fetch origin main
git merge-base --is-ancestor "$H" origin/main
git rev-parse origin/main
gh api --method GET repos/pan277942135/Yujian_App_Aistudio/actions/workflows/android.yml/runs \
  -f branch=main -f event=push -f head_sha="$H" -f per_page=30 > "$RUN/android-push.json"
python3 "$KIT/tools.py" ci "$H" "$RUN/android-push.json"
~~~

仅认应用仓 android.yml、Android CI、main、push、精确 H。返回 3 未匹配先查索引延迟及触发过滤；4 排队或运行中，先报 ID 后继续 gh run watch "$ID" --repo pan277942135/Yujian_App_Aistudio --interval 45 --exit-status，随后重新取 API 数据；0 成功，5 其他终态，2 输入错误。无 gh 时用 GitHub 连接器按提交和事件核对。禁止用 02/QA 仓/准入绿灯代替，不取消他人队列或擅自补触发。

把最终结论写入独立 CI 回执并在交付消息给出链接、run_attempt、时间、状态、首败 job/step、可用构建物。核实未触发或权限不足写证据和阻塞，不能用 queued 宣称完成。无需为 CI 回填再次触发推送。最后一屏列 B、S、H、远端、报告、逐轮四类计数、三目标对比、01/02 保护与遗留、未测实机和 CI 终态。不得发布。
