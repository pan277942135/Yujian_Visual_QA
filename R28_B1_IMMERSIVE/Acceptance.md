# V1.0 精准验收 × V1.1 视觉工具 · 执行卡

## 最小可执行路径

以 Cases.tsv 六项为一次定向验证。F1、F3、F4、F6 尽量串成一次普通流程，复用一条记录与同一段原速短片，F2、F5 用反例。F2 优先走可用的普通拍照入口，无法获取可信相机样本时用相册同类图并分列拍照待验；如改到拍照专属逻辑，须补对应真实入口。F4 走保存鱼获，保存并补充在宿主核对路由和回调，若修改了二者的业务分发则补一次隔离记录验证，不增加整轮。宿主数学测试只测逻辑，不把 24 条向量变成 24 次模拟器重跑。主档 C，联合 B 画面和 D 数据证据，A 为先行宿主检查。原台账上更严停止条件优先。

### A　先对算

- Node 18+ 执行 node tools/check.cjs，校验冻结哈希、24 条期望值、四档和布局。无 Node 的 Android 宿主可直接读 JSON 并在 Kotlin 测试中断言，原脚本供对照。
- 测试将输入 width/height/bbox/extra 传给真实 Kotlin auto，输出 JSON 数组，每个对象为 id 加 expected 内同名扁平字段，缺主框时显式 rect=null、keep=null。运行 node tools/check.cjs /绝对路径/actual.json。不得用 expected 生成候选实测。布局 layoutA 是 Demo 的可复算参照，脚本只校验其 JS 来源，截图需另验。
- 设计坐标中要求 level 一致，p/base/x/y/rect 误差≤0.5 单位，s 的长边映射误差≤0.5，crop/cover/keep 误差≤0.0001。此为本包工程比对容差，不改求解规则。重点检查宽 2256/2257 同高 900 的 .64 相邻分支和 .5 主框跨度。另补 EXIF 1–8 含镜像、非法框、过期 Attempt、双鱼选择、L3 正留边、L4 整图、V1 旧数据、越权错图和进程重读。
- 从 SourceMap 复核当前测试。候选包括 :recognition-ui 的 PhotoDisplayContractTest、ImmersiveFramingTest、FishScanHandoffTrackTest、R253WaterSeamGeometryTest，:app 的 PhotoDisplayFlightParityTest、R257ResultAndDetailFusionParityTest、DetailInputTest。筛受影响用例，新增 R28 契约断言。旧预期如只约束原展示，保留其适用入口并另测新版，不笼统删断言。按当前模块真实任务选择 testDebugUnitTest --tests、编译及 :app:assembleDebug；仅在相关时编译和定向执行 instrumentation。ResultSurfaceR253RuntimeTest、FishRecordDetailRuntimeTest、DetailPhotoOwnershipTest 可按方法复用，先核对是否触碰停测，禁止整类盲跑。

### B　实时三栏

从 Android 根目录运行，KIT 是仓外已校验解压目录。首次建立私有场景，新运行用不同目录，续接沿用旧断点。

```bash
umask 077
export PILOT_DATA="$HOME/.local/state/yujian-visual/r28-b1"
mkdir -p "$PILOT_DATA"
tool() { python3 tools/visual_dev/visual.py "$@"; }
# 只在首次预备参考图时调用，输出目录必须尚不存在
bash "$KIT/tools/prepare-refs.sh" "$PILOT_DATA/refs"
# 选相应模板复制至上面 refs 目录，先完成下面校准
scene="$PILOT_DATA/refs/detailA.json"
cp -n "$KIT/qa/detailA.template.json" "$scene"
```

