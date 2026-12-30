# 源码与拦截条件对照

Android Main 编制定位 05763e8634108fb35d9258a8bc641c6ba7919816。第 2 至 5 节为当时行为，其中的旧限制用于复现。验收新行为以 Contract.md、Persistence.md 为准。后续 Main 前进时用符号搜索与调用链交叉检查，按现行实现补差，禁止按行号机械打补丁。

并行新增 [ScanFraming.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/ScanFraming.kt)，保护 ScanProjection、FlowDrawing、LiveCrystal、PhotoField、WaitGlowRenderer 与 DualFrameTest。识鱼首帧宽度及投影不随资产准备二次变化。以真实原照、EXIF、归一化裁区和禁区核对重投影，勿直接复用画框屏幕坐标作为鱼体裁区。

## 1　按首个异常定位改动

| 顺序 | 当前路径 | 必修点及反证 |
|---|---|---|
| 1 | NaturalCapture.evaluate/archiveReason → MotionInput.prepare → VisibleSupport.inspect | 把旧形态复核降为历史诊断；保留 primary 绑定、竞争像素隔离、真实支持、禁区证据。对同样输入验证旧 archiveAllowed=false 时新的真实安全资产仍可建立，反例为其他鱼或手仍混入 |
| 2 | RealmMaster.prepareBase、enhance、lockPresentation、reprojectFrom，UnderwaterFinish.build/original | 基础安全性独立判定，清理版不再依赖 raw === sourceCutout。完整复核只管编辑候选。检查取消、内存、开播、视口重建、替代素材、终止后异步工作时序 |
| 3 | ScanWave.onPhoto → FishScanRevealScene 的 detached、Frame.publish → FishScanResultHandoff.claim/lookup | 分离演出结果与资产交付。禁止取消真实回执约束；无演出时走合规独立资产交付。避免帧缓存淘汰、晚发布、页面重建使可信 B 丢失 |
| 4 | RecognitionResultScreen.resultRealmReady、turnReady、mayTurn → RecognitionResultHeroABFlip、ResultSurface | 按当前绑定的同一安全资产驱动按钮、手势、可访问性、静态和动态展示；A 计划与 B 姿态隔离。识别结果改名、弹键盘、原图查看反复进出不丢状态 |
| 5 | YujianApp.onSave/prepareB/derivedOnly → RealmMaster.stage/attachDisplay → RealmArchive.prepare/resolve/promoteLayer/migrate | 先保全基础与恢复意图，后绑定，增强可选。检查主图和 .wet 两段之间的崩溃窗口，不能直接将旧 raw 暴露给界面。覆盖回执重试、异步竞态与键复用 |
| 6 | [GuestCatchRepository](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/application-core/src/main/java/com/yujian/ai/catches/GuestCatchRepository.kt#L1)、[CatchRepository](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/application-core/src/main/java/com/yujian/ai/catches/CatchRepository.kt#L187)、[ResultPhotoCompositionStore](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/app/src/main/java/com/yujian/ai/ui/recorddetail/ResultPhotoCompositionStore.kt#L47) | 复用现有 client 与迁移幂等、正式 A 计划和媒体身份，优先只在本机资产层修改。不可改变后端请求或把 B 瞬态固化成 A |
| 7 | RealmMaster.restore/prepare → FishRecordDetailScreen.bsideReady → FishRecordHeroCard.layeredFlipReady | 打开同记录，核对 owner、客户端键、版本、原照和基础资产。检查 cutoutBitmap、enterImage、背景、alpha、阴影、投影与遮罩全部走可信层。防异步失序、冷启 A 先显示后被其他鱼覆盖 |
| 8 | PondSession.rememberPond、PondScene.prepare、PondBody.heading/fit、PondLayer | 拆分独立 B 与动态网格。预热失败不清空基础，头向不明走原地运动，转角拒绝时保留直游或原地。避免重开重投票推翻已验姿态 |

**现有反例断言**　R27DecisionReplayTest 会断言原 BODY_* 在归档处仍拒、运动处放行，且 owner.blocked 时原 archiveAllowed 为假。保留对旧策略的回放与身份/禁区保护。新策略增设正反例；若重构搬迁旧断言，必须仍证明旧样本的历史差异和新资产的可用性，禁止删除失败断言或复制布尔值凑绿。

**建议优先检索**　git grep 组合 archiveAllowed、canArchive、animationReady、complete、detached、derivedOnly、verifiedMaskSha、NO_SAFE_DISPLAY、DISPLAY_VERSION、bsideReady 和 attachmentRevision，沿实际调用方补齐新名字。对 release、普通 debug 和诊断分支逐一确认，尤其不要用 V101_QA、旧 R22 或模拟素材绕过普通主线。

## 2　上游真实鱼体与身份条件

以下规则大部分发生在演出之前。对已经明确独立游动的同一次识别，优先查第 3 至 5 节。以下百分比的分母各不相同。

| 检查 | 当前门限或判定 | 建议 |
|---|---|---|
| 检测 | fish 且有效框。强候选 ≥0.35，弱候选 0.20 至不足 0.35。多强候选或框距边 1.5% 内走 WARNING，仍可分类。普通单鱼分支面积 <8% 判小。分类裁区扩展 15% | 不从检测告警直接推导鱼境禁用 |
| 成功揭晓 | top1 ≥0.45，有第二名时差值 ≥0.12，同时有主鱼且 result.ready。中低置信度走候选确认，当前不走该成功交接 | 保留物种可信分流，用户确认后的同源资产允许单独核验 |
| 分割 | 概率 ≥0.5 二值化，取最大连通域。检测置信度 ≥0.45，检测框宽高各 ≥35 原照像素，前景 ≥60 格，前景除检测框网格面积在 18%–85% 之间，主方向跨度 ≥48%，轮廓点 ≥20 且闭合回到起点。高 >1.1×宽时按高度计算跨度 | 这组指标属于分割生产者，不能和后面的 3%/26% 混用 |
| 蒙版与照片 | READY、完整可信轮廓、原照和网格各维 ≥2、全图 ROI、坐标变换一致，Session、Attempt、imageId、照片摘要和版本、运行代际、轮廓版本与摘要、二值及 PNG 摘要全部匹配 | 必须保留，失配时拒绝串用 |
| 解码 | PNG 至少 24 字节、签名、尺寸、透明通道正确，网格 ≤16,777,216 格，二值逐点一致，前景 ≥4 格且不填满自身外接框，重建轮廓一致 | 保留。只允许从同一绑定来源恢复 |
| 主体归属 | 蒙版生产框必须等于选定主框。主体像素中心落在主框内的占比必须 >50%，质心也在框内。主框或网格无效、无像素、无原始字节时不可信 | 保留。多鱼消歧通过后按对应主鱼核验 |
| 重叠竞争 | 忽略置信度 <0.35 和完全相同框。其他无效框记风险。有 M0 时，IoU ≥0.85 还需比较两个框独占区域的真实支持，其他框命中 M0 即可能拦截。无支持函数的早期检查用 0<IoU<0.85 | 允许已去除竞争区域且主鱼可确认的安全成品。身份不清不得放行 |
| 运动输入 | 64 位十六进制蒙版摘要、全图 ROI、原照和裁区尺寸一致、位图可读未回收，API 26 及以上排除 HARDWARE 位图直接读像素 | 尽量在生产者侧获得可读副本，失败保留 A |
| 独立鱼判断 | 清理接触、竞争框、外部带和不一致像素。完全不透明像素与原照 RGB 绝对差之和 >3 会标记不匹配。前景用 alpha ≥128，要求有可见前景、八邻接连通、剔除后无仍被禁止的前景。局部运动仅在 alpha=255 且无禁区的可信内部执行 | 独立且安全的成品可持久化。只有原照局部运动时，保留局部表现，不伪装成独立鱼 |
| 资源 | 鱼体裁区 ≤8,000,000 像素，长边 ≤16,384，工作格 ≤380,000，含模糊边界 ≤600,000。运动网格短边 ≥1，常规选择 ≥24。估算峰值另加 24,000,000 字节不得超过可用堆 | 保留资源上限，资源失败记作可恢复，不标鱼体不合格 |

峰值估算为工作格面积×88 + 扩边面积×8 + 原裁区面积×8 + 原裁区宽×8 字节。运行时还有画布、位图、解码与内存分配失败路径。

## 3　演出已经放宽、归档仍保留的旧规则

### 3.1　直接否决条件

以下按 NaturalCapture.archiveReason 的执行顺序。设 C 为 M0 前景像素数除以自身紧外接框面积。不同于照片占比，也不同于分割生产者的检测框占比。

| 顺序 | 条件 | 现有结果 |
|---|---|---|
| 1 | owner.blocked | OVERLAPPING_SUBJECTS。演出可因隔离后 independent 放行，归档仍否决 |
| 2 | 边缘或轴向复核异常导致 archiveReviewReady=false | ARCHIVE_REVIEW_UNAVAILABLE。异常与真实风险混在一起 |
| 3 | ROI 非全图 | ROI |
| 4 | 边界无面积，或有效 C 在 0 至 3% 含端点 | UNUSABLE，拒绝 |
| 5 | edgeCut 且并非同时具有 axialSupport 与 separated | displayCut，拒绝 |
| 6 | 无截断、C ≥26%、没有触边 | FULL，输入侧通过，仍需后续完整标记 |
| 7 | 左或上 ≤1.2%，右或下 ≥98.8%，且 separated=false | 拒绝 |
| 8 | C <26% 且 axialSupport=false | 拒绝 |
| 9 | edgeCut 且 axialSupport=false | 拒绝，与第 5 项有重合 |
| 10 | 其余 PARTIAL 或 CLIPPED | 输入侧通过 |

分类先查不可用，再查 edgeCut，再查低覆盖、触边。**贴边、局部和截断并非全部必拒**。同样不能把 26% 理解为统一的最低准入线。

### 3.2　两个复核的实际门限

- **截断**。任意一条原始网格边出现连续前景，长度达到 max(4 格，沿该边的主体跨度×22%)，记 edgeCut。
- **边缘可分离**。网格短边至少 64，长短比不超过 6。对距边不超过 ceil(1.2%×维度) 的每条边检查，至少有一条受检且全部通过。每侧边带前景不超过全体的 2%。
- **收尖通道**。至少隔 1 格且最外沿无连续接触，或贴边连续 1–2 格、整百分比占比 <10%、第 5 个截面至少为第 1 个的 3 倍。还要求首截面小于主体横向跨度 1/4，末截面 ≥max(3,首截面)，5 个截面全部非空，末截面至少为峰值的一半。
- **原照外缘例外**。已标截断且零间隙时，每格至少 3 个原照像素，连续接触等于首截面且 ≥4 格，占比取整为 22%–34%，首个接触位置 ≥2，五截面不减、末截面至少翻倍。左右有采样余量，边外参考色差 ≤62，外沿无肤色且与两端差均 ≤62，与内侧差 ≥100。色差均指 RGB 三通道绝对差之和。
- **长轴支持**。网格短边 ≥64、长边 ≤16,384，归一化采样尺度较小值 ≥0.5，前景 ≥960 格，二阶矩轴向差异比 ≥0.40。主轴长度 ≥96、厚度 ≥20、旋正面积比 ≥26%。
- **轴心与末端**。中间约 3/4 要有连续实心核心，半径 max(1,厚度/24)，相邻中心跳变不超过 max(3,厚度/8)。侧面至少 20 个探针，至少 80% 色差 ≥62。端部横截宽低于厚度 25%，有对应原照外缘证据时低于 35%。端根需真实，端外两格须为背景、色差 ≥62，已验证的原照窄外缘有例外。

**建议**　上述形态复核保留给修补、裁区保护和风险记录。已确认同一主鱼且去污染后可独立安全展示时，不再凭上述形态信号拒绝 B 面。

## 4　补全、优化与锁定如何间接影响 B

### 4.1　演出先行、归档依赖增强

- 普通构建在 R14_REALM 与 R161_REVEAL 启用时使用 V131，普通 Debug 还排除 V101_QA、R22 和 R262。默认普通配对演出 7800ms，场景配对及该时长参与现代材质标记。旧分支的 options 为空，不能用旧分支的 BODY_UNSAFE 推断现代演出。
- 演出基础层先取 input.isolated。前游优先尝试转正，失败尝试直游，再失败尝试原地游。头向不明直接尝试原地游。NO_SAFE_HOLD、无路径、运行时 NO_SAFE_POSE 或仅局部运动，可能使 onPhoto 为真。演出中的一次可见运动不保证交接瞬间仍被认作独立游动。
- 扫描与增强并行。LayerWindow 依次接受更高优先级候选，数值小者优先。基础层 4，普通增强 3，先就绪的修补层 2，增强后的修补层 1。开播时只采用已暂存且身份、位图、选项仍有效的最佳层。之后窗口关闭，现代增强检测到 locked 会退出。这里没有“游完 7.8 秒再等补全”的机制。
- 基础层和 CLEAN_ORIGINAL 原始回退层均设置 complete=false。通过全部复核的增强层，最终 complete 还要求 input.archiveAllowed 且 raw === sourceCutout。此处 raw 是 motion.isolated 或源切图，三等号比较对象引用。移除禁区后新建位图即使视觉干净也不能通过。反之，仅把材质叠加到不完整层不会自动提高资格。
- 原始候选回退还区分 RAW_CONTACT、独立支持不足和已超时。增强结果被拒时基础运动可继续。若清理后仍有真实污染证据，不宜直接把基础层标为永久安全。

### 4.2　当前会影响 complete 的复核链

下列条件决定编辑候选，影响程度与是否有自然形态或原始复核的替代路径有关，不可把每项当独立的统一禁用门限。

| 环节 | 现有条件与数值 | 改造目标 |
|---|---|---|
| 尺寸与轴向 | 工作短边 <24 或厚度 <16 转原始回退。长 <1.6×厚度要求额外轴向支持。轴向确实断裂不能通过完整判定 | 只影响能否实施相应编辑或姿态 |
| 缺口发现 | 轮廓长 ≥48、厚 ≥16、长厚比 ≥1.6 才搜索。三组半径为厚度的 1/12、1/5、1/2，最多 32 个。深度阈值 max(2,厚度/35)，宽度至少 max(4,厚度/20)，按整数运算 | 只用于定位和决定修补 |
| 缺口安全 | 宽 ≤厚度，两肩高差 ≤宽的 48%，目标深度不得超过本列实体量 55%，反向偏差不超过深度阈值。两端各约 1/6、实体量低于厚度 48% 或外跨度大于实体量 112% 为保护区 | 保留保护，不以未补全撤销基础鱼 |
| 接缝和结构 | 检查保护区、重叠、深度超过局部跨度一半、无接点、接缝平均差 >93、色差 >170 的尖峰超过 10%、疑似外源像素超过一半。部分编辑回滚后仍需复核 | 失败退回经核验的安全层 |
| 普通完整 | RepairReview.remaining=0 且每个原始缺口 safe | 仅决定编辑采用 |
| 天然形态 | 结构失败为 0，且鱼鳍证据有主轴，或躯干凹陷通过天然轮廓检查 | 允许天然缺口，不强制补鳍 |
| 原始复核 | 普通与天然均不满足时，仅在未去污染、无提示接触、轴向未断裂等条件下尝试。要求原像素未变、无残留、无结构风险、长 ≥96、厚 ≥20、两端偏移 ≤2 格、中心连续。逐凹陷检查 crossing <50、肩高差 ≤宽一半、深度 ≤局部跨度 1/3、至少 3 次探针且 ≥80% 支持等 | 不把范围受限的复核设为唯一保底 |
| 接触与供体 | DONOR_OVERLAP、CONTACT_INCOMPLETE、PROMPT_CONTACT、CONTACT_REMAINS、UNRESOLVED_CONTACT 等会使增强降级。去污染恢复数须相等，剩余接触数须为 0。强证据要求审查安全、无重叠、无残留、有支持区且每个移位供体支持数 ≥2 | 最终展示层不得带回禁区。保留真实污染拦截，允许安全隔离版替代 |
| 面积预算 | 分母为审查可见量 M1 加未知量。普通未知 ≤20%、新增与替换 ≤12%，强证据分别 ≤25%、≤15%。贴图量须为正且不超过未知量。去污染量另限 12% 或 15%，不能叠加额度 | 保留修补预算，不转嫁给独立鱼 |
| 编辑端点 | 需要网格还原通过、尺寸一致、禁止区域透明、最终独立支持成立。EDIT_RENDER_FAILED、ENDPOINT_MISMATCH、INTERNAL_BREAK 等触发拒绝或退回 | 分别审查基础和增强成品，禁止恢复已剔除的像素 |

### 4.3　资源和交接时序

- 分类超出本次识别期限会失败，分割超时可保留分类并丢弃迟到的轮廓。减少动态、缺少墨字或文字不匹配、缺少快门资源可进入 scanOnly。配对场景缺失、前奏结束仍未就绪、素材摘要或解码错误，可无可用 master。当前这些路径都可能连带失去 B。
- 演出准备使用 30,000ms 前台预算。最终画布与表单回执另有 1,500ms 守护。缺少已提交帧、未观测鱼名、签收证据缺失或不接受、所有者变化、取消等会阻止正常发布。这些时限不是补全必须耗时，也不是 B 面的保质期。
- 交接缓存按 Attempt 最多保留 2 帧。claim 只消费一次，后续 lookup 仍可读同一份。结果与保存使用 Session、Attempt、图片 ID、照片 SHA、版本。旧 adopt 的 12 秒限制不作用于这条 lookup 链路。
- 结果入口要求 RealmMaster.enhancementEnabled、场景存在、master.owner 完全一致且 Attempt 非空。待确认、选择鱼种、看原图、保存时可隐藏。时间选择、放弃确认、定位说明、鱼名回填时钟、交互未就绪、编辑字段等可临时禁用。不能按某个中间帧判永久不可用。
- 正常照片单击翻面、双击查看大图。普通双击识别 ≤255ms 且距离 <34dp，全屏 ≤260ms 且 <38dp，单击分别延后 256/261ms。准备期间再次请求可取消。点击反馈慢与资格拒绝需要区分。

## 5　保存、账号与详情的独立失效点

| 环节 | 当前约束与失败路径 |
|---|---|
| 保存入口 | 提交须通过忙碌与导航门禁。同账号代际、会话和照片身份仍有效，未决写入不得换 owner 或 clientRecordId。frame.master 缺失时直接无本地 B |
| 暂存 | 对照 master.spec.owner 和 verifiedMaskSha。现代 stage 再要求 complete、位图未回收、展示与原始裁区等尺寸、maskSha 和 cardHash 非空。原始和展示分别 PNG 压缩。只放宽结果门禁仍会在这里失败 |
| 先后顺序 | 现代 derivedOnly 在业务成功后才异步 prepareB，再 resolve 绑定。owner 改变、进程中止、临时照片消失、压缩或落盘失败均可使业务成功但 B 未完成。旧路径有预暂存和重试，R14 开启时旧 BFaceComposer 不兜底 |
| 文件与完整性 | 私有 noBackupFilesDir/realms/r14，按 owner 与键隔离。主 PNG 和展示 PNG 各至少 1 字节、至多 32 MiB。主文件总长 33 至 32 MiB+262144 字节，展示附件 .wet 总长 69 至 32 MiB+68。核对版本、主体和附件摘要、主文件绑定、解码尺寸。现代附件版本 13101 |
| 记录绑定 | 暂存用 owner+client，正式用 owner+record。已有文件要求 owner、record、imageVersion 一致，传入非空 client 时也需一致。无正式文件时需要 client 和可用暂存。游客校验绝对路径、非空文件及文件摘要，已登录用 image 字符串作版本。地址变化有误判风险，需要稳定媒体版本 |
| 崩溃恢复 | 已有主文件及合法暂存附件时能补晋升。没有暂存或根本没写出展示附件时不能依赖这条恢复。主文件与附件分别临时写入，不等于跨文件、跨业务提交原子完成 |
| 登录迁移 | 当前按 guest 到 auth 重新校验与绑定，依赖新 client，调用处保留原件。需核查迁移先于异步生成完成、仅迁主文件、账号变化、重复迁移等次序。当前没有从本机归档自动推导出跨设备可恢复能力 |
| 本机重开 | 检查 R14、场景开关、ID/版本/SHA、配对背面摘要、解码尺寸、网格和内存，重算规格须相等。现代还要求 V131、back 以及版本和尺寸正确的 .wet。任一失败可返回 null。旧 R22 的可选附件策略不能套用到现代 |
| 详情入口 | master 成功、有效 file://，或状态 READY 且 B URI 非空。图片加载失败时可暂不可用。首图可见性、编辑、转场、全屏、返回中限制操作。首页或直接保存进入不会自动翻到 B。分层翻转还要求切图和干净水境，简单展示与动态能力分开判定 |
| 远端 | 当前详情在 R14 下回退到 record.bsideUri，业务保存与本地鱼境归档是独立路径。远端有记录不等于有 B。账号隔离、游客迁移、远端下载与本机重开应分开验收 |

### 动态 B 独有的门限

1. master 可用、PageMatte 开启、未开启减少动态才尝试预热。PondScene.prepare 最长 15 秒，期间请求可等待。超时、内存、计算、素材失败可回落静态。
2. 场景在 archived 中按 ID、版本、主 SHA、背面 SHA 唯一匹配，在 playable 中匹配，素材摘要与原始尺寸正确。展示层必须 complete，原图裁区尺寸和工作图尺寸吻合，工作面积 ≤380,000。
3. 需要可信头轴与背向。方向向量长度与 1 的误差 <0.01，转角差的正弦绝对值 <0.01。详情重建的 UnderwaterFinish.from 没有恢复原决策时会从像素重投票。结果成功不保证重开后仍沿用同一姿态。
4. 取 alpha >8 的可见像素。轴向跨度 >60、厚向跨度 >8 且小于轴向跨度。97 个截面中第 4–92 号必须全部非零，否则 DEGENERATE 或 BROKEN_CONTOUR。
5. 真实画面须稳定且英雄图与根布局存在，主图宽高和根高度 ≥2px。无硬件层或 Surface 就绪等待超过约 2 秒可降级。减少动态时保留静态可访问性。



## 6　源码索引

以下均为固定提交的 GitHub 行号。历史回放测试保留了“演出放行、归档仍拒”的断言。将来调整时应保留其历史规则复算价值，另为新产品准入增加断言，不删除身份与污染防护测试。

**证据与旧规则**

[WORK_EXECUTION_STATE.json L3132-3178](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/WORK_EXECUTION_STATE.json#L3132-L3178) · [R27DecisionReplayTest L30-69](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/androidTest/java/com/yujian/ai/ui/recognition/v3/R27DecisionReplayTest.kt#L30-L69) · [recognition-ui/build.gradle.kts L70-86](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/build.gradle.kts#L70-L86) · [V131 L40-102](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/V131.kt#L40-L102)

**分类与蒙版**

[RecognitionUiState L17-24](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/identify/RecognitionUiState.kt#L17-L24) · [FishDetectionQualityGate L43-139](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/application-core/src/main/java/com/yujian/ai/ai/FishDetectionQualityGate.kt#L43-L139) · [MagicTouchMaskAdapter L47-137](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/magictouch-runtime/src/main/java/com/yujian/ai/magictouch/runtime/MagicTouchMaskAdapter.kt#L47-L137) · [FishMaskQualityGate L10-65](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/application-core/src/main/java/com/yujian/ai/ai/subject/FishMaskQualityGate.kt#L10-L65) · [ScanAssetLink L9-39](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/ScanAssetLink.kt#L9-L39) · [FishScanRenderAssets L88-222](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRenderAssets.kt#L88-L222) · [MaskForeground L23-121](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/MaskForeground.kt#L23-L121)

**归属与形态**

[NaturalCapture L10-118](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/NaturalCapture.kt#L10-L118) · [FishBodyIntegrity L34-74](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/realm/FishBodyIntegrity.kt#L34-L74) · [EdgeReview L11-91](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/EdgeReview.kt#L11-L91) · [UprightBody L11-129](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/UprightBody.kt#L11-L129) · [VisibleSupport L19-105](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/VisibleSupport.kt#L19-L105) · [VisibleSupport L161-293](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/VisibleSupport.kt#L161-L293) · [MotionIsolation L10](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/MotionIsolation.kt#L10) · [FishWorkGrid L101-130](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishWorkGrid.kt#L101-L130)

**演出、修补与归档分离**

[ScanWave L36-60](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/ScanWave.kt#L36-L60) · [RealmMaster L45-94](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmMaster.kt#L45-L94) · [RealmMaster L179-187](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmMaster.kt#L179-L187) · [RealmMaster L235-254](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmMaster.kt#L235-L254) · [RealmMaster L354-376](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmMaster.kt#L354-L376) · [RealmMaster L614-667](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmMaster.kt#L614-L667) · [UnderwaterFinish L10-14](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/UnderwaterFinish.kt#L10-L14) · [UnderwaterFinish L81-100](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/UnderwaterFinish.kt#L81-L100) · [UnderwaterFinish L186-278](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/UnderwaterFinish.kt#L186-L278) · [BodyProfile L79-125](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/BodyProfile.kt#L79-L125) · [BodyRepair L111-116](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/BodyRepair.kt#L111-L116) · [RepairReview L30-180](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RepairReview.kt#L30-L180) · [OriginalBodyReview L10-128](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/OriginalBodyReview.kt#L10-L128)

**交接与结果**

[FishScanRevealScene L650-710](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L650-L710) · [FishScanRevealScene L740-769](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L740-L769) · [FishScanRevealScene L942-967](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L942-L967) · [FishScanRevealScene L1051-1062](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L1051-L1062) · [FishScanRevealScene L1282-1359](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L1282-L1359) · [FishScanResultHandoff L55-114](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanResultHandoff.kt#L55-L114) · [RecognitionResultScreen L410-420](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L410-L420) · [RecognitionResultScreen L1135](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L1135) · [RecognitionResultScreen L1334-1345](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L1334-L1345) · [RecognitionResultScreen L1700-1703](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L1700-L1703)

**保存与重开**

[YujianApp L1310-1316](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/app/src/main/java/com/yujian/ai/YujianApp.kt#L1310-L1316) · [YujianApp L3181-3284](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/app/src/main/java/com/yujian/ai/YujianApp.kt#L3181-L3284) · [RealmMaster L982-1076](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmMaster.kt#L982-L1076) · [RealmArchive L19-40](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmArchive.kt#L19-L40) · [RealmArchive L93-176](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmArchive.kt#L93-L176) · [RealmArchive L212-275](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmArchive.kt#L212-L275) · [FishRecordDetailScreen L341-357](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordDetailScreen.kt#L341-L357) · [FishRecordDetailScreen L647-687](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordDetailScreen.kt#L647-L687) · [FishRecordDetailScreen L846-865](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordDetailScreen.kt#L846-L865) · [FishRecordHeroCard L176-183](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordHeroCard.kt#L176-L183) · [FishRecordDetailPresentation L59-64](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordDetailPresentation.kt#L59-L64)

**动态与交互**

[RealmGestures L20-66](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmGestures.kt#L20-L66) · [PondBody L24-74](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/PondBody.kt#L24-L74) · [PondBody L135-175](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/PondBody.kt#L135-L175) · [PondSession L69-99](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/PondSession.kt#L69-L99) · [PondSession L159-214](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/PondSession.kt#L159-L214) · [PondSession L255-282](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/PondSession.kt#L255-L282) · [RealmPairs L58-78](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/realm/RealmPairs.kt#L58-L78) · [FishRealmRuntime L160-209](https://github.com/pan277942135/Yujian_App_Aistudio/blob/05763e8634108fb35d9258a8bc641c6ba7919816/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/realm/FishRealmRuntime.kt#L160-L209)
