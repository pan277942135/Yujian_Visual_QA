# 单轮开发、精准验收与 Main 交付

## 1　启动与计轮

1. 在仓外固定本目录的 Git 提交，校验 SHA256SUMS。进入产品仓后检查 remotes、当前分支、HEAD、status 和已有改动，fetch 最新 origin/main，记录 base。使用 main 增量开发，不回退到合同定位 SHA。遵守当日 AGENTS.md、CONTROL_PLANE_REGISTRY.yaml 及引用权威、harness/FAST_DEVELOPMENT.md、相关 V1.1 工具要求。执行 `python3 scripts/validate_control_plane_admission.py`。保护同机其他工作，不改准入规则。
2. 使用现有私有证据目录。新任务从 ledger.empty.json 开始，续接只读写原账，不重置失败预算。执行 `python3 scripts/check_functional_rounds.py "$RUN/functional-rounds.json"`。当前基线空计划为 RUN_SCOPE，退出码 1 表示待执行。记录实际计划摘要。复用既有同源首败或直接用生产断言证明问题。不要先跑一轮全流程基线。
3. 按 Contract 修改真实产品路径和必要测试，固定一个候选。**总计一轮**，含针对性主机、设备和相邻回归。首败定位、计划自检、构建与 CI 查询不构成额外产品复验。每个场景按计划执行一次，证据可复用，不能更换样本刷通过。候选验后失败记录原样保留，不自动进入二次开发或复测。未完成部分明确 BLOCKED 或 NOT_RUN，不能补造数字。

## 2　最少必要验证

### A　针对性主机检查

把 ResultMetricParityTest.kt 作为测试源放在 `recognition-result-ui/src/test/java/com/yujian/ai/ui/recognition/result/`，若已有同名文件则先比较再合并。保留原测试强度。以下命令按实时模块核实，合并执行避免重复配置。

```bash
./gradlew :recognition-result-ui:testDebugUnitTest \
  --tests '*ResultMetricParityTest' --tests '*RecognitionResultContractsTest' \
  :application-core:testDebugUnitTest --tests '*CatchSaveMetadataParserTest' \
  :recognition-ui:testDebugUnitTest --tests '*ResultGeometryTest' --tests '*ResultStoryLimitTest'
```

对实际新增的提交判定或结构化错误增加定向测试并显式纳入同次过滤。记录执行数、失败名称、首错及报告路径，不能把零匹配、模板检查或编译当作设备通过。仅按需增量构建 :app:assembleDebug 与 :app:assembleDebugAndroidTest。不要主动执行 clean、全仓整测或额外发布构建。

### D　生产入口与真实输入

- 复用健康、独占的 API 36 常驻模拟器与隔离本地游客数据，记录实际输入法、设备、视口、字体、导航栏和 APK SHA256。优先用已有授权真实鳜鱼和草鱼原图，相册进入已确认结果。无原图时明确替代样本及未覆盖点。模拟器结果与华为实机结论分开。无设备或 KVM 则记录阻塞，继续主机和推送，不启用长时间软件模拟。
- 复用 ResultSurfaceR253RuntimeTest.kt，在保留原用例基础上追加沉浸结果测试。明确传 immersive=true、可编辑 actions、有效尺寸，断言 window 及实际受测分支。每个字符单次输入并等待一次可观察更新。检查 EditableText、TextSelectionRange、父级值、重组、选区事件和切换草稿。旧测试中的整串写入不足以覆盖首键。按实际 runner 定向执行该类，不能只编译。真实入口至少一次实际点击系统 IME 按键完成 18 和 1.6，不能用 adb input text、一次 setText 或写数据库替代。
- 按 [Cases.tsv](Cases.tsv) 顺序复用会话。D01–04 为一条草稿，D05 第二条，D06 第三条，D07 两条空值对照，D08–09 借用前面已留证据及详情。D03 可在隔离样本中预填普通地点和短手记，记录点击前时间，不要测试真实定位或更换账号。无效值必须 0 次入队和写入。成功组每个新草稿只新增一条。所有正例完成且无外部数据变化时预期共 +5。按每次增量、同一记录、同一目的地和重读值分别检查，不能只看合计。强停限隔离测试进程，不清数据，不动用户手机或生产记录。
- 验证按钮 tag 为 result-save-home 和 result-save-more，字段为 result-length 和 result-weight。记录校验、offer、onSave、落库及重读的对应关系，保留脱敏统计。未知结果只走原核验，不重复写入。已有保存成功的原照片、鱼境资产和补充入口不得受损。

### B　局部相邻检查

复用 D01、D03 和 D04 的同视口画面，仅比较指标行、异常提示及按钮安全区。保留冻结 R28-B.1、改前和改后可比证据。相同 IME 高度、同一指标行、焦点稳定时比较行中心 y 与输入可见边界，建议同行偏差不超过 2 dp，实报差值。键盘收起时两个按钮底部不超过导航栏安全顶，标题可读，标准视口无需滚动。系统键盘动画、主动滚动与内容变化分开记录。2 dp 是本轮建议观测值，不能替代冻结要求。未取得同源前后画面则标未验证。保留手记独立避让，不能通过修改水面、鱼图、标题、导航或字号消除差异。

## 3　记录、推送与 CI

1. 每个 D 用例均写入私有台账，保留 PASS、FAIL、BLOCKED、NOT_RUN 四类、首败、复现、原因置信度、证据和影响范围。A 与 B 分别附实际记录。按当前脚本写计划摘要、source_sha、run_ref、设备和实测证据。后台 CI 和华为实机另列。用仓库脚本回读，禁止按脚本退出码开启第二轮。
2. 按仓规提交测试过的产品代码和必要测试，记录独立源码提交 S。通过、失败、阻塞、未测均按用户授权正常推 main，不以本轮功能验收绿灯作为推送前提。把脱敏成败摘要和未达标原因写入现有任务记录并随 main 交付，状态检查点按仓规独立提交，引用真实源码 S，不自引。保留同仓并行成果。只暂存本次文件，核对 diff，远端前进时先取最新 main 核实重叠，不能强推或回滚他人的工作。若后续合并改变受测内容，必须标明原受测 SHA 和未覆盖的变更。权限、冲突、强制校验等真实阻塞单列，不得声称已推。
3. 避免为回执重复触发构建。可以把源码和相应的独立记录提交一次正常 push，记推送顶端 H。若 H 与 S 不同，验证 S 是 H 的祖先并核查剩余 diff 仅为记录。按实际每次 push 的 H 查询 CI，不能把中间提交、旧 run 或其他仓库的结果写成 S 的运行。若分两次推，分别列出源码推送及其对应运行和状态提交的情况，保留产品代码推送的回执。
4. 推后 fetch 回读远端 main，核对 H 相等或为远端祖先。按 [Receipt](Receipt.md) 查询 Android CI。确认为该 SHA 的 push 运行后回报链接、Run ID、状态、结论和查询时间，即可结束本轮，排队或运行中由 CI 后台继续。不等待绿灯，不取消别的任务，不重跑，不用空提交触发。若尚无匹配，短时有限查询后查工作流路径、分支、认证及事件，写 CI_UNCONFIRMED 和首因，不能将“已推送”写成“已触发”。不要为了给状态文件补 Run ID 再推一次。