- Main 的 imaging.render 要求原始 PNG，脚本只转换 WebP 封装，不裁图、不缩放。若无对应命令，使用原机已有可信解码器做同尺寸 PNG 并核对。不得修改冻结 WebP。结果左屏参考裁区 [13,60,600,1290)，详情 A/B 全屏参考。B 结果可分上部与详情 B 对照、下部与结果对照，单独记录两种来源。
- qa/*.template.json 是待校准的 screen 输入。填真实 SHA、包、activity、设备、签名、照片与记录摘要、Session/Attempt、字体、刷新率和渲染器。确认 screen_size 与 screen_box 半开边界、系统边距、接管时间和面向；以宽等比配准，canvas 足够容纳两张纵向画布。校准 include/exclude、未遮盖 roi 和同样本稳定 anchor，静置空操作测噪声后填合理阈值。输入中 0、null 和 REPLACE 是故意未配置值。拒绝直接使用示例参数、拿变化中的鱼或按钮当稳定锚，或者把所有差异都排除。改版使原锚不存在时分区登记新依据并保留之前证据。原始图、配置、工具输出及记录身份全在仓外。
- 运行 tool doctor "$scene"，在单独终端持有 tool serve --reserve "$scene"，云机前台浏览器打开工作台。沿用已有健康 AVD、ADB、Gradle daemon 和构建缓存。核对当前 CLI 与适配器后 tool prepare "$scene"。screen 需先从普通入口到正确一帧，tool baseline "$scene" b01。三栏固定为冻结稿、普通改前、当前实屏。对离线原图可执行 tool compare "$scene" "$before" "$after" "$new_dir"。离线结果只计到 T6。
- 快照只有 home_glass 专用桥和通用 screen。禁止套用首页 stage/prime、D 卡亮度测区或谎报热调。第一轮直接 screen 出图，若有新版适配器优先复用，否则只在需要多次材质微调时做小型隔离导出桥，按 ADAPTERS.md 复用 validate/verify_source/values/edit/clear/wait_draw。在同组件单变量调水线抬升、融合带强度或字距，检测上下限、方向、复位。不得把构图门限调成能过单张图的特例。不可用时走增量编译、同签覆盖安装、普通入口恢复及三栏刷新，不因工具建设阻塞产品。
- 参数改动须绑定真实组件、唯一请求、状态摘要、绘制及 GPU 提交、像素方向和浏览器显示回执。禁用固定等待取帧。无桥时正确写明仅普通截图。反向、复位、退出、断线和错误样本都不能冒充新帧。撤覆盖、换回干净源码普通候选，核对 APK 来源、签名、模型、ABI；普通入口确认。跨源码切换要重新绑定源和场景，保留同一实测输入及外部改前 PNG 做对比，不伪造相同 cohort。核对 generic_restore 需要的普通路径与 entry.json，不能默认 launcher 就到目标记录。
- 标准字号常规手机首屏目标为不滚动即可看见关键信息、手记及结果双按钮或详情鱼获记忆入口。检查长名、空值、大字、横屏和系统栏只用一次适用的布局边界验证。无触控冲突，不裁头尾、不露白边、不切字、不出现第二条鱼。图片区不可比时用真实 BBox 保留与变换核对，另测可比区域的水线走势、文字、金笔、图标、指标基线、色调、按钮或记忆区域。分别记录改前→改后→目标偏差和剩余偏差，禁止凭整图 MAE 判定高保真。

### C　短片与关键帧

留存带 PTS 的原速片，按需用 tool frames "$clip" "$frames_dir" 0 84 提取实际有效帧段，参数以当前 CLI 为准。只看首个差异及相邻帧、关键中点、终点和反向归位。记录采集 FPS，不把掉采样归因于应用。零时刻按同一次事件计算，不重定义识别钟。一次片段可支持多项。

| 片段 | 证据与拒收 |
|---|---|
| 选图、揭晓与接管 | 首次真实照片、检测完成前后、交接前一帧、目标首帧与稳定帧。对比图层所有权、plan、鱼头尾、鱼名基线、Hero 及水缘。无指令变化时不得出现第二次缩放、跳字、空帧、遮挡或两个标题。 |
| A→B→A | 采起始、1/4、中点、3/4、稳定和中途反向。核实原 890 ms 时间映射与减弱动效路径，图片层可动，字段、标题和资料静止。单击与 255 ms 双击互斥。不得反向镜像、到半帧突切整页、连续点击复位闪烁。 |
| 保存→卡片→详情 | 比较离开起点、飞行过渡、卡片接住、详情首个有效图像与稳定图像，禁止矩形贴片、错图、空白后重构图。首页自身翻卡性能不在本轮计数。 |
| 详情滚动与返回 | 在水面跨越视口、键盘起落、取消编辑、全屏还原前后核对可见锚点。滚动只移动同一内容，不产生第二条分割线或独立漂浮背景。 |

同一身份、同一视口的非动画接缝，映射后的稳定图窗四边、字段和文字基线优先用实际布局/绘制坐标校验，允许至多 1 物理像素舍入。超出先排查采样、Insets 与时序。跨屏比较归一化源裁区和映射，不将视口改变计为跳变。光学、倒影和字体轮廓另列视觉观察，审美与真机手感交由产品签收。

### D　数据与收尾

复用 F4 一条数据确认 record/client/owner、照片内容版本、原图可读、A 计划与真实鱼境素材引用。编辑未提交不影响落库，重复点击无第二条，强停重开只在专用测试环境执行。旧数据和缺失分支用宿主构造或现有隔离样本，禁止篡改真实图库。

- 将 qa/ledger.empty.json 首次复制至私有运行目录，先用最新 python3 scripts/check_functional_rounds.py "$ledger" 核对计划，确认 plan_sha256。编制快照空账为 RUN_SCOPE（退出码 1），不代表失败或通过。续接禁止覆盖。当前 C 档每轮记录 source_sha、apk_sha256、device、run_ref、real_entry_ref、clip_ref、keyframes_ref，另附 B 三栏 baseline_ref/before_ref/after_ref 和 D 数据索引。各项状态、失败归因及修复证据遵循最新 FAST_DEVELOPMENT。分母只取 F1–F6，不能把宿主或截图数量混进去。
- 一次定向验收，实败后最多两次有效修复复验。只补有影响的路径，按新账要求提交全体结果，沿用证据必须满足仓规且注明出处，不能跨不相同的候选借过。第一次复验无改善即换诊断方法。同症状达上限或历史更严门禁立即停该项。只有缺证据时补同候选草稿，不另开轮。不可把旧问题改名刷新预算。
- 记录 T0–T7、首图、复用、构建、安装、恢复、显示、失败重试和总耗时。热调 5 秒、源码小改 120 秒为诊断目标。无计时专项不补样刷 P95。释放自己的设备租约和临时覆盖，保留脱敏索引与仓外恢复说明，终止本任务独有服务，不关共享设备。
