# R27 与 Android main 差异审查

2026-12-29。按 Git blob 逐个核对 63 份生产与测试文件，完整路径和散列见 kit/audit/main63.csv。下列行号对应 [3550a874](https://github.com/pan277942135/Yujian_App_Aistudio/tree/3550a8741aec86a067c2a61f9a8d71fbfdd72f36) 的静态源码。未取得本地开发机未推送内容，本次没有运行 Android 模拟器、真机、生产服务或重测 APK。已有代码仅说明可复用，实绘和设备签收另计。

## 先纠正基线

- [d80e2e12](https://github.com/pan277942135/Yujian_App_Aistudio/commit/d80e2e1228d651faa54aad36db851bdf452fff00) 已在 042f94f4 上一次性集成 DEV5 第三轮与 FLOW_R2 视觉 V01，共 32 个文件。继续从最新 main 开发，禁止重贴 11 文件或 V01 补丁。
- [3550a874 的状态记录](https://github.com/pan277942135/Yujian_App_Aistudio/commit/3550a8741aec86a067c2a61f9a8d71fbfdd72f36) 明列 FLOW_R2_VISUAL_V01_CI_CANDIDATE、NOT_READY。该次记录为 JVM 1639 全过，Lint 0 错误 102 警告，Release Kotlin 与 Debug 应用、测试包编译组装通过。device=NOT_RUN，Main 专项、59 项设备复验、服务回读尚欠，记录未消耗新轮次。按这两个 SHA 查询工作流未返回关联运行，不推断 CI 成败。
- [FLOW_R2 原合同](https://github.com/pan277942135/Yujian_Visual_QA/tree/c6c72731f619618ed246c44577948a5266fa9d31/FLOW_R2) 继承旧三轮、原 5 P0 与 1 P1。BODY、TURN、PACE 本次有直接增量。FLIGHT、EMPTY、PROFILE 继续归原计划，回归受影响接点，勿因本次改动关闭。未在 GitHub 检索到更新的 FLOW_R2 整测结论。开工先查共享 BUS 和当前工作树。
- 覆盖旧口径。FLOW_R2 中“尾尖不明不发光”、缺少独立展示资格直接仅扫描、固定总时长跳过动作等与 R27 冲突处失效。保留真实身份、隐私、低置信、数据安全、性能、退场与已有停止规则。历史摘要、表和样例不回写。

## A–H 逐路取证

|场景|主线证据与实质差异|本轮处理与验收|
|---|---|---|
|A 完整|FishScanRevealScene 617–648、848–868 已有独立素材、逻辑时钟和 Canvas 等待。RealmMaster 43–55 可接网格和光点。实绘仍依赖多项资格。|复用并验证，禁止重写全链。真实 GUI、YELLOW 正例分别拿到主鱼、随游、聚尾、引光、两鱼和接管证据。|
|B 只跳随游|RealmMaster 67–96 的静态投影可用，但 verifiedTip 来自已接收的 Prepared，376–401 仍受 complete、axis、water 等制约。|保留有尾静态投影。以禁行程、无可用航线等输入仍走波峰、静态聚尾、引光。|
|C 画内轻游|Swim 190 起已有缩放和缩程搜索。RealmMaster 207–224 需 complete、方向及可用路线。缩短路径不能证明保留原姿的限幅场景已接线。|确有缺口时增加原位尾摆模式，逐帧证头部、轴向、局部形变和边界，避免整层抖动。|
|D 原照留鱼|FishScanRevealScene 700–712 的 !allowsStandaloneBFace 进入 scanOnly，806–809 的 !approved 清空 wave。Overlay 331–405 需要 master 才进入多项效果。|保留可信局部轮廓与尾点，改用原照坐标画局部水波与星光。禁止将带手残留的抠图送入独立水境。|
|E 能游尾端不明|RealmMaster 75–79 先取 verifiedTip，缺失直接空。TailWater 57–71 的轴向极值是尾尖候选，不能当可靠性证明。|以当前实际网格投影全轮廓，动态取轴对齐包围框中心，保持可游。锁前随动，锁后光路独立。|
|F 静鱼尾端不明|TailStars 125–157 中 tip 为空则 pull/k 归零，即使补点，axis 为空也不做位移，后段仍可标记 gathered。|无朝向也能向静鱼框中心实际收束，修正回执。禁止由中心反推头向、尾点。|
|G 锁后失跟|RealmMaster 77–96 有精确锁姿插值，RevealOptics 220–241 有本地 locked，但一旦无源即 rejected，且 Overlay 126 以 master 变动重建对象。|复用锁点与曲线。验证锁前短暂失点、精确跨锁、锁后丢失、重组与旋转，无提前永久熄灭、二次发射或串尝试。|
|H 无可靠轮廓|FishScanRevealScene 505–538 在分类不可信和蒙版不可信处均有早退。后者 finishWait 后直达结果。Overlay 315–327 和 WaitGlowRenderer 210–239 是候选外框能力，未覆盖独立 H 轨。|只对鱼名已可信且无可靠轮廓的路径接原照揭晓。FRAME 仅框外流光，FILL 只留原照。均无聚尾、聚心、引光。拒绝识别和用户未确认维持原分流。|

## 共用路径差异

|对象|保留与补齐|
|---|---|
|画幅与等待|ScanProjection 65–99、FlowDrawing、WaitGlowRenderer、FlowR1Test 38–138 复用。普通拍摄、拍照页相册、首页相册核对同图同裁切。分离框光、入鱼、后续鱼体灯效，H 禁用后两项。|
|修补与转正|UnderwaterFinish 110–179 已有修补复审、自然凹口、鳍和躯干投票。FinEvidence 65、156、215 及 PondBody 已有 V01 改动。拒绝游动不得连带拒绝静态光源。ROD、HELD 先查当前首拒，旧失败不能直接定性新包。|
|鱼境选择|RealmPairs 47–65 已有五个 r24 资产，摘要与本包五图一致。FishRealmRuntime 156–166 允许 auto 带入 brook。新普通 R27 随机池限定五境，旧记录和独立放鱼功能仍能读既有场景。|
|时钟与证据|FlowClock 4–47 已有限步、关键帧及 19 类动作。FlowLaunch.missing 的 tailResolved 在 Scene 786 取自 wave/master 存在，未表示光源决策。为 NONE/BBOX 等合法终态明确完成信号。保护画布提交等待，补聚心、光头、外缘可见等实绘证据。|
|结果与字形|FlowR2VisualFrame.project、FlowR2VisualClearance 和 ResultSurface 214–239、319 已提供实测入口与避让。Scene 1209 和 RecognitionResultScreen 1156 调用未见向这对接口传入真实逐帧 visual、onVisualField。Overlay 663–664 只回报中心和末绘。Main 补测量传递与回执，别并建表单。|
|水缘与交权|YujianApp 1872、1884 已提供 LocalFlowTransfer。FlowTransfer 28–45 固定输出 ink=true count=1，1500ms 到期清理，无法据此证明画面无跳变。保留保护期限，补真实计数和可见首帧，接同一水缘。|
|放鱼入境|PondSession 89–124、256–296 已有 890、反向、召回及退出。复验修补纹理、鱼种归属、姿态和水境重开。A–H 是识鱼表现，B 面另判资格。|
|未触及|不重做登录、个人资料、保存事务、首页卡片或后端。保护旧入口、照片版本及 FLOW_R2 的完整 59 项。仅修被本增量破坏或直接阻碍识鱼接管的接口，外部问题回原账。|
