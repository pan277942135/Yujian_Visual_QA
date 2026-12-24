# AI Studio｜R24.1 水体连续接续 × 六项真机缺陷收口 FINAL

本文件为独立完整执行合同。只修 F01–F06 六项真实视觉缺陷；此前 R24 信息区排版、鱼种选择及最大安全填充的其他工作另行执行，仅允许其与本轮同源的必要几何接线。保留 V8 已有效代码和 V7 历史未结项。禁止引入 V9/R22 B、R23 鱼境和游鱼动画。不得修改冻结 Demo。

## 00 基线、资源、工作方式

生产仓 pan277942135/Yujian_App_Aistudio。审计基点 87e4f84b78a35fcbb2c84467aee7bdafd2d52dc7，Android CI 51502895267 success；Debug artifact 17733504386；Admission 51502895299 failure（旧来源记录）。首先同步真实最新 Main，确认 V8 交接、现有任务与唯一写入者。参考 SHA 不是回退指令，录屏也不能反证实际 APK 摘要。

复用已上传资源，不新增视觉图或重新生图：
- V7 [Yujian_R205_V7.zip](https://github.com/pan277942135/Yujian_Visual_QA/blob/4bf06fe0ddc322e48b2fd237d6ac360eebd868ac/Yujian_R205_V7.zip)，登记 SHA256 7fe47facd67f5aa683cf6cfd13dedfb297295c0c43db3fa019340def9501442c；R20.5 HTML SHA d323016b66991f3e3609834bbad027b29b2440fd1d5f1c351480ca35622f9a82。核对 R205-01/02/04/05/06/07/08/16 与 [固定参考合同](https://github.com/pan277942135/Yujian_App_Aistudio/blob/d921719114b6007e3d7c779a6652aad23ea69c07/docs/design/Yujian_V24_Demo_R1_R16_Acceptance_Contract.md)，不假定参考 PR 已合入。
- V8 [Yujian_R212_V8.zip](https://github.com/pan277942135/Yujian_Visual_QA/blob/3e7da4ac579364f14b2b78052997e8bc06f64207/Yujian_R212_V8.zip)，登记 SHA256 d143f40476e08e2ea02181f533cafb5e3bf4521383560501b51821ffd5e37cfc；R21.2 HTML visual/Yujian_V24_Visual_Demo_R21_2.html SHA e75654a8956ce688a176c9f6f98b677d0e173e944deab6091a2b2a3de7c56c9e。阅读 README、Yujian_R212_Codex_V8.md、reference/source_index.csv、qa/r212.csv。
下载后实际核实 ZIP SHA、CRC、内层 SHA256SUMS。两包中的 GCP／模拟器／分阶段 Push 模式由本 AI Studio 合同替代。禁止将资源包、HTML、演示素材、录像等打进产品，禁止将用户真机原照片、视频、账户身份、原始日志公开上传。

保留 CameraX、原片方向、权限、相册、MagicTouch V2、真实 Mask/FishPath、鱼种分类、原照、6200ms正式识鱼、凝字和双拨庆祝、A/B890ms、首页→详情420ms、详情→首页320ms、详情B返回先320ms还原A再320ms归卡、保存照片320ms、目标真实交接后540ms双波、表单和数据读回。不得使用延迟、虚假首绘或回退旧素材掩盖问题。本轮不改模型、不重写业务、不重新设计整页、不本地产 APK、不跑模拟器循环、不自行 Push。用户一次 Push/CI/华为测试。

## 01 六项现象、源码机制及证据级别

以下路径均相对于生产仓，在审计基点核查。当前行号仅定位，执行时按实际符号检索。

F01 相机预览下沿缺柔白水光：真机在约0.77H处水平硬切。IdentifyScreen.kt 881–957 中相机 PreviewView/定格矩形实际高度 cameraAreaHeight=maxHeight−panelHeight；CaptureFrostedBackground.kt 30–39 在后层调用 AquaWater.camera / cameraLake。AquaWater.kt 93–145 把水体固定注册在720H/935行，且位于相机 Preview 之下，无受实际预览底沿控制的局部前景柔融。已证实机制，实际像素路径需真机核验。

F02 冷启首个 Result A 照片/表单硬切：AquaGlassAssets.kt 中 AquaGlassFrozenStore.getOrLoad 187–195 才注册三张 plates；V8 HomeScreen.kt 72–84 空页走 R212DawnEmptyHome，未必进入正常首页的 Store；CaptureFrostedBackground 22–39 冷路径只准备单一 SharedAquaGlassPlate。AquaWater.foreground 63 在 plates==null 时直接 return，RecognitionResultHeroABFlip.kt 96–103 又仅在 handoff.master!=null 时绘水膜。冷路径错过三图准备及 master 未就绪是可证伪的主要根因假设；必须记录真实 readiness/Attempt 才能判定首次缺失究竟由哪条路径造成，不能只凭截图断言。

F03 详情上滑水体脱离：FishRecordDetailScreen.kt 151–169 固定全屏 AquaGlassBackdrop；419–545 的 LazyColumn 滚动实际 Hero/表单；FishRecordHeroCard.kt 545–555 在 Hero local 使用 h−w*810/366 的 inset 自算纹理。AquaGlassHomeScreen.kt 1211–1221 detail→lift=1 绘固定全屏 raised plate。这两种空间没有同一 scroll/seam 变换，存在确定的视觉错位机制，不能据此声称素材本身不同。

F04 B面鱼镜与表单硬切：RecognitionResultHeroABFlip.kt 59–75 在 turning/B master 分支提前 return@Canvas，只有 A 分支 96–103 绘 AquaWater.foreground；FishRecordHeroCard 549 行 front=1−smoothstep(10,140,localT) 直接把 B 面水膜透明度降至0。B及转动期水膜缺失是已证实代码机制。

F05 闪光灯启用出现方块：IdentifyScreen 1090–1118 的80dp外层 Box.clickable 未约束默认 indication，内部46dp圆才单独 clip(CircleShape)。默认矩形点击反馈是优先复现假设。检查按下、释放、ON稳定后，区分瞬时 ripple 与持续状态背景，不先断言唯一根因。

F06 首页黑鱼卡片进详情硬矩形：真实2.523s录屏中约1.4–1.8s出现悬浮硬边矩形照片、正文先接入，约2.0s才恢复水膜。CatchDetailTransition.kt 573–609 的 CatchSharedPhotoOverlay 只调用 drawSharedSource；SavedPhotoFlight.kt 20–72 PhotoEndpoint 只包含 box/image/圆角clip，照片移动层没有随动水膜；详情 suppressHeroPhoto/foreground 在交权期间关闭，异步 RealmMaster.restore 及 targetPose 缺失时 FIT/immersed 切换也可能改变尺寸。已证实绘制缺口，实际 readiness 次序及是否掉帧须靠日志和实帧判定。

关键文件完整路径：
app/src/main/java/com/yujian/ai/ui/screens/{IdentifyScreen,CaptureFrostedBackground,HomeScreen}.kt
app/src/main/java/com/yujian/ai/ui/home/aquaglass/{AquaGlassAssets,AquaGlassHomeScreen,CatchDetailTransition,SavedPhotoFlight}.kt
app/src/main/java/com/yujian/ai/ui/recorddetail/{FishRecordDetailScreen,FishRecordHeroCard}.kt
recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/{AquaWater,RealmMaster,RealmSpec,FishScanRevealOverlay,FishScanRevealScene,FishResultFramingPlanner,ResultSurface}.kt
recognition-result-components/src/main/java/com/yujian/ai/ui/screens/RecognitionResultHeroABFlip.kt
recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt

## 02 共用水体底层一次收口

1. 复用 R20.5/V8 的 r205_aqua、r205_raised、r205_calm 及原冻结 540ms 双波，不制作另一套水体。三层资源由轻量共用准备入口负责，不依赖先进入正常首页、不重复解码整套 shader/bubble 图、不阻塞 CameraX。原尺寸、身份、摘要不变，完整资源快照原子注册、幂等缓存，异步 ready 能真实触发重绘。失败记录，不把未绘当成视觉通过。
2. 建立共享 WaterFrame/WaterPlacement 或等效既有类型，包含实际窗口尺寸、preview/hero rect、真实 seamY、root/local 变换、可视裁剪、scroll/transition 偏移、素材矩阵、同一 phase 与真实 owner/Attempt/record/version。底板和水膜共享同一采样变换，各自只绘可见必要区域。不能两层各自用独立屏幕比例推算；固定 y=720H/935、h−w*935/420、h−w*810/366 仅原参考比例，不再代替实际 seamY。
3. 逻辑模型（非额外设计）：上方照片/Preview/B鱼境 → 真实 seamY 上柔白/立体水膜 → 同源 Aqua 表单/操作区。Hero 滚动 Δy 时，实际 seamY 同步移 Δy，底板纹理按这一个锚点注册且延展覆盖底屏，不重复完整 crest。顶部按钮/标题保留原固定层级。
4. 绘前景使用自己独立 saveLayer、裁剪及正确当帧真实鱼体保护矩阵，不能 DST_OUT 清除根底板。无 master/Mask 时仍保留照片边界安全柔融，未知主体贴边时优先保护原照，不造假 Mask，记录真实降级。A、B和转动鱼体位置不同，不误用 A 位置保护 B。
5. 复用现有诊断路径，增加限频、脱敏的 WATER_PLATES_READY、WATER_FRAME(page/face/rect/seamY/scroll/phase/masterReady/foregroundEnabled/owner)、PHOTO_OWNER(token/version/paint-ready)、FLASH_FEEDBACK(pressed/torch-real-state) 等等效状态。无私密照片、账户值、路径及原始日志公开。生产交互无新的调试入口。

## 03 六处修改方案

F01：以 IdentifyScreen 实际 PreviewView/FrozenPreview 底边为唯一接续定位。复用 R205-08 的841×430静水及同源上沿柔白光，在 Preview 上方、操作控件下方加局部前景融合，透明→原纹理连续过渡，与背后 AquaWater 对齐。正常取景、定格、首页进退、取消相册均保持正确。禁止加实心横白条、整屏青白罩、另起水浪；禁止改 Preview/Capture 的真实像素输出或把装饰写入 JPEG。水晶、相册、闪光、对焦与权限不变。

F02：空首页首次进入相机/相册预热必要三图；在真正 Reveal/Result 实际绘制首帧前能取得完整同源资源（先异步准备，不能拖延假装视觉成功）。保持可见底板，master 尚无时也有合法的最小安全柔融；真实 master ready 后以同一 seamY 和鱼体保护接入，不重启演出或水浪时钟。Reveal 最后一帧、Result 首帧、水膜与表单共用同一实际坐标。记录 plates/master/Attempt/paint 状态，冷空首页首拍与暖二次区别验收。无真机不得说这条假设已实证。

F03：FishRecordDetailScreen 从 LazyColumn 的实际 Hero root rect 与 scroll 合法测量产生单一 WaterFrame。AquaGlassBackdrop 和 FishRecordHeroCard 共享纹理矩阵；删除独立 viewport 重建，不另叠第二完整 raised plate，只绘必要区域；照片下沿、膜与信息区随真实滚动协调，Hero离屏后不把新波纹重复画进表单。底板始终覆盖，固定头部、内容滚动、手势回弹保持。短屏、安全区变化与未来实际 Hero 高度应适用统一接口，不另改首页80%或表单结构。

F04：将 Result A/B/turn 绘制与共享 membrane 合成拆开，解决在 B/turn return@Canvas 导致跳过水膜的问题。B 依据实际 master.spec.card 的鱼体矩阵，转动依据当前姿态，正确排除真实鱼体。Detail 不把水膜存在性仅绑定 front=1−smoothstep(10,140,localT)，A、中间、B及反向均保留一个连续接续层；无 master 按安全边缘方案。不能额外叠加纯白带，不能修改890ms、鱼体图像或独立分层翻面策略。

F05：明确80dp外层点击反馈与46dp圆形控件分工。确认原因后用独立 InteractionSource、外层无矩形 indication（或等效局部指示）及内圈圆形反馈，保留80dp可触摸/无障碍区域；不能全局删除 ripple。金色图标真实绑定 TorchState.ON，CameraController.enableTorch 的原回调、禁用条件和真实硬件控制不变。失败不冒充开启，离开/重入无方块。

F06：扩展既有 PhotoEndpoint/共享绘制结构以接受真实 WaterFrame；source/target box,image,clip 与底部膜共同插值。不要只让一张独立矩形原照飘到详情，而在目标接管后才产生膜；飞行单一 owner 负责共享膜，目标拥有后同坐标接续。保留 source 真实首页已确认裁切和 target 详情真实几何，当 master 尚未可用，选择可追溯的同一安全 plan 冻结本次转场，不在运动中忽然 FIT→immersed。不要另造遮盖图片的矩形卡片背景。使用真实 owner/record/version/token、实际 source/overlay 绘制及目标首绘回执完成交权；测量完成、解码完成或固定 delay 都不算已绘。修 suppressPhoto 导致膜空窗时，不通过提前解除重复照片守卫制造双图。返回从滚动后真实照片位置与实际来源卡矩阵启动；正常420/320ms时序不变，失败按既有安全160ms同源淡变留痕，不让未确认的5秒兜底冒充成功。保存320ms、落位540ms、B返回与已确认业务完整保留。

## 04 执行与基础软件验证

G0：真实主线、AGENTS.md、控制面、现有任务授权、资源摘要/CRC/内部校验，核对历史失败和范围，不重复 V7。
G1：共用 water readiness/geometry 与 F01、F02。
G2：F03、F04。
G3：F05、F06。
G4：基础验证、交接，软件合格才给用户一次推送。

纯逻辑单测/既有测试扩展：
- 资源三图原子准备、重复进入幂等、空首页首次而非正常页隐式注册、异步失败及 readiness 重绘、owner/Attempt 不串。
- 真实 preview/hero 边界、root/local 转换、scroll 正负 Δ、标准/窄/长画幅、安全区、部分/全离屏、A/B与中间真实矩阵。检查纹理采样连续、不重复 crest、不产生负宽高且底板不被 DST_OUT 清空。
- photo/source/target 同源水膜和几何插值、过期 token/版本拒绝、未绘目标不移除有效源、取消/回退；真实首绘语义不被删除。
- 闪光状态真实回调及局部圆形反馈、禁用条件、80dp 命中。
- 已有6200ms、原图保护、识鱼真实链、890ms、保存读回和首页/详情转换回归。

运行直接受影响模块 JVM 单测、项目基础单测、:app:lintDebug、Debug/Release Kotlin 编译、AndroidTest Kotlin 编译（仅编译）、现有生产资源及控制面静态门禁；命令按实际仓库任务。更新本轮发生真实变化的旧校验和对应正反例，不能降低其它门禁、删除检查或固定PASS。无环境则按 NOT_RUN 交接且说明，不能声称设备视觉已通过。不另跑模拟器长循环、不本地assemble APK。

控制面：保留历史、V8实际待验、V7既有未关闭项。若有 Git，代码提交A验证后，以真实A全40位SHA形成状态/合法证据检查点B，source_sha 必为真实祖先，验证状态及 Admission 后由用户两提交一次 Push。不得用B自身SHA、自造SHA、历史CI冒充当前验收。若 AI Studio 无.git，标记LOCAL_UNVERIFIED，交精确改动/测试结果/状态更新步骤，由用户在真实Git完成B。

## 05 华为一次性验收矩阵（候选生成后用户执行）

| ID | 用例 | 通过标准 |
|---|---|---|
| F01 | 空/正常首页→相机，预览、拍照定格、相册取消、返回，横/竖构图 | 实际下沿柔和连续，白光局部可辨；无生硬水平横边、全页蒙白或矩形残影，快门/侧控正常，JPEG原照无装饰 |
| F02 | 真冷启空记录身份首拍/首相册各走真实识鱼，暖二次；浅/深，分别记录资源缺失、master无效回退 | 首个真实可交互Result已在照片/表单交界显示膜，而非手记附近。无迟出现、硬切或闪色，真实6200ms与原照保存保留，无视觉证据不记PASS |
| F03 | Detail A/B向上/下滑、回弹、Hero部分/全部离屏，回顶部/快速返回 | 同一 seam 与水膜连续，不重复两道不相连纹理、不截断、不跳位；底屏承托，固定顶部/滚动正常 |
| F04 | Result/Detail A→B→A，0/25/50/75/100%相位及中断，浅/深 | 所有相位保持同源自然膜、无硬横切、重复膜、纯白带或全屏提亮；鱼体完整，890ms保留 |
| F05 | 有闪光硬件的ON、释放、OFF、连按、退回再进/恢复及无闪光禁用 | 瞬时及稳定态无方块、矩形涟漪；圆形反馈、金色图标跟随真实torch状态 |
| F06 | 首页真实竖图与横图进详情、返回；部分滚动后返回、B返回、保存 | 正常420/320ms与保存320ms保持；中间及目标首帧无悬浮硬矩形、跳裁/框线、双图和空白；同一owner/记录/version真实交权 |

记录原始录像 PTS、APK真实摘要、设备、source SHA、输入所有权/资源准备的实际阶段证据。不得以逻辑测试、单测或编译通过替代视觉闭环。

## 06 交付与范围截止

交付源码身份、资源核验、实际修改文件、F01–F06已证实机制/未决根因、逐项软件检查状态（PASS/FAIL/NOT_RUN/BLOCKED/DEVICE_PENDING）、测试命令及数量、控制面真实登记步骤与唯一推荐CI候选的取得方式。软件通过只写 SOFTWARE_PASS_DEVICE_PENDING，待最终华为验收再判断视觉通过。此前R24信息区、选择鱼种及左右填充剩余部分另行开发，不称已完成；保留 V9/R23 后续计划。不自行Push、不触发APK、不无限循环测试。立即开始。