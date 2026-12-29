# Main 开发与交付规则

## 一　范围与开工

本次授权来自用户在 2026-12-29 对同一任务的最后决定，工作基线为 `8c7f890`，不建分支，最多三轮模拟器逐帧验收。**达到或没有达到高保真标准，均须把成果和完成情况更新到 Android main，未达标原因随成果同批提交。** 只有收到启动指令的开发 Codex 执行。无需重复询问本任务的例行编译、隔离模拟器操作和普通主线推送。无自动发布、真实数据迁移或覆盖其他开发的授权。

1. 先检查当前目录、remote、分支、本地与远端 SHA、未提交及未推工作。优先使用与其他任务隔离的 Android main 克隆。干净现有 main 也可用，禁止在任何现有工作区强制清理、改写历史或切走别人分支。材料和私有证据放在仓外，例 `~/yujian-evidence/DETAIL_FIX_01/`。恢复时先查同任务台账及历史候选，不重复启动。
2. 只从 `pan277942135/Yujian_App_Aistudio` 取 main。读 AGENTS.md、CONTROL_PLANE_REGISTRY.yaml 及所列权威文件、PROJECT_MASTER_STATE.yaml、WORK_EXECUTION_STATE.json、harness/FAST_DEVELOPMENT.md、docs/reports/CAPTURE_R27_NATURAL_R1/RETEST.md。按原仓规在干净 main 做正式准入。专项 ID 仅为本次台账标识，不借用其他任务的分支许可，不修改控制面以绕过校验。
3. 在已核对 remote 的完整克隆执行下列只读核对和准入命令。缺历史先补齐真实提交。用默认 main 工作流，不传非 main 的 task-id，不把指定源码点当作 detached HEAD 开工。

```bash
git fetch origin main
git status --short --branch
git branch --show-current
git rev-parse HEAD origin/main
BASE=8c7f8905c484b0029f13d5c702f8bfda66330c13
git merge-base --is-ancestor "$BASE" origin/main
git diff --stat "$BASE"..origin/main
git diff "$BASE"..origin/main -- app/src/main/java/com/yujian/ai/ui/recorddetail app/src/main/java/com/yujian/ai/YujianApp.kt app/src/main/AndroidManifest.xml recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3
python3 scripts/validate_control_plane_admission.py
```

4. 核准基线树 `dfcf0ea06f21d251bf37f0cba45097fac3fdee05`。核对时从 `8c7f890` 到 `9dd0169` 只新增诊断资料及两个状态文件。按 `source_blobs.json` 清点实际增量。若远端再前移，保留已合入成果，在含基线的最新 main 对照差异，只做尚缺部分。非祖先、错仓或真实冲突时保留现场查明，不回退、不直接覆盖。不能把别的候选、合成界面或历史 CI 的表现冒充本次实装结果。
5. 允许改详情生产 UI、必要的路由接线、组件和回归测试。优先限制于 recorddetail 包。跨入 YujianApp 或共享绘制器时须给出真实调用证据和相邻页面的回归结果。禁止改动识鱼算法、模型、计费、服务端、认证、存量数据、其他专项实现、CI 与准入规则。不能为方便演示改变申请权限、降低校验、硬编鱼名或给正式 APK 植入测试入口。

## 二　严格的三轮上限

这是新的详情 UI 定向工作，只验证 AC1 及受影响路径。旧 FLOW_R2 联合任务、其失败预算及历史专项均不重启、不销账。使用已有真机截图描述和旧模拟器数据做静态定位。**先修可证问题，再上第一轮。** 任何实际候选上机都计入预算，禁止另加基线轮、预热测试轮、验收后修补轮。试开空白设备确认 ADB 就绪不构成 App 验收。多台设备可归入同一轮，前提是同一候选、预先冻结矩阵和同一轮次目录。

| 轮次 | 进入前 | 本轮必须完成 | 出口 |
|---|---|---|---|
| 1 | 根据本包一次性完成可证的 P0、P1、P2 修改，补自动化与主图对照 | 同一构建全清单、全部动效轨、真实主路径、边界配置。保留初次失败 | 全通过可提前交付。否则汇总并先查第一处偏差 |
| 2 | 按第一轮根因成批修改，列出旧证据、假设和预期变化 | 全清单全量回归，重点查窗口、焦点、位置恢复、录屏与原型差异 | 无实证进展时按原规则提前停止，禁止重复碰运气 |
| 3 | 只修仍有实证的问题，锁定最后候选 | 重跑全套，给出每项最终判定、未达标原因和已排除项 | 到此停止。任何结果都进入 main 更新和汇报 |

