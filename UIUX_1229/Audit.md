# UIUX_1229｜Android 代码核对与实施顺序

核对日为上海时间 2026-12-29。源码来自 [Yujian_App_Aistudio main 的审查快照](https://github.com/pan277942135/Yujian_App_Aistudio/tree/7c780fe0be2d109e397ea9715281fc1394261cbe)。该检查点 `7c780fe0be2d109e397ea9715281fc1394261cbe` 的父提交为 `bdafe75b9bff3322e94fdcb9e71bb3e5629bcbbc`，对应 RESULT_FIX_01 BASIC_PUSH。最新可执行基线由开发现场重新 fetch 决定。`Baseline.json` 列出了检查点上的 Git blob，用于提示差异。**禁止检出或重置到这个快照来执行任务。**

## 从源代码定位

下表以 `app/src/main/java/com/yujian/ai/` 为默认 Kotlin 根目录。行号仅供寻找符号。审查是静态核对，不能据此宣称设备上的显示、帧率或触感已经通过。

|入口和当前事实|最小改动与保护|
|---|---|
|app/src/main/AndroidManifest.xml 应用 label 引用 @string/app_name，icon 与 roundIcon 分别引用两套 mipmap。app/src/main/res/values/strings.xml 仍是“渔见 AI”|核对资源优先级、变体现有名字、产品内显示名和已安装包来源。安装器由系统绘制。不要在应用里重做“安装成功”页|
|app/src/main/res 下 mipmap-anydpi-v26、v33 的 ic_launcher 和 ic_launcher_round，共用 drawable-nodpi 的 foreground、background，v33 另有 monochrome。另有五档普通及 round PNG|按同一冻结母版覆盖有效图源。预览检查 2×2 自适应 XML、3 个 drawable、5×2 兼容入口，避免只更新一张图或碰无关图标|
|app/build.gradle.kts 当前 namespace com.yujian.ai，applicationId com.yujian.ai.uiv2，另有 .v101qa 配置，minSdk 24，compile / target 35|品牌变更不改安装身份。按当前 source set 和 release 防护实现，不能只生效于 DEBUG|
|values/themes.xml、values-v31/themes.xml 和 drawable/startup_lake.xml 使用浅色湖景，API 31 的 windowSplashScreenBackground 为 #E5F6F5。MainActivity.onCreate 的 recovered=false 仍画静态 startup_lake|同步窗口底色、状态栏和可控首帧，切到 Compose 后复用同一视觉。保留原生 showStartupRecovery 分支、firstDrawMs 和 interactiveMs|
|YujianApplication.onCreate 已在进程级建立启动诊断和并行预热。MainActivity 在 IO 查 StartupCrashReporter.hasPendingReport，恢复视图可脱离 Compose 工作|不把启动等待绑定模型，不创建第二套引擎预热。恢复确认重建后不循环开场|
|YujianApp.kt 约 267 行直接取得 sessionManager.guestId()。application-core 的 UserSessionManager.guestId 在缺失时同步生成并提交 guest_id。首存提示也使用这个身份|先读旧身份和安装信息，再生成新游客。独立保存首次体验状态。检查所有可能更早初始化身份的调用点。不要通过调用 guestId 来检测旧用户|
|YujianApp 中 NavHost 起点 home，约 2126 行 resolveHomeState，约 2131 行等待一帧后可触发 homeInteractive，约 2215 行调用 HomeScreen|在实际入口协调显示权，目标确定前保持首帧。错误或同步 UI 也须可交互后才计时。遮挡期间不启动被遮住的首存、滚动、点击、焦点或统计副作用|
|ui/home/CatchArchiveState.kt 有 ownerKey、sessionGeneration、resolved、loading、error、dataPartial、statisticsPending。beginLoad 在同账户时保留旧快照，换账户时重置。ui/home/HomeStateResolver.kt 的未解析结果为 null，合法记录需非空 id 以及物种 id 或名称|按 matches 过滤迟到响应。沿用真实可展示记录，不按统计数字或空列表推断刚安装。明确错误交接。同账户刷新不重复演出|
|ui/screens/HomeScreen.kt 约 93 行 R212DawnEmptyHome 与 165 行 AquaGlassHomeContent 是两条真实分支|把当前首页内容作为交接终点。复用既有 dawn 与 aquaglass 布局、统计、头像、玻璃卡及底部安全区。不要更改历史未使用首页来交付|
|ui/home/HomeCameraButton.kt 通过 boundsInWindow 写入 CaptureNavigationTransition.homeCenter、homeDiameterDp，内部包含相机预热与权限处理。正常首页还需核对 aquaglass/AquaGlassCaptureCta.kt|直接读取同窗口已测量的光学几何，清除旧代锚点。可复用纯绘制组件。启动或演示中不可调用真实点击事件来模拟折射|
|ui/home/R3ShutterLens.kt、R3ShutterPulse.kt 及 recognition-ui 的 CaptureNavigationTransition 管理快门。HomeGoldMotion 和 HomeCardSequence 管理稳定后的翻页反馈|保留真实导航原节奏、双波所有权、卡片稳定后探出再流金和中断保护。单独处理示例卡落定效果，不能伪造真实翻页事件|
|YujianApp 内 enterCapture、FirstSavePromptCoordinator、保存回流及 onFirstPhotoDrawn 处理真实业务|只有在退出示例且用户点击真实拍摄入口后才进入原 capture 流程。示例结尾不走保存、首存注册、成就或真实记录加载|
|recognition-ui/src/main/java/com/yujian/ai/ui/designsystem/haptic/YuJianHaptic.kt 有 Light、LightImpact、Medium、Success，Manifest 已含 VIBRATE|复用已有触感策略。仅在系统允许时针对咬口短双击增加局部适配，旧设备用现有反馈，不更改全局节奏|

## 打包时发现的主干变化

初次调查为 a5d12b6。第二次复核已在 7c780fe 发现 RESULT_FIX_01 进入 main，19 个文件发生变化，包括 YujianApp.kt、AquaGlassHomeScreen.kt 和新增的 ResultLandingUi.kt。以下行为已存在，按新代码接入。

- YujianApp 约 1879 行调用 homeControlsReady。真实 Home 需处于 RESUMED、没有 flight 和 pendingSavedAttemptId、没有详情共享照片及拍照转场。新启动遮罩只附加可交互约束。启动目标就绪仍依据布局、当前身份和有效数据，禁止用“交互已开放”反向作为卸下遮罩的先决条件。
- LocalResultLanding 传递 interactive、showSaved。真实保存提示与 SaveDestinationKey、flightOwner、同步、错误、迁移和首存资格绑定。保留真实提示的 1350 ms 逻辑、与分页和快门错开的 savedNoticeBox 以及诊断入口显示条件。不要用遮罩伪造一次保存。接管前不要提前消耗提示或透出底层诊断入口。
- 当前 SavedPhotoFlight 已按照片身份、版本和绘制时的真实几何交接。沿用 sourceAtDraw 和对应显示计划。OOB 使用独立示例身份，不得创建 pendingSavedAttemptId、改写 activeFlight、resultCover 或复用真实相册回流的冻结图层。复用 ResultLandingUiTest 的控制可用性、提示位置和提交绑定保护。

## 任务之间的边界

- 今日需要开发的增量为产品名、图标、两路启动转场、首次体验。安装截图、先前候选、拍照流程和鱼境讨论只用于辨认需求。
- 首页鱼鳞流金 HG22、HOME_FIX_01、RESULT_FIX_01、DETAIL_FIX_01 与既有拍照识鱼改动按最新代码保留。HOME_DETAIL_FIX_02、CAPTURE_R27_FIX_01 及识别专项各有独立范围，本单不代为执行，不恢复其他任务设备轮次。
- 首页玻璃卡、双波快门、首存引导、R26.2 正式识鱼及后续已合入增量继续各自维护。首次体验只模拟一次记录，无数据库迁移、模型改造、云调用、导出或改动既有首存条件。

## 建议分工与本地验证

|顺序|建议归属，沿用最新 Main 同职责实现|可独立检查的输出|
|---|---|---|
|W0|现有启动和资源加载链|当前基线、入口对应表、同名实现与未完成项|
|W1|app 资源与 theme|合并资源解析到新名称和同一图标，启动底色一致|
|W2|启动路由协调器、独立安装级状态、本地恢复|纯函数决策、初始化顺序、热恢复、跳过与完成不可重复|
|W3|启动时间线、绘制层、Home 布局锚点|72 组参考值可抽样，空与有鱼获两种接管，迁移和异常分流|
|W4|首次体验事件归约、局部素材解码和手势|三种鱼、五境、任意等待及一次性反馈|
|W5|鱼体网格、钓组运动学、按水面分层绘制|630 组参考值可抽样，真实嘴点、双向转身、入水与出水|
|W6|快照、原景识别、示例卡与退出交接|同一帧身份、无写库、返回和二次选择无串联|
|W7|本地 JVM、仓规基础构建、提交和普通推送|实际检查结果、源码和远端 SHA、CI 是否已创建。到此停止|

新增名字仅表示职责。文件路径、类名和复用方式由开发者依据当前仓确定。避免将帧动画、素材解码和触感控制全塞进 YujianApp.kt。不要要求用户手动代查 Main。
