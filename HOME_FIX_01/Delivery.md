# 接续、轮次、Main 提交与 CI APK

## A　原会话接续

1. 用户已授权原 Main 开发 Codex 在详情交付后执行首页开发、例行校验、独立 AVD、最多三轮、无论达标与否普通推送 Main 并跟进 APK。无需创建新工作分支。不启动第二个执行者。不得改动 Yujian_Visual_QA 的冻结包、原型中心、他人工作树、已发布证据或 CI 配置。
2. 先核查详情产品 `2a843f108c90af071d5a657e3d2d656c1a87dbc6`、状态 `aa6846639b579649f6df993ec08ff2c23a6b8a53`、`docs/reports/DETAIL_FIX_01/REPORT.md`、上个会话实际回执及 [Android CI 52473620595](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52473620595)。若详情 CI 或回执未完，先照前单收口，已完成则复用结果。明确失败也按事实记录并交接，无需等视觉 PASS。详情 3/3 已耗尽，禁止借首页重试。保留 FLOW_R2 原联合诊断、P0 GUEST-OWNER 及其他历史阻塞和失败预算。不迁移真实游客、不触及真实账号、不做正式发布。
3. 进入 Android 原仓。记录远端、分支、HEAD、工作树、未推提交和本任务私有断点。先读 AGENTS.md、CONTROL_PLANE_REGISTRY.yaml 及对应状态和协议、WORK_EXECUTION_STATE.json、harness/FAST_DEVELOPMENT.md。核实 `REPO` 指 pan277942135/Yujian_App_Aistudio。以下仅为原执行者命令，逐项检查返回值。

```bash
git status --short --branch
git remote get-url origin
git fetch origin main
git rev-parse HEAD origin/main
git merge-base --is-ancestor 2a843f108c90af071d5a657e3d2d656c1a87dbc6 origin/main
git merge-base --is-ancestor aa6846639b579649f6df993ec08ff2c23a6b8a53 origin/main
git log --oneline aa6846639b579649f6df993ec08ff2c23a6b8a53..origin/main
```

4. 确认工作区为 main、交接完成且可快进时 `git merge --ff-only origin/main`。已有本单工作时先恢复，不盲目覆盖。保留并发增量，复核共享文件。禁止 reset、强推、改写历史、混入无关改动或套用分支登记。主线核准后运行 `python3 scripts/validate_control_plane_admission.py`。依仓库标准处理真实准入问题，不绕过检查，不把已完成的全局阶段重开。保留 source、base、控制面版本及工作区确切 SHA。用户指定本单最多 3 轮，通过本单 plan 的参数实现，不修改全局默认。
5. 建立仓外私有 RUN，记录执行日志、资源 SHA、轮次、设备和实际版本。读 Audit.md，先做受影响路径、前单差异、原始失败与软件回放核对。用旧原速证据、当前生产函数确定性复现、同图离屏对照定位修前问题。若需在设备看修前表现，使用已有实录或第一轮同一候选内的既定对照，禁止另装基线额外跑一轮。未复现的明确写“历史确认，当前待证”。不把旧 QA 判断直接填入本轮台账。

## B　实现、软件验证和轮次

按 Contract.md 做最小完整实现与生产模块自动化。首要保护数据和导航，其次恢复厚边、透色、投影与随动。统一验证拖动、鱼体层与性能。保留可复用的证据工具、脱敏样例与负向自测。建议适配至 Android 仓已有 QA 目录或 `scripts/qa/home_fix_01/`，明确版本、输入、产物与局限，工具不进入 APK。若已有同类能力则增量补足。实测所用工具版本要能从提交或冻结资源包恢复。

使用已有 JDK 21、SDK 35、Build Tools 35.0.0、Platform Tools、仓库 Wrapper 与既有可信模型资源。每套候选先过必要软件检查，留全部输出及真实测试数。按接手时仓规增加必要项目检查。禁止删除失败用例、忽略既有失败或改弱门禁。

```bash
./gradlew --version
./gradlew projects
./gradlew test
./gradlew :app:lintDebug
./gradlew :app:assembleDebug
./gradlew :app:assembleDebugAndroidTest
```