- 新任务首次复制包内 `forms/ledger.initial.json` 到仓外作为累计账。复用已有账时禁止覆盖。开工前核对用例完整性，补齐真正新增且必需的受影响回归，保存计划摘要、依据和分母，后续保持不变。不得给本任务指定旧任务专用覆盖规则。每轮之前、修复前及交付前运行 `python3 scripts/check_functional_rounds.py "$LEDGER"` 并保留退出码和 JSON。代码 1 为允许继续检查或按批修复，2 为记录需更正，3 为停止测试进入联合诊断，0 仅表示账面全通过。遇到停止不得重开预算，仍按下节提交现状和原因。
- 一轮绑定唯一源码树、构建参数、APK SHA-256、设备、矩阵、证据目录和轮号。未提交时按 FAST_DEVELOPMENT 填实际基线提交及 dirty 证据，另保存已跟踪和新增文件的完整差异、候选树和散列。不要把 Git tree 填进 source_sha。相同候选因设备离线而中断只可补未完成项，已取证的失败留存，换代码或 APK 就进入下一轮。任一同任务窗口沿用累计计数。可达项目继续做，不能只测成功路径。
- 每轮结果覆盖全部计划 ID。PASS 和 FAIL 附真实证据，FAIL 引用稳定问题 ID。BLOCKED 或 NOT_RUN 写 reason、证据和影响，分母不缩。逐轮报计划、实测、通过、失败、阻塞、未测、遗留、新增、关闭、复发。连续无进展、同一原因耗尽尝试、无可执行路径等按仓规更早停止，仍须汇报。账户串写、真实数据破坏等危险操作立即停止，单独保留现场。
- 使用仓内 Gradle Wrapper、JDK 21、已安装 SDK、指定设备序列号和私有测试数据。保留每项检查的命令、退出码、通过／失败／跳过计数。按 AGENTS 和当前规则完成模块边界、资源与契约检查、受影响 Debug/Release 编译、JVM、lint、Debug 及 androidTest 构建。至少核对 `./gradlew --version`、`./gradlew projects`、`./gradlew test`、`./gradlew :app:lintDebug`、`./gradlew :app:assembleDebug :app:assembleDebugAndroidTest`。保留首次确定性错误；同一硬门禁不得靠无效重试耗完时间。仅构建通过不计入设备运行。

## 三　最后统一更新 main

1. 带着最后实际受测的代码、测试和可复核说明，在 Android 仓 `docs/reports/DETAIL_FIX_01/` 同步提交 `REPORT.md`、`CASES.csv`、`ISSUES.csv`、`MOTION.csv`、`MEASUREMENTS.csv`、`RUNS.json` 和脱敏证据索引。按模板填写，发现与证据一一对应。保留有代表性的脱敏首坏帧或小型对比图。原视频、全部帧、原始日志、完整台账和脱敏 ZIP 保留在私有交付目录，回报路径、大小和摘要，不上传第三方或将大媒体塞进 Git。禁止泄露用户照片、设备标识、访问凭据、坐标和账号。
2. 达标写明逐项依据。**未达标也提交并推送本次有效实现、测试和如实标记的报告。** 视觉偏差、模拟器漏测、达到轮数或 JOINT_DIAGNOSIS 本身不应变成只保留本地的理由。每项写清场景、可复现步骤、预期与实测、首坏帧 PTS、影响、代码位置、已试修复、剩余原因、可信度、下一步和负责人。无法证实时写“待确认”及所缺证据。报告显著标注 NOT_READY，不能宣称通过或发布。
3. 交付前重新获取 origin/main，核实 HEAD 和受测树，限定本次文件，审查 `git diff --check`、暂存差异、未跟踪文件和敏感内容。与其他提交无重叠时保留双方增量，提交前确认受测产品树未被悄然替换。若有实质变化，按可用预算复测，预算耗尽则明确列为未验证，不补开一轮。未解决冲突、真实仓库强制拒绝、不可构建或数据危险变更不强推。隔离危险差异，在规则允许的范围内仍将安全成果与阻塞原因更新 main。确实禁止一切写入时如实记录拒绝、保存本地交付物和恢复命令，不伪造远端结果。
4. 按仓库要求先形成实现、测试和报告的真实提交，再以该源码提交为依据单独建立必要的状态检查点。检查点不自引，保留历史工作状态及旧任务停止原因。复核主线准入后，普通 `git push origin HEAD:refs/heads/main`，不得强推、自动发布、创建 PR 或改写远端。以 `git ls-remote origin refs/heads/main`、远端文件及提交祖先关系回验，给产品与最终提交链接。远端并发前移时先复核，不覆盖别人。
5. 跟进该产品提交对应的 Android CI，区分产品提交与仅状态提交，记录实际 run、结论和 APK 制品链接与 SHA-256，未生成不编造。CI 失败需同步原因，不能由 CI 自动开启第 4 轮。分开写出“主线已更新 / 实际受测版本 / 高保真结论 / CI 状态 / 华为真机待验”。最后用中文返回结果，列下一步和未解决问题。
