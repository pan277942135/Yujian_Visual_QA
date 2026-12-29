# 根因复核与证据边界

本次中午真机录屏 47.941 s，868×1918，标称 60 fps。候选 [Android CI 52446536681](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52446536681) 在 12 月 29 日上海时间 12:09 启动，源码 f177361236e1d5aef5ee0c42e2dcb2b6483ba168。录屏没有可核验的安装包摘要，运行根因按可信度分级。本次仅作证据审视和源码分析。

## R2 复核范围

此页只保留历史诊断依据。设备路径、时间点和取样描述均供理解问题，R2 仅以源码和本地软件测试核对此处假设。

2026-12-29 核对 Android main [a5d12b60](https://github.com/pan277942135/Yujian_App_Aistudio/commit/a5d12b601ab0423c16f8074b7b7136d7572d5608)，已含 HOME_FIX_01。reference/main.json 初审登记的 37 个文件中 35 个 Git blob 未变，变动的是 YujianApp.kt 和 AquaGlassHomeScreen.kt。复核点 YujianApp.kt 仍有直接按首页路由展示 V131Panel 的调用，需继续审查共享层释放时刻。以下行号属于初审快照，不代表当前版本已复现。

## R1 历史审查

[审查基线 4a7b017](https://github.com/pan277942135/Yujian_App_Aistudio/commit/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf) 已含 8c7f890 的识鱼增量和 2a843f10 的详情修改。aa68466 后两次提交为识鱼专线开发授权和状态检查点。核查时未见已提交的 HOME_FIX_01 最终交付，不能据此推断本地进度。启动时必须再次核查。

对中午候选和审查点逐文件复核，ResultSurface、FlowR2VisualFrame、FishScanHandoffTrack、RecognitionResultHeroABFlip、RecognitionLocationPicker、SavedPhotoFlight、V131Panel 相同。RecognitionResultScreen 的共享水面选择已变，YujianApp 也有后续修改，版本按钮仍由首页路由决定。两条路径共同经过的结果页代码仍具备下列触发条件。未以静态检查宣称已在最新包复现。

## 逐项定位

下列行号指 reference/main.json 登记的文件。CONFIRMED 表示已确认的实现事实。PARTIAL 表示机制能解释样本的一部分。HYPOTHESIS 表示需排除其他成因。录屏现象和运行根因分别记账。

|编号|真机观察及影响|实现事实、判断及验证方法|
|---|---|---|
|P1-01a|1.772 s 照片已靠顶，鱼名仍接近七成屏高。1.893 s「鳜鱼」与 cm 并排，右侧已见待补充和 kg。|PARTIAL，FishScanHandoffTrack.kt 45–55 的墨迹移动与长重显现窗口重叠。FishScanRevealScene.kt 1313–1344 预量投影，ResultSurface.kt 356–486 对值、单位、空态和标签分别挂 field，FlowR2VisualFrame.kt 51–56、81–123 对单个字段分别按间距衰减。左值靠近墨迹时可先透明，远处兄弟仍显示。抓同帧投影、行框、逐字段实效 alpha 和首见时间，区分排版误读和真实像素相交。整行共用避让。|
|P1-01b|墨迹宽从过渡前约45%收到约21%，冻结参考约33%。|CONFIRMED，ResultSurface.kt 308–337、730–758 用最大宽180 dp、高48 dp和整张位图等比适配，透明留边计入。FishScanRevealScene.kt 123–125、1249–1254 共用量宽，FishScanRevealOverlay.kt 550–554 仍有未量到时的回退值。需量同字笔画、透明留边和实际采用分支。不能只改终态字号。|
|P1-02a|地点两行后手记和按钮下移约28/959，按钮与手势条垂直间距由约30缩到约2。|PARTIAL，ResultSurface.kt 246–261 缓存键缺地点行数，490–516 地点按实际内容最多两行，665–720 用旧表单高度算图高、当前高度算总高，整列有溢出路径。核对高度差与 scroll.maxValue 是否同增。预分配稳定行或短名，完整值只在展示层折叠。|
|P1-02b|5.873 s 长度标签被键盘盖住，7.872 s 同排换焦后顶栏移出。|PARTIAL，ResultSurface.kt 276–280 整列 imePadding 与 verticalScroll，375–447 两个请求器分别在获取焦点时发起 bringIntoView。标题随主图同列。区分系统浮层遮挡和重复滚动，测两次焦点请求时序及可视矩形，长重共用避让域。|
|P1-02c|32.142–32.208 s 手记短暂消失。39.320 s 白框在约 y=246 处截平，至键盘约279/959。|HYPOTHESIS，ResultSurface.kt 565–617 手记外框最小84 dp、内部四行编辑，系统只保证光标可见。主图与外层滚动、输入法和父层剪裁可能不同步。逐层导出未剪裁与可见 bounds、root 高、IME 动画、内部滚动。分别比对裁切、背景混色和真实移出，不能预认双重 imePadding。|
|P1-02d|41.637→41.670 s 标题下移221/548，键盘下移46/548。收完后与同地址输入前相比整列上移28/959，背景基本不动。|PARTIAL，RecognitionResultScreen.kt 808–823 系统返回分支仅请求收键盘，1097–1109 独立锁水线。ResultSurface.kt 226、246–280、717–720 在可滚布局中未见与该焦点配对的临时偏移恢复。核实收起时 scroll.maxValue 收缩、焦点保持、窗口重测及用户主动滚动。若偏移量不符，继续查父宿主，禁止强制归零掩盖。|
|P1-03|45.165 s 鱼头已出现 V13.1，表单仍在。|CONFIRMED，YujianApp.kt 1890、3865–3867、3940–3941 共享层后仍组合基于路由的调试面板。V131Panel.kt 44–50 以 available 和 home 决定顶端按钮。SavedPhotoFlight.kt 149–162、345–349 的目标渐显和目标首绘另有时钟。调试入口游离于这两项，需用真实交接状态同时管显示与交互。无调试构型单验。|
|P2-01|鱼眼贴系统浮层，白色标题和返回压在高频亮纹，尾鳍淡入水中。|PARTIAL，RecognitionResultScreen.kt 1148–1166、ResultSurface.kt 678–712 依保护来源与可用高度裁切。PhotoDisplayPlan.kt 465 起根据包络或权重求窗口，并不证明眼位避开顶栏。ResultHeader 784–826 用固定渐变。RecognitionResultHeroABFlip.kt 97 和 PageMatte.kt 58–77 的主体保护依赖 master、显示计划与开关。查原片本身是否截断，比较有无 master、矩阵对齐和双重渐隐。|
|P2-02|亮波穿字段、数值与单位距离过大、手记与按钮偏平。|CONFIRMED，ResultSurface.kt 381–475 短数值32 sp、占位18 sp，值占可用宽，单位靠列尾。565–657 手记半透明实色、保存按钮纯色圆角。329–336 修改为文字箭头。对照同字段空态和实值，控制字后波峰亮度，恢复本地组件细节。|
|P2-03|19.005 s 地点开关下方说明只露字头。|PARTIAL，RecognitionLocationPicker.kt 153–182、229–269 带安全区和高度上限，短屏与常规屏将滚动交给不同容器，提示位于列表末。检查首开、滚动到底、空列表、长列表和导航安全区。只能确认首开观感，不能推断内容永远不可达。系统日期/时间选择器保留。|
|P2-04|45.517 s 保存提示覆盖分页。|CONFIRMED，YujianApp.kt 3867–3881 由快门中心、半径和底距估算提示位置，没有以分页矩形避让。检查最新首页修复，沿用已有成功逻辑，只修增量。|
|CHECK-01|未见鱼境入口。|HYPOTHESIS，RecognitionResultScreen.kt 1213、1250–1266 同时依赖状态、enhancementEnabled、master、realm、查看原图、保存和 mayTurn。若资源不合格则隐藏可正确，必须用有资格、无资格、同记录迟到三个样本分列。|
|CHECK-02|已见青金双鱼、12 cm 和0.9 kg、新卡与保存提示。|保留回归。录屏不含完整识别前段、主鱼游动、翻面、二次保存、冷启动、另一路保存或真实性能轨迹，均不据此签署。|