1. 首次复制 `forms/ledger.initial.json` 至 `$RUN/functional-rounds.json`。已有时绝不覆盖。运行 `python3 scripts/check_functional_rounds.py "$RUN/functional-rounds.json"`。初始计划摘要 `8ee63352757c0d2f94b16bfd076b312d5ff77a75c6e01e7a8ee5a9e1f451cc40`，上限 3。每次修复前及交付前核对完整累计台账。新发现追加问题与子场景，保留计划 ID、分母、历史证据和已用预算。
2. 预检 KVM、ADB、独立设备和磁盘。没有 /dev/kvm 时按仓库记录 NOT_RUN_INFRA_UNAVAILABLE，先排除可修的权限与实例故障，不进行长时间 TCG。人工不可达路径保留原因和最小复验方式。不得拿 AndroidTest 编译或离屏图代替模拟器。专机选择必须显式绑定 serial。
3. 每轮锁定唯一源码树与普通 Debug APK，记录 Git SHA、脏树对应的完整候选树、私有补丁摘要、新文件、编译参数、APK SHA-256 与签名、诊断 APK 和实跑记录。测试 APK 只作辅助，不能替代普通包。一个候选、全部设备和全部 38 组算一轮。设备中断原地续跑，保留所有失败。轮中不换代码或包，下一候选从第一项完整重测。首轮直测首批集成修复。第二轮依首败归因集中修。第三轮只在仍有预算且有实证进展时复验最后一批。达标提前结束。三轮是上限。
4. 逐轮在 rounds 追加 round、plan_sha256、source_sha、apk_sha256、emulator、run_ref、results。未提交工作树的 source_sha 是实际 40 位基线，run_ref 指向上述树、补丁、配置和 64 位 APK 摘要。第二轮起另填 changes 及诊断假设与验证。results 键集合与 plan.cases 完全相同。每条要 status 和 evidence。只有 FAIL 填非空 issues 数组，BLOCKED、NOT_RUN 另填 reason。顶层 issues 每项要 priority、symptom、steps、expected、actual、location、cause、first_evidence、analysis。cause 取 CONFIRMED、PARTIAL、HYPOTHESIS。同症状沿用 ID。设备与分项状态见 Verification.md。
5. 每轮执行 tools/evidence.py 检查 C03–C06 缺项，再运行仓内台账工具。退出码 0 功能通过，1 仍待整轮或批修，2 更正台账或配置，3 停止并共同诊断。不按返回码自动循环。每轮列计划、实跑、通过、失败、阻塞、未执行、开放数和新增/持续/复发/已关闭。阻塞不得关闭原失败。
6. 沿用更早停止条件。连续两次比较无下降、同一症状连续两轮无实证进展、单门禁累计三次耗尽、无可执行路径或高风险故障时提前停止。出现安全或数据风险立即停止危险动作并保全。触发停止记 stop_reason、JOINT_DIAGNOSIS 和 human_required，**停止新增修复和设备轮次，继续以下已授权的成果交付及 CI 跟进**。仅补齐同一事实的报告与校验不得借机改产品、换包或跑第四轮。

## C　达标和未达标都更新 Main

