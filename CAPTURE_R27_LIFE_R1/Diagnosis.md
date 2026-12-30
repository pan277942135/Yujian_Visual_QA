# 专项一｜从画面追到实际送绘

**结论**　两鱼都已分离。Main 当前有三种会叠加的机制。转正与原地的尺寸规则不同，前游的摆幅在凝字时衰减，运行时转角保护还能让已选前游永久退成原地。前两项可由源码直接复算。第三项有可重复的数学反例，需在生产类及同源实屏验证。无法据此认定录屏的鳜鱼一定触发了某条拒绝分支。

## 1　证据边界

- 本次华为录屏显示 V13.1。安装包来源 SHA、原照片字节、M0 与逐帧投票未由录屏提供。t 为视频时间，S 为生产逻辑毫秒。不要将两者直接相减推断模型耗时。
- 草鱼 t=48.40s 已入水，49.20s 尚大，50.00s 约 36% 屏宽。50.00–53.55s 中心从约 51% 至 35% 屏宽，后段视觉变化弱。53.80–54.18s 快速回归只作邻接观察。
- 鳜鱼 t=131.48s 仍在照片中，132.16–136.29s 已入水，近满宽、头左上尾右下，有小幅变化、未见明显前游。鱼嘴旁突出物待原照确认。136.55s 后裁头独立处理。采样帧只能给出首偏差区间。
- [历史实测](https://github.com/pan277942135/Yujian_QA_Evidence/blob/e9e5ea63f5998ec36968ec5fc61d3d95e6c0e72f/NIGHT_1229/N1229-43d28a9/T1/R02/motion.csv) 和 [送绘记录](https://github.com/pan277942135/Yujian_QA_Evidence/blob/e9e5ea63f5998ec36968ec5fc61d3d95e6c0e72f/NIGHT_1229/N1229-43d28a9/T1/R02/first.csv) 以 captureSHA 对齐。0356e36 的 A01 计划 SWIM，提交净移仅 2.06px，屏上 net_px 约 −0.019px，尾部峰峰值 19.99px。A02/A04/A05 实测约 158/113/108px。A01 已在提交时接近不动，应先排查姿态选择。历史样本与本次鳜鱼没有同图证明。
- [主仓编制版本](https://github.com/pan277942135/Yujian_App_Aistudio/commit/3ecc2b1a57cf52501547a0be4812828dd65e87d3) 的 [规范](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3ecc2b1a57cf52501547a0be4812828dd65e87d3/harness/FAST_DEVELOPMENT.md) 与 [工具说明](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3ecc2b1a57cf52501547a0be4812828dd65e87d3/tools/visual_dev/README.md) 均标 V1.0。用户已提供 V1.1 执行要求，未据此假定已合入。

## 2　冻结参照确实有两条路径

[原型中心 R27](https://yujian-prototype-lab.pan277942135.chatgpt.site/#/review/capture/R27) · [GitHub 冻结包](https://github.com/pan277942135/Yujian_Visual_QA/tree/bdaee516753e94d201cdb919ac66833d953dc6bb/CAPTURE_R27)

原型中心源码 b077a77602243a9e83615e4b5996c608be9f0bfe。按 dist/catalog.json 的 capture-r27-3a6535cbb390 及 studio.js 的 getDemo 还原，Web 字节数 37397230，SHA-256 为 3a6535cbb39064bae090911e3cd5539d93cfe8c623389713e0af48a3feb3a0ab，与 CAPTURE_R27/artifacts.json 一致。完整版登记值 2f38e651cedd246327642458519dd388dbab026a37ebc8c5b5aa77e4ce522513。Web 已核验，完整版由执行端按需校验。优先复用本地固定副本，无则按该目录 README 和 restore.py 在仓外恢复。不要直接执行旧合同。

- R27 的 paint(i,n) 按 idx 分流。默认竖图走 A.draw → r23SwimPose → r233RawPose → r231MeshVertices。含 r232TargetScale 的 420×0.42 目标与比例夹限、约 640ms 渐变、曲线切线、发力滑行、弧长约束和法向截面。自然模式 yjStyle=N 另调相位及发力包络。该 42% 是名义值。
- 上传照片及其他样片在有效 rig 下走 B.engine → rig27.pose → SwimCore.mesh。按真实轴向裁区建网格，56×16 单元。内部时间为 2550 + 3000 × smoothstep(3860,7280,S)，外层再按 3860–4550 混合。目标长度取视口宽乘 0.75 至 0.57 的带微调深度曲线与高度余量限制的较小者，再按边界收敛。参考振幅输入 0.061、内部频率 1.36、行程因子 1。非线性时间映射后不能直接把 1.36 当作实屏每秒频率。
- 先按原照画幅、入口和动作场景匹配参照。A 看转正前游，C 仅参考克制的局部屈伸，E 看尾尖不明仍能游，G 看锁光后不重发。最新产品规则覆盖旧演示中可绘鱼体静止的情形。手工指定头尾只作高保真参照，不注入正式识别。
- 原型说明含 6200ms 基准。普通配对路径按 [RealmPairs.kt L70–75](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3ecc2b1a57cf52501547a0be4812828dd65e87d3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/realm/RealmPairs.kt#L70-L75) 与 [FishRealmRuntime.kt L160–163](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3ecc2b1a57cf52501547a0be4812828dd65e87d3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/realm/FishRealmRuntime.kt#L160-L163) 默认 7800ms，且 [RealmMaster.kt L1054–1069](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3ecc2b1a57cf52501547a0be4812828dd65e87d3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmMaster.kt#L1054-L1069) 解析现代配置依赖 locked.duration==7800。H=duration−520。不得为对齐文字硬改时长。场景以真实启用标志和时钟分开报告。

## 3　代码级定位与反证

### L1　同一鱼层在不同分支会出现两种尺寸

[Swim.kt L36–73](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3ecc2b1a57cf52501547a0be4812828dd65e87d3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/Swim.kt#L36-L73) 与 [L253–372](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3ecc2b1a57cf52501547a0be4812828dd65e87d3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/Swim.kt#L253-L372) 给出下列差异。

- orient 的 baseScale=min(0.92,0.37W/max(框宽,框高))，还要接受安全半径限制。缩放在 S=3860–4080 完成。居中横鱼目标前移 0.15W，经 0.09–0.22W 夹限、空间分档后最小可到 0.055W。方向正负和偏心都会改变目标。可见长度常比含透明边框的尺寸更小。
- 走 center 时纵向路径弯度为零。左右 lane 的曲线项为 0.055×travel×t²(1−t)²，峰值仅 0.055×travel/16。720px 水域、行程 108px 时只有 0.37px，无法产生明显下潜轨迹。中心位移为单一 smoothstep，与尾摆节律无直接耦合。
- IN_PLACE 与 STRAIGHT 共享 unturned，只按可用范围、位移及摆幅求最大容纳比例，最大 1。angle=0 时保留原照片的斜姿。IN_PLACE 的两端权重 station²，躯干中部变化很小。相同画幅因此可能出现大鱼悬挂与小鱼短移两种观感。
- 证伪办法为核查实际采用的 route、长轴有效长度、源框、比例、角度、中心和回退模式。若请求已经匹配设计而实屏偏小，优先查投影、裁区和合成，不照搬上述比例结论。

### L2　“没有转正”和“转到一半停住”要分别处理

[VisibleSupport.kt L262–285](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3ecc2b1a57cf52501547a0be4812828dd65e87d3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/VisibleSupport.kt#L262-L285) 从隔离后原鱼求 SwimEvidence、MotionHeading、TrunkEvidence 与 DorsalVote。补充审查 [MotionHeading.kt L10–60](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3ecc2b1a57cf52501547a0be4812828dd65e87d3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/MotionHeading.kt#L10-L60) 对长轴分量、闭合虹膜、厚度和尾部形状有要求。原判为冲突、弯曲等时并非所有复核都会运行。斜鱼要记录最先失败的证据，不可凭这一项猜测具体命中。

|第一处差异|优先检查|可排除的误判|
|---|---|---|
|rawHeading 空或冲突|原图与隔离后眼、尾柄、轮廓是否仍在，证据是否真实矛盾|未证明方向前不能把原地游判错路由|
|方向可信、rawTurn 空|背腹投票与躯干冲突，STRAIGHT 是否仍实际前移|不能为了水平强制翻面|
|方向、转角均有，规划即转直游或原地|turnReject、候选 factor、首个拒绝 S、投影与装饰余量|先分辨转角、网格、有效空间，不能归因修补|
|计划前游、selected 近零|同帧 requested 与 selected 差值，角速度、正向点积、三角形、越界与连续复用|静态 SWIM 标签不足以证明前游|
|selected 前移但屏幕不动|最后实际 Canvas、遮挡、帧提交、层序和素材身份|不可重复放宽判向|

[RealmMaster.prepareBase](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3ecc2b1a57cf52501547a0be4812828dd65e87d3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmMaster.kt#L45-L62) 已使用原鱼，现代 [prepareSwim](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3ecc2b1a57cf52501547a0be4812828dd65e87d3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmMaster.kt#L344-L366) 有方向、转角和空间分流。BODY_UNSAFE 在 options 为空的旧分支。增强 [L598–640](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3ecc2b1a57cf52501547a0be4812828dd65e87d3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmMaster.kt#L598-L640) 复用 safe.direction、safe.turn 和 fixed.plan。必须先证实运行配置，禁止全局搜索删除保护。检查无向时还要区分主动 stationary、NO_SAFE_TRAVEL、RESIZE_HOLD 和运行中锁死。

### 运行时可复算的角度冲突

[FishScanRevealScene.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3ecc2b1a57cf52501547a0be4812828dd65e87d3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L1105-L1148) 用提交回执推进 [FlowClock.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3ecc2b1a57cf52501547a0be4812828dd65e87d3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FlowClock.kt#L4-L52)。[RealmMaster.revealShadow](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3ecc2b1a57cf52501547a0be4812828dd65e87d3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmMaster.kt#L525-L576) 实际先选身体合法姿态，后续 [mesh](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3ecc2b1a57cf52501547a0be4812828dd65e87d3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmMaster.kt#L433-L458) 使用 lastSafePose。[PoseRecovery.choose](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3ecc2b1a57cf52501547a0be4812828dd65e87d3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/PoseRecovery.kt#L27-L80) 限制真实帧间隔至 48ms，拒绝时复用，逻辑时间差达 120ms 后可锁定刚体位姿。fixed 已有值时不会回到正常请求。当前 FRAME_BOUNDS 汇总不足以区分方向、角速与边界拒绝。

[Turn.csv](Turn.csv) 是旧规则数值推演。起点 0、D=7800、每次真实回调间隔 16ms、提交恒成功、center、转角 +π/2、turnDuration=640、静态边界全安全、非零弯曲。用 Kotlin 正式类固定中心充足水域、头向 (0,−1)，先单独隔离角度，再带真实网格复核。

1. S=4444 后遇 4450 停靠点，16ms 只走 6ms，剩余 10ms。下一步同时推进 26ms 到 S=4476。
2. 角度目标为 π/2 × smoothstep(4080,4720,S)。增量约 0.091958rad，实际 16ms 上限 0.05946rad。首次拒绝后目标继续走，48ms 上限 0.17818rad 无法追上。
3. S=4604 已复用 128 逻辑毫秒，锁在约 55.46°。继续弯曲仍可以有尾摆和几乎为零的前移。以恒 10ms、同角度及恒 16ms、45° 作反证对照。只有实际日志同现这一序列才能将它归因到具体照片。若实测先出现网格失效，转查该顶点与区域。

### L3　动作幅度与网格表达不足

[Swim.Grid 与 point](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3ecc2b1a57cf52501547a0be4812828dd65e87d3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/Swim.kt#L63-L159) 现有有向波幅约为 0.033 × 包围框轴投影长度 × sin(π×progress) × gain，投到屏幕还乘尺度与局部 u²。它已有相位差，主要沿固定法向偏移，缺少 R27 的弧长补偿和局部截面随动。临近 H 振幅趋零。真实尾部若落在透明框内侧，实际摆幅低于理论端点。旧 [MotionAcceptanceTest](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3ecc2b1a57cf52501547a0be4812828dd65e87d3/recognition-ui/src/test/java/com/yujian/ai/ui/recognition/v3/MotionAcceptanceTest.kt#L18-L76) 主要验证路线、净移和全段往返，不能独自发现凝字末段弱摆。检查同一真实后段点的刚体残差和相位，不能把 tailResidual 或 TRACE_ONLY 当作实屏通过。

## 4　同输入几何复算

[Reference.csv](Reference.csv) 共 181 个 S 点，20ms 网格加关键事件。取 694×1536、中心 (0.50W,0.45H)、原长 0.84W、厚长比 0.28、朝左、水平无转角。R27 直接运行已校验 Web 的 SwimCore.mesh 数学核心，加 rig27 外层混合。Main 用 orient 的 center、gain=1、满行程与连续形变公式计算，假设不触发边界和恢复。两列均为几何采样，未取真机像素。chord 为首尾中轴点直距。法向偏移以中轴 28/56 为原点、5/56 至 25/56 为参考方向，spine85 取 48/56，tip 取末站。数值按 W 或 H 归一。

|时点或区间|R27 导入图参考|Main 公式|
|---|---:|---:|
|4080ms 首尾弦长/W|0.840|0.370|
|6450ms 首尾弦长/W|0.584|0.370|
|接管开始首尾弦长/W|0.567|0.370|
|6450 至 7280 前尾点法向峰峰值/W|0.0886|0.0142|

这是定位偏差和设计热调的标尺。默认竖图用另一条路径，真实尾部、局部遮挡、有效水域和向后预摆都会改变数值。禁止把样例曲线直接写入产品、按约六倍放大尾摆或要求所有照片精确命中此表。
