# 识鱼 62 项｜源码复核及本轮改法

[接续指令](START.txt) · [基线和两项 P0](README.md) · [完整明细](Decisions62.csv)

以本地未推候选为先。下列“现状”均为远端 4a7b017 的静态对照，“台账”为 R1 旧证据，均不代表本地候选结果。原冻结条文只用于溯源，F01、F03 执行本轮首帧固定规则。当前只改代码，不运行下列用例。

## 01 入口、版本与有效识别

### I01 · 正式入口与调试开关 · 保留

P0　原动作 拆分　源码 主体在位　R1 台账 BLOCKED

**本轮**　从两构建默认入口读到 V131 的真实调用链。保留生产开关，严禁用调试面板、强制路线或改构建配置达成。

**远端现状**　正式呈现和实验选项分开。Debug、Release 的 R14 与 R161 均启用，V131 保留调试控制。

**依据或缺口**　已核对开关和编译记录，缺同批照片在两个安装包的实际路线、资源及时间轴对照。

**原冻结决定**　将正式算法与实验菜单、强选、观察开关解耦。两构建复用生产决策，保留实验隔离

**留待统一验证**　同一输入比对两个包的可达分支、资源摘要和实际 S，Release 不开放面板

[build.gradle.kts L70](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/build.gradle.kts#L70) · [V131.kt L62](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/V131.kt#L62)

### I02 · 主轨与背面解耦 · 保留

P0　原动作 拆分　源码 主体在位　R1 台账 BLOCKED

**本轮**　确认新版普通成功即使无可保存背面也保持 R27 主轨 7800 逻辑毫秒，不把配对信息缺失当旧版。保持旧记录解码和减动例外。

**远端现状**　普通新版配对路径默认主轨 7800 逻辑毫秒。旧非配对仍可取 6200，归档背面另行读取。

**依据或缺口**　缺有意移除背面资源后 D、H 仍完成蓄光和接管的实测。7800 不能当成从点选到结果的总耗时。

**原冻结决定**　新普通成功流统一 R27 时钟。无背面也能揭晓，历史记录解码独立

**留待统一验证**　D/H 去背面，校验蓄光 5690、接管 7280 只换算一次

[FishRealmRuntime.kt L154](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/realm/FishRealmRuntime.kt#L154) · [RealmPairs.kt L70](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/realm/RealmPairs.kt#L70)

### I03 · 检测阈值和主鱼排序 · 保留

P0　原动作 保留　源码 主体在位　R1 台账 PASS

**本轮**　保留现有主鱼、置信度和排序，展示层只消费同次已选结果，不重新估算分类资格。

**远端现状**　沿用检测弱阈值 0.20、强阈值 0.35、去重 IoU 0.45 和裁切扩边 0.15。展示策略不改分类结果。

**依据或缺口**　按冻结要求保留。定向覆盖分数边界和干扰框，后续不应为增加动画而提升识别置信度。

**原冻结决定**　保留模型契约和正式主鱼排序。不得用动画反推高置信

**留待统一验证**　阈值上下、空框、混淆类都经真实结果分流

[FishDetectionQualityGate.kt L46](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/application-core/src/main/java/com/yujian/ai/ai/FishDetectionQualityGate.kt#L46) · [FishDetectorEngine.kt L397](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/application-core/src/main/java/com/yujian/ai/ai/FishDetectorEngine.kt#L397)

### I04 · 小鱼、贴边与警告顺序 · 补记录

P1　原动作 复核　源码 部分覆盖　R1 台账 BLOCKED

**本轮**　在识鱼呈现入口接收可用的警告、主框面积、分类实际终态。缺上游值记未知，严禁造值或改变 8% 业务判据。

**远端现状**　多鱼或靠近 1.5% 边界可先返回警告，面积不足 8% 的分支位于其后。业务判断保持原顺序。

**依据或缺口**　现有 edge 进入低置信确认。缺 7.9%、8%、8.1% 居中和贴边对照，尚不能说明每种警告是否继续分类。

**原冻结决定**　记录顺序差异，警告不作第二次拒绝。8% 和 TOO_FAR 业务规则仅做对照，未经模型变更不改

**留待统一验证**　同面积 7.9/8/8.1%，居中与贴边，记录分类是否真的执行

[FishDetectionQualityGate.kt L96](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/application-core/src/main/java/com/yujian/ai/ai/FishDetectionQualityGate.kt#L96) · [FishRecognitionPipeline.kt L231](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/application-core/src/main/java/com/yujian/ai/ai/FishRecognitionPipeline.kt#L231)

### I05 · 主鱼唯一性与重叠鱼 · 补实现

P0　原动作 拆分　源码 部分覆盖　R1 台账 PASS

**本轮**　先去除同一主体的重复框。用同坐标 M0 支撑、真实交叠及既有归属证据区分框相交与混鱼。只有可证实同一主体干净时才允许分离，混合或归属不明仍禁止。不能按另一框的存在否决整段。

**远端现状**　沿用同次主鱼，已去掉按 0.50 重数全图鱼框的否决。其他框置信度 ≥0.35、有交集且 IoU＜0.85 时仍可禁止独立展示。

**依据或缺口**　分数边界与重框定向通过。仍以矩形交叠代替鱼体像素是否混合，轻微相交也可能拦截。冻结要求中的“确实不可分”需另证。

**原冻结决定**　沿用同一次 primary 与蒙版归属。只有确实重叠混合不可分时限制独立鱼体。禁止全图计数一票否决

**留待统一验证**　0.449/0.450/0.499/0.500，同体重复、框外他鱼、框内叠鱼分别断言

[NaturalCapture.kt L11](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/NaturalCapture.kt#L11) · [FishScanRevealScene.kt L586](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L586)

### I06 · 真实初始蒙版 M0 · 保留

P0　原动作 保留　源码 主体在位　R1 台账 PASS

**本轮**　维持真实 M0 的全部模型门槛。分别保留已知的首拒、其他未达标量和未执行量，空蒙版、推理错误与制图失败分支分开。

**远端现状**　检测置信度 ≥0.45、宽高各 ≥35 px、前景 ≥60 像素、覆盖 18%–85%、长轴跨度 ≥48%、闭环点 ≥20。空蒙版与错误分开。

**依据或缺口**　按要求维持质量下限。已有定向边界验证，尚不能据此给每次真机失败列出全部未达标值。

**原冻结决定**　不下调真实 M0 标准。分别记录首拒和所有不达标项。鱼名有效且终态无轮廓时走 H

**留待统一验证**　0.35–0.45 可有分类无可信轮廓，不能把 WARNING 改成 GOOD

[FishMaskQualityGate.kt L11](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/application-core/src/main/java/com/yujian/ai/ai/subject/FishMaskQualityGate.kt#L11) · [FishScanRevealScene.kt L595](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L595)

### I07 · 断开尾部与连通域归属 · 补记录

P1　原动作 复核　源码 部分覆盖　R1 台账 BLOCKED

**本轮**　保留已有连通域及原片坐标的归属事实，支持对照尾部丢失发生在哪一步。若 UI 只收到筛后主块，明确上游缺数和所需字段，禁止猜拼。

**远端现状**　分割适配器保留最大连通域，避免把另一条鱼拼到主鱼。被手隔开的尾部可能已在这一步丢失。

**依据或缺口**　缺原始多连通域、逐块面积和尾部归属的完整复核记录，未证实可以在同一主鱼上安全找回尾端。

**原冻结决定**　记录连通域、原始像素、原图局部与方向。只在已验证主体上做展示复核，不拼接邻鱼或更换主蒙版

**留待统一验证**　倾斜、尾部断点、相邻衣袖与两鱼交叠对照

[MagicTouchMaskAdapter.kt L55](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/magictouch-runtime/src/main/java/com/yujian/ai/magictouch/runtime/MagicTouchMaskAdapter.kt#L55) · [FlowR2MainLight.kt L98](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FlowR2MainLight.kt#L98)

### I08 · 异步回调与照片归属 · 保留

P0　原动作 保留　源码 主体在位　R1 台账 BLOCKED

**本轮**　复用照片、会话、attempt、版本及视口代次。换图或退出要使旧候选、回调、锁点、回执一起失效，释放前确认无活跃消费者。

**远端现状**　会话、照片版本和回执身份约束结果接收，无轮廓成功路径也有独立校验。

**依据或缺口**　已有错误回执拒绝用例，仍缺同名异图、重试、旋转、退出再迟到的全排列验证。

**原冻结决定**　后台恢复按代次重投影。过期结果永不换图或进入结果，原图只读

**留待统一验证**　同图重试、异图相同文件名、旧请求晚回、旋转、退出各自验证

[RecognitionRevealSessionStore.kt L314](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/reveal/RecognitionRevealSessionStore.kt#L314) · [PhotoRevealReceipt.kt L4](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/reveal/PhotoRevealReceipt.kt#L4)

## 02 画幅、贴边与真实截断

### F01 · 最大安全铺满 · 适配新规

P0　原动作 放宽　源码 主体在位　R1 台账 PASS

**本轮**　只在首张可见图确定构图。若有同源可信保护范围，选择能保住主体的最大合法等比覆盖。证据不足保护整张正向原照，无损无法覆盖时最大等比内接。不得等推理或降低清晰度掩盖变化。

**远端现状**　原固定比例和最小尺寸不再单独决定最终画幅。按窗口、主体保护范围和清晰度试算平移与等比放大，依次试 5%、3%、1%、0 余量。

**依据或缺口**　419×703 等几何例已过。过度放大、裁鱼或侵入运动区仍会保留有框画幅。此项不控制选图后是否二次变焦。

**原冻结决定**　q 只排搜索顺序。优先平移保鱼的等比 cover，再求最大安全放大，最后 FRAME。小图看有效清晰度

**留待统一验证**　同为 3∶4，主体居中可铺满，横跨两侧需保全

[NaturalFraming.kt L15](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/NaturalFraming.kt#L15) · [ScanProjection.kt L79](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/ScanProjection.kt#L79)

### F02 · 真实覆盖与主体保留率 · 补实现

P0　原动作 修正　源码 部分覆盖　R1 台账 PASS

**本轮**　用真实可见窗口、圆角、渐隐、系统栏和保护像素计算覆盖与保留。明示未知，避免用半径为零或 subjectSafe 默认值充当覆盖成功。统一源窗口到所有底图消费者。

**远端现状**　计算投影后四边、受保护矩形及圆角遮挡，不能仅凭 FILL 标记认定鱼体完整。

**依据或缺口**　12 个几何用例通过，但没有逐像素轮廓真值覆盖所有入口。实测 5 张铺满，预标可铺满正例只确认 2 张。

**原冻结决定**　测真实可见几何和主体保留率。首拍、预览、重试用同一变换证明，未知不能默认安全

**留待统一验证**　对比四边空带、鱼体被裁像素和首次换图跳幅

[NaturalFraming.kt L48](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/NaturalFraming.kt#L48) · [FishScanRevealScene.kt L781](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L781)

### F03 · 首张照片与二次构图 · 替换旧规

P0　原动作 拆分　源码 主体在位　R1 台账 BLOCKED

**本轮**　核对 17 文件候选。删除正式路径里检测后重新选框、360 ms 放大、直接换底板和减动瞬跳。预览与高清图继承首帧正逆变换及归一化裁切，真 resize 原子重投影，结果正式接管才允许回位。

**远端现状**　R1 明确允许先显示全图，检测完成后再连续构图一次。当前起止矩形不同时按 360 ms 插值，减动时仍可直接替换。

**依据或缺口**　与旧约定一致，旧版跨入口和 EXIF 端点仍缺验收。与新 P0-02 首帧锁定要求冲突，真机 3/3 有变化。仅去掉动画仍会跳变。

**原冻结决定**　原照先全图，证据就绪后只做一次连续构图。冻结起止矩阵，结果可有不同构图，接管端点一致

**留待统一验证**　EXIF 1–8 含镜像、三入口、短屏大字、水缘、重试

[FishScanRevealScene.kt L781](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L781) · [FishScanRevealScene.kt L796](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L796) · [NaturalFraming.kt L15](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/NaturalFraming.kt#L15)

### F04 · 贴边与渐收鳍尖 · 保留

P1　原动作 放宽　源码 主体在位　R1 台账 PASS

**本轮**　保留四边间距、五截面、渐收及带内质量复核，把网格单位与正向原图比例写明。单个边缘像素不独自证明切断或完整。

**远端现状**　无实切、网格短边 ≥64、长短边比 ≤6。离边 ≥1 格可复核，零间隙仅允许很窄的收束尖端。还需满足渐收及边带像素 ≤2%。

**依据或缺口**　四边镜像等定向验证通过。零间隙还要求连续接触 1–2 格、占比＜10%、向内第 5 个截面至少为首截面 3 倍。

**原冻结决定**　≥1 格间隙且渐收、无实切时可通过复核。0 格看切线与形态。低分辨率另记原图折算

**留待统一验证**　0/1/2 格、63/64、宽高比 6 附近，四边、角点分别测试

[EdgeReview.kt L14](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/EdgeReview.kt#L14) · [EdgeReview.kt L42](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/EdgeReview.kt#L42)

### F05 · 实切与天然贴边分开 · 补实现

P0　原动作 复核　源码 部分覆盖　R1 台账 BLOCKED

**本轮**　保留原始 edgeCut 值，分离真实切断和疑似贴边。利用原图边界、连续平切面、真实端点和渐收支持复核误报，统一传给建层和后续检查。明确实切、无来源或冲突一律不放。

**远端现状**　原图边缘连续前景达到 max(4 格，所在方向跨度的 22%) 即标记 edgeCut。展示复核先要求未被标为实切。

**依据或缺口**　明确实切应保护。当前若长鳍误中该条件，后续渐收复核无法翻案。缺四边、角点和 10%／22%／35% 的成对真值。

**原冻结决定**　保留原始风险值。额外建立可复核的展示判定，沿所有消费者传递。天然鳍尖可复核，平切主干不放

**留待统一验证**　孤点、长鳍贴边、第一列平切、角点双边。覆盖 10/22/35% 两侧

[MaskForeground.kt L112](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/MaskForeground.kt#L112) · [EdgeReview.kt L14](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/EdgeReview.kt#L14) · [FishScanRevealScene.kt L647](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L647)

### F06 · 局部鱼、斜鱼和细长鱼 · 补实现

P0　原动作 拆分　源码 部分覆盖　R1 台账 BLOCKED

**本轮**　区分整张照片、检测框、M0 外接框和主轴方向包络的分母。对斜鱼、细长鱼、疑似局部做主轴和局部中心线复核。仅原图与真实 M0 均证明完整才继续，禁止直接将 PARTIAL 改成 FULL。

**远端现状**　覆盖 ≤3% 判不可用，低于 26% 可判局部，贴边带为 1.2%。全图蒙版下，离边复核成功或细长鱼四边均在带内侧才有机会继续。

**依据或缺口**　已有局部复核路径，未见通用的主轴复算覆盖率后再判。palm、spot 仍在 BODY_PARTIAL 停止，不能据此认定两张均为误拦。

**原冻结决定**　区分照片面积、检测框、掩膜框分母。对细长和斜鱼复算主轴占比，PARTIAL 允许进入复核，空或错误蒙版禁用

**留待统一验证**　同鱼旋转 45°、覆盖 3/26% 附近，记录独立展示和局部展示

[FishBodyIntegrity.kt L37](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/realm/FishBodyIntegrity.kt#L37) · [FishBodyIntegrity.kt L52](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/realm/FishBodyIntegrity.kt#L52) · [FishScanRevealScene.kt L647](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L647)

### F07 · 裁剪区域回到原图 · 补实现

P0　原动作 保留　源码 部分覆盖　R1 台账 BLOCKED

**本轮**　按真实方向和 ROI 映射回原图，判明是裁片边还是原片边。仅本次已有数据能无损复原时纠正映射。缺失的真实像素不得补造或靠再次启动模型掩盖。

**远端现状**　制图要求全图坐标，非全图 ROI 受到保护。资源失败、无可靠轮廓和有效局部显示有不同出口。

**依据或缺口**　未见这一拒绝路径中完成反投影后重新分割并验证身份的通用流程。缺原图留边而裁片贴边的对照，不能一律算局部成功。

**原冻结决定**　先按真实变换还原全图。无法证明一致不建独立层，局部可信才保留 D/F，否则按实际故障处理

**留待统一验证**　裁剪框贴边而原照留白、EXIF 后左右互换、摘要不符

[FishScanRenderAssets.kt L88](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRenderAssets.kt#L88) · [FishScanRevealScene.kt L595](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L595)

## 03 恢复、去手与可用范围

### R01 · 原鱼安全与修补失败分离 · 补实现

P0　原动作 拆分　源码 部分覆盖　R1 台账 BLOCKED

**本轮**　分别计算原样独立资格、可编辑性、修后安全和真实局部资格。对未修改或完整回滚的干净 M0 独立复核头身尾连续支撑、真实断带、接触和边缘。编辑失败不等于原样失败。已去污区不得被原样回退重新带入。

**远端现状**　已区分自然外形、局部轮廓和修补结果。独立展示仍需通过完整性和缺口安全检查，未解决缺口会影响最终判断。

**依据或缺口**　缺修补失败后独立重评未修改 M0 的通用出口。held、wide 躯干通过、接触残余为 0，仍有 3／2 个未决项并报 BODY_UNSAFE。应先验证原鱼，不能直接放行。

**原冻结决定**　先单独评估原鱼、局部轮廓、修补候选、修补后安全。未补或补败可回退原鱼重评

**留待统一验证**　完整无需补、单块修补失败、原鱼安全依然可游

[RepairReview.kt L68](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RepairReview.kt#L68) · [UnderwaterFinish.kt L122](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/UnderwaterFinish.kt#L122) · [UnderwaterFinish.kt L190](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/UnderwaterFinish.kt#L190) · [RealmMaster.kt L917](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmMaster.kt#L917)

### R02 · 未知区域和补纹预算 · 保留

P1　原动作 放宽　源码 主体在位　R1 台账 PASS

**本轮**　维持去重并集与 20%／12%、强化 25%／15% 同分母复审。编辑超限只回滚相关候选，再评原样。严禁用预算代替结构与污染审查。

**远端现状**　保留旧档 15%／8%。展示复核用 20%／12%，强化复核最高 25%／15%，按去重并集计量，生成和复审均有限制。

**依据或缺口**　临界及超限定向测试通过。扩大可尝试面积不会跳过接触残余、主干、头尾或真实供体检查。

**原冻结决定**　展示层按并集试行未知 20%、纹理 12%，强化复核最高 25% 与 15%。同步改生成与复审，记录前后

**留待统一验证**　各预算刚好和超 1 像素，先去重再判断，超限分块回滚

[BodyRepair.kt L103](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/BodyRepair.kt#L103) · [RepairReview.kt L119](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RepairReview.kt#L119) · [UnderwaterFinish.kt L151](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/UnderwaterFinish.kt#L151)

### R03 · 手、竿与正常鱼鳍的区分 · 补实现

P0　原动作 复核　源码 部分覆盖　R1 台账 BLOCKED

**本轮**　将单个远端色差、孤立近肤点与连片接触拆开。用局部多列支撑、外部连通、两侧轮廓、原图同位证据和已知污染共同复核。真实手竿衣物、无法确认的结构缺口继续拒绝。

**远端现状**　清理后检查残余，受 12%／15% 预算和结构审查约束。tight 记录 CONTACT_REMAINS，残余计数为 4402。

**依据或缺口**　保留了真实接触拒绝，尚缺正常鳍条与可疑接触的成对误杀验证，不能判定 4402 中有多少属于误判。

**原冻结决定**　仅可疑残余二次判别，真手、鱼竿、袖口不随鱼。清理扫描量 12%–15% 与纹理并集核算

**留待统一验证**　指尖、腹部、手背、正常鳍条、鱼竿、深窄缺口、边缘抗锯齿

[UnderwaterFinish.kt L151](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/UnderwaterFinish.kt#L151) · [UnderwaterFinish.kt L190](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/UnderwaterFinish.kt#L190) · [FinEvidence.kt L215](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FinEvidence.kt#L215)

### R04 · 原位恢复和同鱼供体 · 保留

P1　原动作 放宽　源码 主体在位　R1 台账 BLOCKED

**本轮**　保留可证同位置像素优先与局部同侧供体。8% 和 3 倍身厚是上限，供体穿越头尾、重叠或接缝不合格则换供体、局部回滚。

**远端现状**　在满足条件时，同位置原像素恢复上限由 3% 试至 8%，局部供体搜索由 2 倍身厚扩到 3 倍，仍限制跨结构取样并可回滚。

**依据或缺口**　实现已见。缺强化档真实输入、强反差、异鱼及供体相交的完整对照，尚不能证明修补成功率提高。

**原冻结决定**　先试原图同位置确属鱼的像素至 8%，供体搜索可至 3 倍身厚。先局部换供体再缩缝回退

**留待统一验证**　供体与目标相交、跨头尾、光照强反差、其他鱼不能作供体

[BodyRepair.kt L295](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/BodyRepair.kt#L295) · [BodyRepair.kt L366](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/BodyRepair.kt#L366) · [RepairReview.kt L60](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RepairReview.kt#L60)

### R05 · 关键结构保护 · 保留

P0　原动作 保留　源码 主体在位　R1 台账 BLOCKED

**本轮**　坚持不生成真实缺失结构，保留眼鳃、主干、头尾和污染检查。天然凹口与贯穿性缺损分开记录，不能按单项深度直接放行。

**远端现状**　保留躯干、头尾和真实组织检查，风险过大则停止或回滚。深窄缺口不能凭预算扩容自动补出眼、鳃或主干。

**依据或缺口**　保留原则已在。缺 80% 深窄缺口与真切断的同鱼对照、真实去手成功及重开一致性证据。

**原冻结决定**　不补造眼、鳃、头尾、贯穿主干。疑似深窄至 80% 只作原图复核，不能绕过结构保护

**留待统一验证**　大片缺躯干仅原照，凹鳍与切断成对，独立图与保存重开一致

[BodyProfile.kt L118](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/BodyProfile.kt#L118) · [RepairReview.kt L60](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RepairReview.kt#L60) · [UnderwaterFinish.kt L122](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/UnderwaterFinish.kt#L122)

### R06 · 工作图、原图和内存 · 补实现

P1　原动作 修正　源码 部分覆盖　R1 台账 BLOCKED

**本轮**　在原工作图预算内复用缓冲并限制临时副本，必要时分块。随网格尺度复算像素阈值，资源失败保留独立原因，不得伪装成 BODY_UNSAFE。不要扩大内存上限。

**远端现状**　工作网格 38 万像素，带边界 60 万，源端点上限 800 万。距离场 640 失败后可降至 384 重试。

**依据或缺口**　已有容量保护和局部降级，不能证明所有处理均按块执行或缩放后所有阈值已复算。缺高像素小鱼、低内存和峰值数据。

**原冻结决定**　仅为工作图和端点限制。保留内存保护，缩中间纹理、按块取样、减少临时副本。改变分辨率后复算阈值

**留待统一验证**　高像素原照小鱼、大裁片、工作图上下限与内存不足，不篡改原图

[FishWorkGrid.kt L74](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishWorkGrid.kt#L74) · [FishScanRevealScene.kt L1384](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L1384)

### R07 · 保存与重开的一致性 · 保留

P0　原动作 保留　源码 主体在位　R1 台账 BLOCKED

**本轮**　保证识鱼交出的派生图和姿态绑定同一版本。复核最终端点的轮廓、清理区和归属，禁止写原片或改详情、存储契约。

**远端现状**　保留原照及派生鱼境关联。游客 gui 样本经编辑、保存、强停重开完成了定向回读。

**依据或缺口**　主要证据来自一个样本。缺修补鱼的轮廓、转正、去手、历史记录和完整背面的逐项核对。

**原冻结决定**　修补、去手和边缘效果在最终端点再次检查。保存绑定原照版本与派生版本，重开不能重算另一条鱼

**留待统一验证**　保存前后对比轮廓、旋转、同一鱼境，旧记录仍能读

[FishRealmPersistence.kt L71](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/realm/FishRealmPersistence.kt#L71) · [FishScanRevealScene.kt L1115](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L1115)

## 04 方向、转正与自然游动

### S01 · 细长、短胖和小鱼的姿态复核 · 保留

P1　原动作 放宽　源码 主体在位　R1 台账 BLOCKED

**本轮**　保留严格档和 96／20／1.5–9／0.40 复核档。检查前置早退，能用真实主轴或局部支撑消除的栅格假断裂需先复核。真实断裂仍拒绝。不得上采样制造证据。

**远端现状**　严格档后允许复核。投影长度 140→96、厚度 32→20、长厚比 2–6→1.5–9、主轴明显度 0.55→0.40。前置面积 2240→960，初筛长度 100→68。

**依据或缺口**　躯干不连续、过窄或断裂、尾向冲突、明显弯曲仍提前返回。缺多类真鱼成对样本，且未通过独立展示时不会因这组降限直接获得游动。

**原冻结决定**　增设原始有效样本长≥96、厚≥20、比 1.5–9、明显度≥0.40 的复核通道。一起处理早退，不用插值造信息

**留待统一验证**　短胖鲫、细长鱼、斜鱼、弯身、小图成对测试

[SwimEvidence.kt L16](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/SwimEvidence.kt#L16) · [SwimEvidence.kt L64](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/SwimEvidence.kt#L64) · [SwimEvidence.kt L100](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/SwimEvidence.kt#L100) · [SwimEvidence.kt L149](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/SwimEvidence.kt#L149)

### S02 · 头厚、尾柄和扇尾复核 · 保留

P1　原动作 放宽　源码 主体在位　R1 台账 BLOCKED

**本轮**　维持多截面中位数和有眼、无眼的分档，方向从同次审查结果消费。避免后续调用严格版覆盖已获证的复核结果。

**远端现状**　改用多截面中位数。头部采 8%–22%，头厚至少 55%，头柄比至少 1.25。尾柄上限无眼 60%、有眼 65%，扇尾比下限无眼 1.20、有眼 1.10，严格档为 1.35。

**依据或缺口**　放宽代码存在。左右头向、收鳍、窄尾和遮挡还缺人工真值，无法给出错向率。

**原冻结决定**　多站中位数，头采 8%–22%，头厚 55%、头柄比 1.25、尾柄 60% 特例 65%、尾鳍比 1.10–1.35 作辅助

**留待统一验证**　扇尾、窄尾、收鳍、鱼嘴朝左或右、尾柄遮挡掉一项不能反向

[SwimEvidence.kt L218](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/SwimEvidence.kt#L218) · [SwimEvidence.kt L233](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/SwimEvidence.kt#L233)

### S03 · 缺眼和方向冲突 · 保留

P0　原动作 拆分　源码 主体在位　R1 台账 BLOCKED

**本轮**　独立输出头向、背腹、真实尾点及冲突。无眼可由可靠形体与尾端互证，证据矛盾不得反猜、翻镜或固定朝向。

**远端现状**　无眼时可由唯一端部形状加反侧真实扇尾互证。两端同样像头、尾与形状矛盾或强证据冲突仍会拒绝。

**依据或缺口**　缺眼有替代证据路径。反光、假眼斑、双端候选及真实误向率缺成组验证。

**原冻结决定**　缺眼允许多项独立证据互证。强冲突只限相关转向或游动，不能强猜。头向、背腹、真实尾尖分别出结果

**留待统一验证**　暗眼、反光、假眼斑、双眼候选、反向手指、无眼可靠尾

[SwimEvidence.kt L245](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/SwimEvidence.kt#L245) · [FlowR2MainLight.kt L98](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FlowR2MainLight.kt#L98)

### S04 · 保持原姿轻摆 C · 保留

P0　原动作 拆分　源码 主体在位　R1 台账 BLOCKED

**本轮**　可靠原姿与局部躯干可达 C，保留渐入，摆幅上限 min(14W/694, 0.04L, 0.9×安全余量)。无可信轴禁止整鱼位移，不以 C 抵扣全游。

**远端现状**　先要求独立鱼体可信、有有效头向。缺可用转向或压缩后仍无空间时尝试 originalPose，保留原姿轻摆，不能随意翻转。

**依据或缺口**　受控 C 可用，自然 C 为 0 次。预标可轻摆正例也是 0 张，不能算作 0% 成功。

**原冻结决定**　不自动翻面，原姿已有可信头向和局部躯干时试 C。无可信轴不整鱼位移，可保留真实尾光

**留待统一验证**　背腹冲突与无证据分开，禁止强制鱼头朝同一侧

[RealmMaster.kt L203](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmMaster.kt#L203) · [Swim.kt L194](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/Swim.kt#L194)

### S05 · 短程游动和路径搜索 · 补实现

P0　原动作 放宽　源码 部分覆盖　R1 台账 BLOCKED

**本轮**　把初始收身、出发位置、左中右航线、转向、体长、行程和摆幅分开求解。先在可见区内从原位连续收身入场，再选择完整安全路径，最后试 35%／25% 短程。可见性不足须单列。

**远端现状**　同一选定路线试 100%、80%、60%、48%、35%、25% 行程。鱼体缩放系数最低 48%，行程基准为屏宽 5.5%–22%，最后一档最低可到 1.375%。

**依据或缺口**　已加两个短程档。当前是离散缩放，未见穷举替代安全航线及连续求解，缺因短程新增游动的普通正例。极短位移还需看真机是否可辨。

**原冻结决定**　连续缩到能容纳转向外接范围，先试不同安全航线，再独立试 35%/25% 短程。锁定实际可达路径

**留待统一验证**　鱼体大于屏宽、靠边、窄屏、中心挡快门，缩放无突跳

[Swim.kt L215](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/Swim.kt#L215) · [Swim.kt L226](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/Swim.kt#L226) · [RealmMaster.kt L214](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmMaster.kt#L214)

### S06 · 鱼体安全区和装饰余量 · 保留

P0　原动作 拆分　源码 主体在位　R1 台账 BLOCKED

**本轮**　先缩边饰和阴影并同步改实际绘制，再缩行程，校验整个外包范围和双三角网格。只把检查余量改成 0 而仍画原阴影不成立。

**远端现状**　主网格横向限制为屏宽 1%–99%，纵向受顶部与按钮区限制。空间不足时取消装饰外扩再试，仍失败才试原姿。

**依据或缺口**　保护逻辑存在，仍需分别验证仅阴影越界、鱼体越界和不同长宽比。

**原冻结决定**　先减装饰外扩，左右安全余量试至 1%，不越安全区。主网格越界和翻折仍硬拒

**留待统一验证**　仅阴影越界时鱼继续游，主鱼越界先缩再短再 C

[Swim.kt L97](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/Swim.kt#L97) · [RealmMaster.kt L219](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmMaster.kt#L219)

### S07 · 真实角度和转向速度 · 保留

P0　原动作 保留　源码 主体在位　R1 台账 BLOCKED

**本轮**　使用连续最短角差和实际角度调时。每 10 ms 及实绘姿态限制转向，巡游段沿头向前移，禁止倒游、横向镜像或用瞬时翻转修正。

**远端现状**　按转角延长转身时间，预演逐 10 ms 检查角差，限值 0.0371 弧度。已有 640、1291 逻辑毫秒用例。

**依据或缺口**　缺真实左右转向轨迹、跨正负 π、长帧下逐点角速度与网格真值，无法据此保证所有鱼都不倒游。

**原冻结决定**　按实际角度延长，采用现有缓动和实时时间复验。不可倒游、折网、颠倒或机械瞬转

**留待统一验证**　0/90/120/150/180° 加卡顿，跨 ±π 取最短连续角差

[Swim.kt L130](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/Swim.kt#L130) · [Swim.kt L236](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/Swim.kt#L236)

### S08 · 运行中失稳后的逐级恢复 · 补实现

P0　原动作 修正　源码 未见专项闭环　R1 台账 BLOCKED

**本轮**　在同一运动进度上实现坏帧局部减幅重算、短时恢复续接、持续失败稳定转 C 或安全静态。尾点、材质、阴影和星光同姿态。记录安全姿态复用时长，禁止冻结仍报有效游动或重复起游。

**远端现状**　能够保留上一安全姿态，若没有安全姿态可拒绝运动。现有保护可减少坏帧。

**依据或缺口**　未见持续失稳后按要求依次减幅、续接、稳定转入轻摆或静态的完整控制逻辑，也未注入运行中网格失效。

**原冻结决定**　仅局部降幅，短时恢复后续接，不重复起游。连续不可恢复稳定回 C 或静态，保留光源

**留待统一验证**　故障前后位置/速度/网格残差，防止嵌套变换造成一帧倒退

[RealmMaster.kt L336](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmMaster.kt#L336) · [RealmMaster.kt L345](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmMaster.kt#L345) · [Swim.kt L97](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/Swim.kt#L97)

### S09 · 游动与尾端光源解耦 · 保留

P0　原动作 拆分　源码 主体在位　R1 台账 BLOCKED

**本轮**　动作与光源独立。可游无尾点走 E。C 加中心、局部 F 与独立 F 分账，不凭光源缺失否决整条真实安全鱼。

**远端现状**　无可用尾点时，合格游鱼可走 E，以轮廓外接框中心聚光。轻摆加中心、原照局部聚光与独立静鱼分别记录。

**依据或缺口**　已有自然 E 和原照局部聚光。自然轻摆加中心尚缺，原照上的光移动不能计为主鱼在游。

**原冻结决定**　明确真实尾点来源，不把补全纹理当尾尖。可游且无尾点用 E。局部轻摆无尾点单列组合

**留待统一验证**　C 动作加 BBOX 光源、D 原照加 BBOX，不能误报标准 C 或 A

[FlowR2MainLight.kt L27](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FlowR2MainLight.kt#L27) · [RealmMaster.kt L203](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmMaster.kt#L203) · [FlowR2MainLight.kt L98](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FlowR2MainLight.kt#L98)

### S10 · 背面、入境和识鱼分开 · 保留

P1　原动作 保留　源码 主体在位　R1 台账 BLOCKED

**本轮**　识鱼揭晓资格与背面可用性、保存和入境分离。不得改写放鱼系统或以其他页面动作抵扣缺失。

**远端现状**　独立展示、结果背面及放鱼入境分别判断。原照路线不凭鱼名生成独立鱼，保留原有鱼境和保存路径。

**依据或缺口**　缺 B、独立 F 的自然样本，未完整执行反翻、再召回与放鱼。放鱼页游动不能替代识鱼页证据。

**原冻结决定**　保留 B/F 安全背面，D/H 不伪造独立鱼，按新状态回验反翻与召回，不重写入境系统

**留待统一验证**　保存重开，翻面中反向，再次召回，不能拿放鱼游动抵识鱼游动

[PondSession.kt L40](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/PondSession.kt#L40) · [RealmMaster.kt L203](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmMaster.kt#L203) · [FishRealmPersistence.kt L71](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/realm/FishRealmPersistence.kt#L71)

## 05 水光、随游与引光

### L01 · 轮廓、水波和鱼境故障隔离 · 补实现

P0　原动作 拆分　源码 部分覆盖　R1 台账 BLOCKED

**本轮**　主体几何、距离场、局部波、星光、背面分别返回就绪、失败或不可用。某一项失败只取消依赖它的绘制，保留真实局部和完整揭晓的其余阶段。

**远端现状**　距离场 640 失败后再试 384。资源失败与真无轮廓分开，避免把渲染错误报为 H。

**依据或缺口**　部分资源失败仍可直接结束或仅扫描。未证明距离场、背面任一缺失时，可信局部轮廓都能独立起波。

**原冻结决定**　分离主体几何、水波、星光与可选鱼境。PENDING、TAIL、BBOX、NONE 各有终态，故障独立标记

**留待统一验证**　去掉背面或模拟距离场失败，可信局部轮廓仍能起波，不能静默报 H

[FishScanRevealScene.kt L1369](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L1369) · [FishScanRevealScene.kt L863](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L863) · [FlowR2MainLight.kt L27](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FlowR2MainLight.kt#L27)

### L02 · 静鱼回弹与原照局部星光 · 保留

P0　原动作 拆分　源码 主体在位　R1 台账 BLOCKED

**本轮**　复核 2300、3022、4170 附近的图层所有权，原照与手保持原位。真鱼与局部星群各只绘一次，B 静态仍可回弹。

**远端现状**　绘制层为独立鱼和原照局部分开处理，原照有局部星光与引导，静止鱼也可有视觉响应。

**依据或缺口**　普通入口缺 B 实例及 2300、3022、4170 附近的完整遮挡、透明度和回落证据。

**原冻结决定**　D/F 原照局部效果独立渲染，B 静止仍回弹和星动。起波不依赖可游或放大倍数

**留待统一验证**　B 对照 A，D 保持手与背景原位，检查 2300 后进度、3022 峰值和回落

[FishScanRevealOverlay.kt L287](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealOverlay.kt#L287) · [FishScanRevealOverlay.kt L354](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealOverlay.kt#L354) · [FishScanRevealOverlay.kt L438](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealOverlay.kt#L438)

### L03 · 两侧星光真实收束 · 补实现

P0　原动作 修正　源码 部分覆盖　R1 台账 BLOCKED

**本轮**　为原照和独立层共用同一收束定义，记录星点实际可见与距目标变化。无轴沿可信弧线，资源不足保留最小双侧星光，不造尾点。

**远端现状**　保留双侧星光、无轴弧线和锁点绘制，受控环境可检查路径。

**依据或缺口**　缺原照中逐颗实际可见、距离逐帧缩短的回执。绘制调用或星星数量不能证明收束可见。

**原冻结决定**　保留双侧主星，沿用无轴弧线。实际收束需多帧证明，补原照可见光回执

**留待统一验证**　静鱼无轴、极瘦轮廓、弱对比背景，收束距离要实际变小

[TailStars.kt L120](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/TailStars.kt#L120) · [RealmMaster.kt L239](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmMaster.kt#L239) · [FishScanRevealOverlay.kt L354](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealOverlay.kt#L354)

### L04 · 变形后轮廓的聚光中心 · 保留

P0　原动作 拆分　源码 主体在位　R1 台账 PASS

**本轮**　保留逐点投影后的可见轮廓外接框中心。投影失效走明确降级，不能换成检测框或纹理中心。

**远端现状**　先投影每个轮廓点，再取外接框中心。不完整或非法投影拒绝计算，避免套用检测框中心。

**依据或缺口**　受控复算最大误差 0.000020 px。该值只证明几何计算精度，无法代替端到端可见性。

**原冻结决定**　复用 center，核对可见轮廓、投影点完整性及变形后边界。不得换成检测框或质心

**留待统一验证**　E 运动、F 静止、原照 F、C 加中心均用偏心样本

[FlowR2MainLight.kt L33](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FlowR2MainLight.kt#L33) · [FlowR2MainLight.kt L42](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FlowR2MainLight.kt#L42)

### L05 · 失跟与一次锁点 · 保留

P0　原动作 修正　源码 主体在位　R1 台账 PASS

**本轮**　5048 锁点只取一次。锁前失跟按可信证据缓和转中心，锁后保留光束起点、曲线、相位与目标。换图取消。

**远端现状**　在 5048 逻辑毫秒锁点，锁前可从尾点平滑转中心，锁后保持既定轨迹，按视口重投。

**依据或缺口**　5047／5048／5049 的受控丢点测试通过。普通入口尚未出现自然 G，锁点附近的重建竞态另见 N02。

**原冻结决定**　有限缓和瞬时丢点，真实丢尾保持既有平滑转中心。精确锁后不再索要鱼尾，曲线跨视口保持一次

**留待统一验证**　5032→5066 跨锁、锁后失跟、旋转、重组、退出换图，抵达一次

[FlowR2MainLight.kt L53](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FlowR2MainLight.kt#L53) · [FlowR2MainLight.kt L74](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FlowR2MainLight.kt#L74)

### L06 · 无轮廓 H 的光轨边界 · 保留

P0　原动作 修正　源码 主体在位　R1 台账 PASS

**本轮**　仅真无轮廓且业务满足时启用 H。FRAME 外框、FILL 无框，两者自行蓄光。检测框不得充当轮廓。

**远端现状**　高置信且确认无可靠轮廓时可走 H。有框仅沿照片外缘，无框铺满不画外框，两者都有蓄光逻辑。

**依据或缺口**　40 组边界像素定向检查通过，5450 时框外差分归零。真实 H 能否完整导航另看 J04、N04。

**原冻结决定**　仅有效分类并确认无可靠轮廓时 H，FRAME 只沿照片外缘，FILL 不画框。两者均自行蓄光

**留待统一验证**　检测框存在也不能聚心，0/1720/4810/5450 检查外框与内图分区

[FlowR2MainLight.kt L79](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FlowR2MainLight.kt#L79) · [FlowR2MainEdgeTest.kt L10](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/androidTest/java/com/yujian/ai/ui/recognition/v3/FlowR2MainEdgeTest.kt#L10)

### L07 · 五种鱼境与历史兼容 · 保留

P1　原动作 保留　源码 主体在位　R1 台账 PASS

**本轮**　新版普通池维持五境，重建、后台与同次重试不随意换场，历史资源仍能解码。

**远端现状**　普通新版取当前五境，其余历史资源保留解码与回读入口。

**依据或缺口**　受控池已核对。自然入口每一境的亮度、星光对比和恢复一致性不在本项通过范围。

**原冻结决定**　正常新识别只回归五境，核实构建开关与配对选择，不删除旧记录解码

**留待统一验证**　五境分别核对明暗及星光、水缘对比，后台和重试不乱换

[RealmPairs.kt L66](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/realm/RealmPairs.kt#L66) · [RealmPairs.kt L78](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/realm/RealmPairs.kt#L78) · [FishRealmRuntime.kt L163](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/realm/FishRealmRuntime.kt#L163)

## 06 揭晓和真实结果交接

### J01 · 高置信保留完整揭晓 · 补实现

P0　原动作 拆分　源码 部分覆盖　R1 台账 BLOCKED

**本轮**　拆开可选图层和必要揭晓，逐个处理 scanOnly、onFinished 和异常早退。只有业务失败或不可恢复必要资源失败才能单列结束，避免某层失败吞掉后续动作。

**远端现状**　前景动作、局部效果和背面分开，真无轮廓可走专用 H。有效识别不必有独立鱼才允许结果接管。

**依据或缺口**　部分资产准备失败仍会提前结束或只扫描。缺故障注入，无法确认每次高置信均完成蓄光、双鱼、凝字及掠光。

**原冻结决定**　仅取消不安全效果。正常高置信成功独立完成蓄光、解体、双鱼、凝字、掠光与接管

**留待统一验证**　B/C/F/G/H 普通入口重点检查。素材缺失先重建，不能拿短路当通过

[FishScanRevealScene.kt L595](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L595) · [FishScanRevealScene.kt L736](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L736) · [FishScanRevealScene.kt L863](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L863)

### J02 · 真实鱼名和快门并行准备 · 补实现

P0　原动作 修正　源码 部分覆盖　R1 台账 BLOCKED

**本轮**　按真实依赖并行取得唯一鱼名墨迹与快门素材，把非必要资源移出启动等待。所有权移交前后同字图，不填固定鱼名。

**远端现状**　分类就绪后可以提前准备字图，减少与快门串行等待。部分资源仍以共同就绪为启动条件。

**依据或缺口**　缺冷缓存、字体首次加载和晚到资源的单变量对照，尚未证明所有无关前置依赖已移出。

**原冻结决定**　核心字图与快门资源并行预量，移除不参与当前绘制的前置依赖。锁定唯一真实鱼名

**留待统一验证**　冷缓存、长名称、字体首用、晚到素材。无占位鱼名闪过

[FishScanRevealScene.kt L486](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L486) · [FishScanRevealScene.kt L686](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L686)

### J03 · 青鱼、金鱼和凝字掠光 · 保留

P0　原动作 保留　源码 主体在位　R1 台账 BLOCKED

**本轮**　保留蓄光、解体、青金小鱼、凝字、掠光各自时序与绘制层。计数与屏幕可见证据分开，双鱼效果不能记成主鱼游动。

**远端现状**　双鱼、文字和原有水纹在绘制时间轴各有动作，保留关键时刻。

**依据或缺口**　现有录像不能逐项证明首、中、末三帧都可见，尤其是透明、被遮挡或长帧跳过的情况。

**原冻结决定**　保留原轨迹和水纹，独立量青鱼、金鱼和主鱼。字内掠光不压字，不重复播

**留待统一验证**　5940、6040、6121、6290、6850 及前后多帧，遮挡或透明不能计数

[FishLeapR1.kt L73](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishLeapR1.kt#L73) · [FishScanRevealOverlay.kt L438](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealOverlay.kt#L438)

### J04 · 真无轮廓的成功回执 · 保留

P0　原动作 修正　源码 主体在位　R1 台账 BLOCKED

**本轮**　保留 H 独立凭据、真实业务终态与普通 M0 校验。旧会话、空鱼名、错误摘要、资产错误不得通过 H 进入结果。

**远端现状**　H 有独立类型凭据，核对真实分类、任务和无轮廓原因。常规路径继续验证真实蒙版身份。

**依据或缺口**　负向用例有覆盖，但尚无普通入口自然 H 完成全链路的样本。

**原冻结决定**　增加受类型约束的无轮廓成功回执，校验真实分类与终态原因。其余路径不弱化 M0 校验

**留待统一验证**　H 真无轮廓可交权，伪摘要、空种名、旧会话、错误版本必须拒绝

[PhotoRevealReceipt.kt L4](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/reveal/PhotoRevealReceipt.kt#L4) · [FishScanRevealScene.kt L1094](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L1094)

### J05 · 结果交接时照片和鱼名对齐 · 补实现

P0　原动作 修正　源码 部分覆盖　R1 台账 BLOCKED

**本轮**　复用结果端现有目标矩阵、墨迹、坐标系、基线和字段避让，统一交接所有权。识鱼端解决重复绘制与跳变，若必须改结果或宿主，明确列给 Main。

**远端现状**　识别末帧与结果首帧共用回位终点。rod 第 404 帧、spot 第 389 帧的双纹理现象已有修正和量化。

**依据或缺口**　还缺 2 字、3 字、最长合法名、窄屏大字的基线与字段重叠验证。照片对齐不能代替文字、水缘和所有权验收。

**原冻结决定**　用同一墨迹资产、真实窗口坐标、基线和字段避让矩形。交接期间一个所有者

**留待统一验证**　2/3/最长鱼名，窄屏大字，位置和基线变化≤1dp，文字像素交叠为零

[NaturalFraming.kt L9](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/NaturalFraming.kt#L9) · [FlowR2MainHandoff.kt L8](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FlowR2MainHandoff.kt#L8) · [FishScanRevealOverlay.kt L438](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealOverlay.kt#L438)

### J06 · 结果首帧确认后交权 · 保留

P0　原动作 修正　源码 主体在位　R1 台账 BLOCKED

**本轮**　同一 owner、epoch、宽高和可见回执一次交权。1500 ms 是保护上限，超时不伪造 ACK。未接管前保留可见底图。

**远端现状**　同一任务、宽高和代次匹配才接收回执。保护窗口 1500 ms，覆盖 1499／1500／1501 与同宽换高。发布到确认最大值 586→443 ms。

**依据或缺口**　窗口边界有定向证据，缺切后台、换尺寸和释放前后逐帧无空白、无双焦点的完整组合。

**原冻结决定**　保留保护与未确认状态，按同一身份的可见结果首帧交权一次，释放前有可见底图

**留待统一验证**　首帧晚 1499/1500/1501ms，换尺寸、回后台，拒绝旧 ACK，无白帧或双焦点

[FlowTransfer.kt L62](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FlowTransfer.kt#L62) · [FishScanRevealScene.kt L1025](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L1025) · [NaturalCapture.kt L23](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/NaturalCapture.kt#L23)

### J07 · 一次导航与业务例外 · 补实现

P0　原动作 保留　源码 部分覆盖　R1 台账 BLOCKED

**本轮**　在识鱼端统一成功、取消、错误、减动及重试终态，去除重复回调。H 主动完成与旧重试差异涉及宿主时只输出最小联改项。

**远端现状**　主动完成路径支持 H，旧重试入口仍要求鱼体凭据。低置信、无鱼和部分失败保留原分支。

**依据或缺口**　旧重试与新主动完成的资格尚未完全统一。重复回调、退回再入、取消、减动及定位弹窗未逐一验证。

**原冻结决定**　正常路径只允许一次导航。业务失败、用户取消、减动及不可恢复故障分开记录，定位与网络不抢占

**留待统一验证**　同一结果两次回调，点保存前交互，回退再入，位置弹窗不抢先

[YujianApp.kt L1480](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/app/src/main/java/com/yujian/ai/YujianApp.kt#L1480) · [YujianApp.kt L2763](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/app/src/main/java/com/yujian/ai/YujianApp.kt#L2763) · [PhotoRevealReceipt.kt L4](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/reveal/PhotoRevealReceipt.kt#L4) · [FishScanRevealScene.kt L1094](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L1094)

## 07 等待、跳帧、性能与证据

### T01 · 点选到首图的真实耗时 · 补记录

P0　原动作 修正　源码 部分覆盖　R1 台账 BLOCKED

**本轮**　保持原首绘 T0。分列可获得的导入、正向化、首图、分类、分割、准备、主轨、发布、确认时间。缺入口时间留空，不把 T0 反填成点击。

**远端现状**　首图绘制回执决定 T0。超时 3000 ms 后有限刷新，持续失败有出口。T0 之前仍包含取图、解码与显示等待。

**依据或缺口**　已有录像对时，部分旧样本无完整 T0。仅用演出时钟无法拆分点击、相册返回和首图等待。

**原冻结决定**　从拍照触发或相册返回另记真实耗时。照片显示、必要准备并行，首帧异常可取消和有限恢复

**留待统一验证**　冷启动、超大照片、长 EXIF、失败重试。等待开始与第一张可见原照分别取证

[FishScanRevealScene.kt L368](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L368) · [IdentifyScreen.kt L1404](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/app/src/main/java/com/yujian/ai/ui/screens/IdentifyScreen.kt#L1404)

### T02 · 分类和分割的独立终态 · 保留

P0　原动作 拆分　源码 主体在位　R1 台账 PASS

**本轮**　保留同任务分类与分割的独立截止事实。有效分类不能被迟到分割覆盖，超时结果不得复活。

**远端现状**　共享 60 秒模型截止。按时有效分类先保存，后到的分割独立核验，不把迟到推理改为成功，也不倒扣演出。

**依据或缺口**　59900、60100 ms 的边界函数有定向验证。缺真实慢模型跨截止回调的整机验证。

**原冻结决定**　同一任务先保存按时有效的分类事实，分割终态单独结算。超时后不采信迟到预测，S 不倒扣

**留待统一验证**　分类 59.9s、分割 60.1s 与反例。模型超时、无鱼、中低置信、用户取消分开

[RecognitionAttemptDeadline.kt L9](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/application-core/src/main/java/com/yujian/ai/ai/RecognitionAttemptDeadline.kt#L9) · [FishScanRevealScene.kt L484](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L484) · [NaturalCapture.kt L25](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/NaturalCapture.kt#L25)

### T03 · 候选图层的采用窗口 · 保留

P1　原动作 放宽　源码 主体在位　R1 台账 PASS

**本轮**　候选在 S 前一次采用，锁后不换。区分请求、准备、暂存、采用、过期和实际画出。禁止新增 1200 ms 统一否决。

**远端现状**　LayerWindow 拒绝无效、重复或已关窗的候选，移除单凭等待时长否决。开演前可用，锁后不换。

**依据或缺口**　1199、1200、1201、1601、3500、5000 ms 边界已定向验证。仍需区分就绪、被采用和实际画出。

**原冻结决定**　消除仍生效的按耗时拒绝。已锁画面不迟换。有效等待可延长，失效结果释放

**留待统一验证**　1199、1200、1201、1601、3500、5000ms 同一鱼比较资格

[V131.kt L40](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/V131.kt#L40) · [V131.kt L52](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/V131.kt#L52)

### T04 · 准备预算与停止等待 · 保留

P0　原动作 拆分　源码 主体在位　R1 台账 BLOCKED

**本轮**　等待预算按同一 attempt 的前台时钟计算，重建继承剩余额度，可选素材不得无限拖延，首个实际动作衔接等待。

**远端现状**　启动使用同一前台时间预算，FlowLaunch.remaining 的上限为 30 秒。局部等待另有保护。

**依据或缺口**　尚未完整注入回调丢失、缺背面、资源准备不返回和视口连续重建。

**原冻结决定**　保留各保护的职责，按实际依赖设置终态、取消和进度监护，重建不能刷新总保护。首个可见动作接替等待

**留待统一验证**　无尾点、无背面不能卡住，丢回调可退出，异步任务重建不无限续期

[FlowClock.kt L76](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FlowClock.kt#L76) · [FishScanRevealScene.kt L526](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L526) · [FishScanRevealScene.kt L672](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L672)

### T05 · 等待、外框前导与正片衔接 · 保留

P1　原动作 修正　源码 主体在位　R1 台账 BLOCKED

**本轮**　保持等待提示、外框相位连续。真实终态及时接入，后台不计入正片。不得虚构百分比或延迟首图。

**远端现状**　有框且允许动效时有 1880 逻辑毫秒前导。无框、减动和无轮廓路径按各自条件处理，后台时间不进入正常演出。

**依据或缺口**　缺长等待、前导中断、减动及后台恢复时的连续可见性记录，尚不能给出整段自然衔接结论。

**原冻结决定**　真实进度提示，外框相位连续，已锁终态不空等，不累计后台时间到演出

**留待统一验证**　前导中断、后台 25s、框内无鱼和全屏，禁止虚假百分比

[FishScanRevealScene.kt L710](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L710) · [WaitGlow.kt L1](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/WaitGlow.kt#L1)

### T06 · 长帧后不追时跳段 · 保留

P0　原动作 修正　源码 主体在位　R1 台账 PASS

**本轮**　维持实绘推进、单步上限、停靠点和转向局部拉伸。不用追时、删动作或延长静帧掩盖卡顿。

**远端现状**　无提交时清积压，异常帧按节奏推进，单次上限 48 ms，保留关键停靠点和转向拉伸。

**依据或缺口**　两版各 360 组探针，1620 个适用窗口的压缩告警由 318 降至 0。仍有真实录像长帧。

**原冻结决定**　等待、后台、异常长帧的超额时间不进入下一帧。保留正常小数误差、精确锁点、转向拉伸

**留待统一验证**　4810/5613/7030 后注入 500 和 1800ms，另测无回调与持续未提交

[FlowClock.kt L21](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FlowClock.kt#L21) · [FlowClock.kt L48](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FlowClock.kt#L48)

### T07 · 画过与真正可见分开 · 补记录

P0　原动作 修正　源码 部分覆盖　R1 台账 PASS

**本轮**　按动作补齐可采集的首中末、可见区域、透明度、遮挡、姿态变化、实绘时刻与视口代次。屏幕未采到的事实明确未知。

**远端现状**　按动作记录绘制首末时间和次数，并把组件证据与普通入口分开。

**依据或缺口**　台账通过的是定向观测。首尾和计数无法证明中间帧有效，遮挡、透明、重复姿态和裁切仍需补证。

**原冻结决定**　同时采集首中末可见进度、帧时间、透明度、位置、裁切、坐标代次与证据。不要用多停顿冒充时长

**留待统一验证**　遮挡、静帧、透明、两个端点和中间跳过均判不完整

[FlowClock.kt L58](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FlowClock.kt#L58) · [NaturalCadenceTest.kt L16](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/androidTest/java/com/yujian/ai/ui/recognition/v3/NaturalCadenceTest.kt#L16) · [FishScanRevealOverlay.kt L287](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealOverlay.kt#L287)

### T08 · 无回调与无提交恢复 · 补实现

P0　原动作 修正　源码 部分覆盖　R1 台账 BLOCKED

**本轮**　区分无回调、无提交、主线程停摆和用户取消。使用独立于故障回调的超时观察，保持最后安全图、有限重绘和一次终态，UI 更新回主线程，严禁重跑推理。

**远端现状**　等待实际帧和实际提交均有约 3 秒保护，可有限要求重绘并处理不可呈现。

**依据或缺口**　同一线程整体阻塞时，原线程的计时逻辑也可能无法及时执行。缺完全阻塞、持续无提交和取消竞态验证。

**原冻结决定**　保留最后安全画面，独立检查并限次恢复，同一次任务不重识别、不追时。不可恢复单列

**留待统一验证**　整段无回调、连续 false、视口变化、进程失效、用户取消分别处理

[FishScanRevealScene.kt L530](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L530) · [FishScanRevealScene.kt L954](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L954)

### T09 · 低性能设备的装饰降级 · 补实现

P1　原动作 拆分　源码 部分覆盖　R1 台账 BLOCKED

**本轮**　质量降级只处理非关键背景和装饰。保留可辨主体、主星、光头和青金双鱼，明确系统减动例外和内存失败，不新增重缓存。

**远端现状**　存在静态底图复用、距离场降档和系统减动分支。

**依据或缺口**　没有完整证据证明各质量档只削减非必要装饰且主体动作保持可见。原样本来自 API 36 软件渲染，缺低内存、多 GPU。

**原冻结决定**　只降装饰和背景计算，保留最小可见双侧主星、光头、主体和双鱼。尊重系统减动

**留待统一验证**　各质量档、冷缓存、内存压力与系统减动分开跑

[FishScanRevealOverlay.kt L287](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealOverlay.kt#L287) · [FishScanRevealScene.kt L1384](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L1384) · [RecognitionMotionPolicy.kt L1](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/RecognitionMotionPolicy.kt#L1)

### T10 · 旧超时策略在当前流程的真实归因 · 补记录

P1　原动作 复核　源码 未见专项闭环　R1 台账 BLOCKED

**本轮**　只在 R27 实际经过的调用点记录计时器归属、开始、触发、取消和结果。旧 6 秒、3 秒、10 秒仅在真实触发时归因，不改策略文件。

**远端现状**　旧时间策略与 R27 前台时钟同时存在，局部可找到超时保护和原因。

**依据或缺口**　未见覆盖本链路各调用方的逐次起止、计时归属与实际触发记录。静态常量不能证明哪个旧超时已生效。

**原冻结决定**　逐次记录真实计费节点、起止与调用方，静态常量不作根因。旧预算不得提前消耗 R27 动作

**留待统一验证**　故意晚到的目标布局与故障保护，检查实际触发者

[RecognitionGateDeadlinePolicy.kt L90](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-runtime/src/main/java/com/yujian/ai/ui/waterlight/core/RecognitionGateDeadlinePolicy.kt#L90) · [FishScanRevealScene.kt L1025](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L1025) · [ForegroundClock.kt L5](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/ForegroundClock.kt#L5)

### T11 · 冻结分母与原诊断轮次 · 留原账

P0　原动作 保留　源码 主体在位　R1 台账 BLOCKED

**本轮**　保留原 59 项、历史停测、53 组与本地展开的 296 项及原始分母。62 项仅为代码复核维度，禁止合并计数、重开轮次、写入新 PASS。

**远端现状**　保留旧 FLOW_R2 停测状态、失败和证据。R1 另列同图、普通入口和受控矩阵。

**依据或缺口**　原第三轮 59 项为 6 通过、2 失败、51 阻塞，已用 3/5、可开 0。此条是执行规则，不能写代码绕过或把 62 项并入旧账。

**原冻结决定**　分母冻结，保留 BLOCKED 和 NOT_RUN。绑定同包同树同配置与证据。新增问题独立编号

**留待统一验证**　8 路 × 5 境，三入口与同批自然样本前后对照，复核第一处失效

[RETEST.md L5](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/docs/reports/CAPTURE_R27_NATURAL_R1/RETEST.md#L5) · [REPORT.md L15](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/docs/reports/CAPTURE_R27_NATURAL_R1/REPORT.md#L15)

## 08 最新 Main 补查

### N01 · 受控回放与普通入口差异 · 补记录

P0　原动作 拆分　源码 部分覆盖　R1 台账 BLOCKED

**本轮**　普通路径与受控回放复用同一判定函数和匿名原因码。记录输入有效性、候选及实际路线，支持以后找首个分歧，不新增强制开关。

**远端现状**　保留受控矩阵和普通路线台账，可按样本比对期望与实际。

**依据或缺口**　组件 45/45，普通入口路线 4/27 通过，完整视觉 27/27 缺证据。缺逐例同输入同函数首个分叉的记录。

**原冻结决定**　不删除既有测试，补同图走正常入口与同一函数回放的分叉定位

**留待统一验证**　报告预期和实到路径、真实输入可达性、首个不同函数及缺失证据

[ordinary.csv L1](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/docs/reports/CAPTURE_R27_NATURAL_R1/ordinary.csv#L1) · [ordinary-route.csv L1](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/docs/reports/CAPTURE_R27_NATURAL_R1/ordinary-route.csv#L1) · [FlowR2MainMatrixTest.kt L10](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/androidTest/java/com/yujian/ai/ui/recognition/v3/FlowR2MainMatrixTest.kt#L10)

### N02 · 视口重建时的唯一锁点 · 补实现

P0　原动作 修正　源码 部分覆盖　R1 台账 BLOCKED

**本轮**　重建时区分正在绘制原照与候选是否具备独立资格。锁前同源移交、锁后只重投同一路径，跨代清理不清新 owner，单次发射和抵达。

**远端现状**　按 owner 和新视口重投，重建时参考旧层状态，已有配置切换记录。

**依据或缺口**　锁点附近旧层、待采用候选与新视口变动仍可能交错。缺 5047、5048、5049 ms 处真正重建后的唯一发射、一次抵达证明。

**原冻结决定**　保持一个任务内的一次锁、一次发射。复用标准化曲线并核对新快门端点。取消必须失效

**留待统一验证**　分别在 5047/5048/5049ms 重建，观察到达与采样是否一致

[FishScanRevealScene.kt L291](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L291) · [FishScanRevealScene.kt L314](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L314) · [FlowR2MainLight.kt L53](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FlowR2MainLight.kt#L53)

### N03 · 真实尾尖与尖刺区分 · 补实现

P0　原动作 复核　源码 部分覆盖　R1 台账 BLOCKED

**本轮**　使用真实未补纹的尾端相邻像素和多截面方向互证。尖刺和鼻尖排除，尾点证据不足只换可信中心，不反向否决已确认的运动。

**远端现状**　轮廓尾端复核要求尾柄至少 3 格，扇尾与柄比 ≥1.14、躯干与柄比 ≥1.32，透明度和邻接像素也参与判定。

**依据或缺口**　已拒绝孤立尖刺。光源用的真实尾点与方向复核阈值用途不同，弱扇、斜尾、双端疑似及自然 B 仍缺真值。

**原冻结决定**　单一弱扇尾只影响尾点。保留真实相邻像素，使用多截面和轴向复核。无证据转中心，绝不误取鼻尖

**留待统一验证**　弱扇、斜尾、尖尾、贴边单像素刺、双端疑似、无轴

[FlowR2MainLight.kt L93](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FlowR2MainLight.kt#L93) · [FlowR2MainLight.kt L112](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FlowR2MainLight.kt#L112) · [SwimEvidence.kt L218](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/SwimEvidence.kt#L218)

### N04 · 真无轮廓与制图失败 · 补记录

P0　原动作 修正　源码 部分覆盖　R1 台账 BLOCKED

**本轮**　同一尝试串联分类、蒙版、资源、判定、采用、实绘及交接终态。保留首个异常和单位。仅使用原有受控诊断，不存原图、路径、账号或可识别数据。

**远端现状**　分类、无轮廓与制图失败有不同分流。可信蒙版制图错误可报 MASK_ASSET_FAILURE，不应计作 H。

**依据或缺口**　仍缺同次尝试把分类、蒙版、资源、路线选择和最终可见画面串联的完整回执，真实 H 正例未取得。

**原冻结决定**　分别持久记录分类终态、蒙版终态、资源错误、选择与实际画面。不可强制弱化到 H 来刷通过

**留待统一验证**　可信蒙版加距离场失败须报渲染故障，未改写为真实 H

[FishScanRevealScene.kt L595](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L595) · [PhotoRevealReceipt.kt L4](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/reveal/PhotoRevealReceipt.kt#L4)

### N05 · 交权时图片、字形和水缘一致 · 补记录

P1　原动作 复核　源码 部分覆盖　R1 台账 BLOCKED

**本轮**　利用既有结果回执追踪末帧与接管首帧的宽高、代次、图片锚点、文字与字段矩形、水缘和超时。仅能看到提交时明确未获上屏证据。

**远端现状**　按宽高和代次验收结果回执，保留 1500 ms 保护。

**依据或缺口**　同宽换高边界已做。缺字体晚到、系统栏变化、字段交叠与首末帧同坐标的整套记录。

**原冻结决定**　同时追踪末帧和首帧的真实呈现、标题及字段矩形、水缘和图片锚点。保护定时器只记录故障

**留待统一验证**　首 ACK 超时、同宽换高、字体延迟与底栏变动，首坏帧定位

[FlowTransfer.kt L62](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FlowTransfer.kt#L62) · [RecognitionResultScreen.kt L1106](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L1106) · [FishScanRevealScene.kt L1025](https://github.com/pan277942135/Yujian_App_Aistudio/blob/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L1025)