- 按 forms/report.md 建 `docs/reports/HOME_FIX_01/REPORT.md`，同时提交 CASES.csv、ISSUES.csv、VISUAL.csv、MOTION.csv、PERF.csv、RUNS.json、INDEX.csv 及足以复核的脱敏局部对照。包含本轮增量效果、每一项未达标原因、最差样本与下一步。记录 HF04 明确保留。状态可为模拟器限定达标或 NOT_READY。缺证据写明具体缺口，不能写“已优化”结案。主线报告与代码同批交付，禁止只把原因留在聊天。
- 原始录屏、帧、脱敏报告、台账、日志、测试与摘要在私有 RUN 分目录保全，另做完整脱敏证据 ZIP，校验索引、解压、相对路径与 SHA-256。公开引用只用已授权无敏材料。隐藏身份、所有者、位置、时间隐私、个人照片、原始库、URI、令牌和设备序列号。仅本单 Android main 的脱敏报告与必要小图获授权，不另向公开证据仓发布用户数据。
- 先核对差异和已测代码一致。拉取最新 origin/main，审阅并发变更，保留上游，不自动覆盖他人。按仓库流程显式暂存本单实现、测试、工具与报告，做 `git diff --cached --check` 和逐文件复核。完成源提交，按现行状态协议另做必要的状态检查点，使 source_sha 真实指向前一产品提交，不自指。复验准入与产品树一致性。若上游变动影响产品，标清原受测树与最终树差异，按剩余预算复验，耗尽不得额外开轮。
- **无论观感达标、存在缺陷或三轮用尽，都正常提交并 `git push origin main`。** 不能仅保留候选、创建 PR 或另建分支。执行 `git fetch origin main` 和 `git merge-base --is-ancestor "$SOURCE_SHA" origin/main`，再逐一回读报告及检查点。只有实际存在的硬性准入、数据安全、构建要求、并发冲突或写权限限制才可阻断对应不安全动作。先在权限内解决，仍不可推时先同步可安全提交的成果和真实原因，保全未推内容与重试指令。不得跳过检查或宣称已推。
- 交付后保留前单所有历史状态。禁止为改报告自指 SHA 或 CI 链接不断提交新检查点。确有 CI 失败或实质新增残留原因时按仓规补充一次脱敏状态记录，绑定首次源码、运行和失败步骤，不能触发递归追更。

## D　跟到 APK

按接手时的 `.github/workflows/android.yml` 实际定义执行。区分 push、workflow_run、手动构建、源码提交和仅状态检查点。优先追踪本次 main 推送含产品树的实际 head，检查 workflow_run 的上游 head 与 SOURCE_SHA。不要捡同名较早包或用 skipped 的旁路 run 作结论。

```bash
gh run list --repo "$REPO" --workflow android.yml --branch main --limit 20 --json databaseId,headSha,event,status,conclusion,url
gh run watch "$RUN_ID" --repo "$REPO" --exit-status
gh run view "$RUN_ID" --repo "$REPO" --json headSha,event,conclusion,url,jobs
gh api "repos/$REPO/actions/runs/$RUN_ID/artifacts" --paginate
gh run download "$RUN_ID" --repo "$REPO" --name "$ARTIFACT_NAME" --dir "$RUN/ci/$RUN_ID"
```

1. 记录目标 run、attempt、构建源、工作流结论、失败步骤和完整 URL。默认找 `YuJian-debug-<SOURCE_SHA>-<model_id>` 中的 `YuJian-debug.apk`。检查未过期、下载、解压，核验包名 `com.yujian.ai.uiv2`、versionCode、Debug 类型、ABI、签名、模型追溯、源码一致性和 APK 字节数与 SHA-256。用 SDK aapt 或 apkanalyzer、apksigner，核对随包 SHA256SUMS 和 provenance（若有）。GitHub 制品压缩包摘要与 APK 文件摘要分列。CI 包与模拟器本地包分列，不能声称已对 CI 二进制实测。
2. 网络或 Runner 暂态故障在故障预算内对同源失败作业重试。若常规推送未触发或无 APK，确认当前 main 确实仍含一致产品树、工作流允许并且没有同源构建在跑，再使用现有 `gh workflow run android.yml --repo "$REPO" --ref main -f build_only=true` 补构建，追到终态。检查 `YUJIAN-V32-DEBUG-APK-<SOURCE_SHA>`、apk-provenance.json 和 SHA256SUMS。只构建不替代失败的正式 CI。不得派发他仓工作流、修改 CI 或触发发布。产品代码需要再改时服从原预算与停止条件，不能假报新候选已测。
3. 最终中文回执列工作基线、产品与报告/状态 SHA、远端回读、逐轮结果、未达标原因和位置、用户复现路径、证据索引、CI 链接、APK 文件名/大小/摘要及可点击 `https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/<RUN_ID>/artifacts/<ARTIFACT_ID>`。解释下载是否需 GitHub 登录。若无法产包，说明具体失败和已尝试恢复，禁止提供无效或旧链接。华为真机仍待独立验收。
