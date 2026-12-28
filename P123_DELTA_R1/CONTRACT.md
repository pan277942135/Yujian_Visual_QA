# 渔见 AI｜P1.1、P2 R2、P3 与 P3.1 增量开发合同 R1

**任务 YJ_P123_DELTA_R1　·　2026-12-28　·　BASIC_PUSH　·　Android Main 开发 Codex**

在最新 main 上补齐真实入口，完成适用基础检查后立即快进推送 main，确认本次 Android CI 已触发 APK 构建便结束。不得等待 CI 终态。交付仓只供读取。

## 01　审计结论与范围

审计期间主干从 da667dcd 前进至 [3218dc7](https://github.com/pan277942135/Yujian_App_Aistudio/commit/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab)。其中 [720ef68](https://github.com/pan277942135/Yujian_App_Aistudio/commit/720ef6824c6921013d22031a8fe1dbfbe5c257c3) 已引入 V13.1。已重新读取此次变更的 28 个 Kotlin 文件并重定相关证据。基线只用于核对，禁止回退、重复合入或覆盖后续改动。

**最先处理的三个问题**是确认鱼种时遗留保存意图、保存并补充未消费记忆锚点，以及游客迁移失败时登录页数据归属不清。前两项在 R1、S1 落实。第三项先按 X1 阻止界面混显，迁移与持久化按风险分开处理。

| 输入 | 原清单 | 处理方式 |
|---|---:|---|
| P1.1 账号 R3 | 75 组及 24 项专项 | 认证、首存、设置与权限，复用现有页面和资料保存 |
| P2 R2 | 104 组及 66 条路径 | 首页、结果、翻面、编辑、双保存、记忆。替代初版 P2 |
| P3 | 96 项，其中 YT09 仅原型 | 拍照、揭晓、地点及关联回归。冲突参数取较新 P3 |
| P3.1 | 10 个观察点 | 合流后的核验修订，吸收差异，沿用 P3 主编号。不另起产品项目 |

共 375 条原记录。P2 与 P3 的 16 种保存组合是同一矩阵，保留两种索引，实施一次。逐条结论见 audit/Cases.csv，原始编号必须带来源。audit/Crosswalk.csv 另将 253 行原型条款、历史问题、构建、画面和时序索引回主项。两表禁止相加当缺陷数量。

| 审计分类 | 原记录 | 本次动作 |
|---|---:|---|
| 普通增量 | 109 | 合并为 17 项，包括需要入口复现的条件项 |
| 揭晓增量 | 25 | 合并为 3 项，仅补快门、引光、双鱼与文字的消费路径 |
| 专项隔离 | 37 | 合并为 6 项。交付安全范围内的断言、显示防护、阻塞事实，禁止冒认敏感生产改动已通过 |
| 保留 | 86 | 源码已有相应能力，冻结不重写，只按实际影响回归 |
| 待验 | 78 | 缺设备、视觉或跨服务证据，不凭推测派发产品改动 |
| V13.1 | 40 | 完全排除重复开发，保留集成保护断言 |

上述 20 项是去重后的开发工作，不等于 20 项已在真机复现的缺陷。审计核对 173 个生产 Kotlin 文件、18 个 JVM 测试文件及 6 个设备测试文件的 Git blob，按入口与调用链做静态判断，未运行 Android、模拟器、CI 或线上写操作。路径与证据见 audit/sources.csv。逐项依据链接指向冻结提交，源码行仅定位。原始文件摘要在 audit/Inputs.csv。

## 02　统一执行边界

1. 唯一产品仓为 [pan277942135/Yujian_App_Aistudio](https://github.com/pan277942135/Yujian_App_Aistudio)。用原 Main 会话，读取 AGENTS.md、CONTROL_PLANE_REGISTRY.yaml、当前任务、断点与执行状态，核对 origin、分支、HEAD、未提交与未推改动。执行主仓唯一准入入口 `python scripts/validate_control_plane_admission.py` 并使用当前仓规要求的参数。单一写入者，保护其他候选和未提交修改。
2. 解压到仓外，运行 `python3 tools/verify.py --repo /实际的Android仓库 --ref origin/main`。对变动文件先复核符号、调用方、消费者和原用例。已等效落地写 COVERED 并引用提交及断言，立即从写集删除。含实测条件的 H1、A4、M1 等先用软件断言或调用链证明缺口，只补失败部分。不得为了领任务把现成实现重写一遍。
3. 本次明确使用 [BASIC_PUSH V2.0](https://github.com/pan277942135/Yujian_Visual_QA/blob/9a2921b3b087a14cb54009fa00b4310da20792f5/MAIN_EFFICIENCY/V2.0/CODEX_START.md) 的适用检查和停止条件。按用户本次授权登记独立任务。旧 AI Studio 禁推、原整轮模拟器与本地 APK 要求被本合同替代。保留实际准入、源码绑定、正式 CI 与发布权限。不得冒用 V13.1 或 QA R1 的专项凭证，禁止为本任务改全局规则或关闭校验器。
4. 先查 [REG01_FIX01](https://github.com/pan277942135/Yujian_Visual_QA/blob/0073e0e1eaa0abf357e8e699a7bd5016b42c9819/REG01_FIX01_START.txt) 实际分工。只吸收本四份合同的交集，不启动旧指令及其模拟器流程。若同一注册修复正在执行，保留一名写入者，记录对应提交或交接，不在两处分别实现。未执行的普通界面缺口由本单承接。
5. V13.1 的检测、掩码、补全、阈值、同鱼纹理、姿态与网格运动、七材质、分割并行、锁定期限、诊断面板、派生缓存和开关均不改。保留真实 BBox、双轮扫描、原图 A 面、静态降级、B 面版本一致。禁止改变鱼体算法、重新跑模型、修改素材期限、修改实验或 Release 默认值。保留实时帧与取景入口埋点、publicationEpoch、claim 单次消费、lookup 只读查询、O 时刻、derivedOnly 异步绑定。保存和重组不得再次消费 claim。
6. 不以文件名整体排除共享文件。YujianApp 仅按认证、路由、结果、详情、媒体回调定位小改；RecognitionResultScreen 只补结果编辑和可见状态；Overlay 只补揭晓与光效，保留 wave.composite 和真实投影。若引光需要鱼体内部改动，禁止另算鱼头或重写 Swim，按 Y1 记录确切缺口。V13.1 47 项独立 QA 继续待测。
7. 保留本次以外的更新版结果 R3、重试 R1 和全局提示设计，不以未纳入本单的后续原型替换冻结页或回滚较新成果。禁止新增网络服务、上传照片、写测试账号、引入整页截图、硬编码物种、使用 WebView 或把本资源包打入 APK。

## 03　开发次序与共用约定

| 顺序 | 任务 | 集成规则 |
|---|---|---|
| 1 | X1–X6 判界，R1、R2、S1 | 先证明状态和路由错误。保护会话、照片与已存记录，修确认及记忆导航 |
| 2 | A1–A5、L1–L3 | 共享认证入口与草稿，区分当前身份、上次授权和本次选择 |
| 3 | D1–D3、M1–M2 | 同一详情、同一照片、同一份编辑草稿。保留现有菜单及多选能力 |
| 4 | H1、Y1–Y3 | 最后对齐快门、引光、凝字与交接。一次渲染一次回执，不新开识鱼流程 |
| 5 | 最终候选 | 执行第 07 节，推送一次，确认触发后停止 |

**主键与事件。** 以当前用户或 guestId、会话代次、尝试、照片 ID/摘要/版本及记录 ID 校验归属。不要混用账号偏好键 account 与渲染键 auth。读取仓内已有生成函数。保存首击固定目的地和 clientRecordId，重试沿用同键，先查证不确定结果。选择鱼种、查看协议、关闭授权、切面、返回均不能触发隐式写入。识别原始预测与人工选择分开保存。

**执行证据。** audit/Work.csv 每行对应下列一项，填写原编号、实际改动、触发条件、验证命令与结果。失败路径先写能复现问题的断言，修复后正反例均通过。代码证据与视觉实测分开，工作项中的设备动作是独立 QA 的通过标准。本轮用单元测试或既有软件工具验证其可计算部分。不得把“源码存在”或“看起来已做”标成设备通过。

## 04　20 项增量开发清单

### R1　确认后统一结果与保存意图　·　P0

直达结果硬限 RESULT_HIGH。中低置信修改键名后仍有独立表单，待保存目的地 effect 可在选种后直接保存。

**实施**　以已确认选择和真实来源驱动同一个可编辑结果。初态无预选无隐藏点击层；候选、其他、人工选种统一清待保存动作并转 R01。保留原预测、照片、时间和用户字段，不重跑识别或补播高置信动画。

**验收**　三个候选、其他、低置信、取消与改名。选中时保存调用数为零，必须再次明确点保存；原始分数与人工来源均可追溯。

**代码**　[RecognitionResultScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L349-L363) · [RecognitionResultScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L639-L648) · [RecognitionResultScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L702-L707) · [RecognitionResultScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L996-L1003) · [RecognitionResultScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L1300-L1304) · [RecognitionResultScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L1375-L1387) · [RecognitionResultComponents](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-result-components/src/main/java/com/yujian/ai/ui/screens/RecognitionResultComponents.kt#L920-L1022)

**对应条目**　P2 R2/R03、P2 R2/R04、P2 R2/R05、P2 R2/R06、P2 R2/R08、P2 R2 路径/R-TOP1、P2 R2 路径/R-TOP2、P2 R2 路径/R-TOP3、P2 R2 路径/R-OTHER、P2 R2 路径/R-LOW、P3/GT11

### R2　技术失败与照片异常分流　·　P1

独立异常入口已有技术文案，结果分支与异常几何仍把技术失败映射到画质态。

**实施**　核对两入口真实可达性。技术错误单独给重试、换图与返回，不暗示画质错误；保留未发现鱼和照片不清晰原冻结图文、选图与重拍。诊断控件只在已有诊断条件下可见。

**验收**　分别注入无鱼、模糊、技术错误、重试取消。无错误成功表单与前图残影，未到达分支不扩出新入口。

**代码**　[RecognitionResultScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L304-L320) · [RecognitionIssueScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-result-components/src/main/java/com/yujian/ai/ui/screens/RecognitionIssueScreen.kt#L89-L113) · [RecognitionIssueScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-result-components/src/main/java/com/yujian/ai/ui/screens/RecognitionIssueScreen.kt#L154-L211)

**对应条目**　P2 R2/R01、P2 R2/R07、P2 R2 路径/R-TECH-ISSUE、P2 R2 路径/R-TECH-RESULT

### S1　保存并补充定位本条记忆　·　P1

MEMORY 导航到指定记录，但未带目标区。详情声明 initialSection，在该文件未找到消费点。

**实施**　在现有导航向该条详情传一次性目标，记录和列表布局就绪后按稳定键定位鱼获记忆标题和添加操作。未真实到达前不消费，已到达或用户主动滚动后不抢回。普通详情不受影响。

**验收**　游客、登录 × 相机、相册 × A、B 各一次。旋转、返回与重新打开不重跳；不先弹注册、不自动开镜头、不增加记录。

**代码**　[FishRecordDetailState](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordDetailState.kt#L5-L5) · [YujianApp](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/YujianApp.kt#L2135-L2156) · [YujianApp](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/YujianApp.kt#L2223-L2224) · [YujianApp](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/YujianApp.kt#L3195-L3233) · [FishRecordDetailScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordDetailScreen.kt#L160-L172) · [FishRecordDetailScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordDetailScreen.kt#L828-L868)

**对应条目**　P1.1/SAVE-03、P2 R2/S02、P2 R2/S04、P2 R2/M01、P2 R2 路径/SAVE-GUEST-MEMORY-CAM-A、P2 R2 路径/SAVE-GUEST-MEMORY-CAM-B、P2 R2 路径/SAVE-GUEST-MEMORY-ALBUM-A、P2 R2 路径/SAVE-GUEST-MEMORY-ALBUM-B、P2 R2 路径/SAVE-AUTH-MEMORY-CAM-A、P2 R2 路径/SAVE-AUTH-MEMORY-CAM-B、P2 R2 路径/SAVE-AUTH-MEMORY-ALBUM-A、P2 R2 路径/SAVE-AUTH-MEMORY-ALBUM-B、P2 R2 路径/S-FIRST-MEM、P3/ST02、P3/ST04、P3/ST06、P3/ST08、P3/ST10、P3/ST12、P3/ST14、P3/ST16

### L1　地点输入与本条语义　·　P1

已有离线自定义与最近项。搜索输入及选回路径会截到 40，详情另有弹窗。

**实施**　共用地点草稿及全页选择器。未结束组合不截，单行去首尾空白后按 Unicode 码点校验，41 提示且不提交。手填、最近、搜索点选即回，回车同义。取消保留原值，清空抑制本条回填，现有历史长值未经编辑原样保留。

**验收**　39/40/41、代理对、输入法组合、空白、逆序搜索、离线、返回。原记录不触发新鱼的自动请求。

**代码**　[RecognitionLocationPicker](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-result-components/src/main/java/com/yujian/ai/ui/screens/RecognitionLocationPicker.kt#L87-L103) · [RecognitionLocationPicker](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-result-components/src/main/java/com/yujian/ai/ui/screens/RecognitionLocationPicker.kt#L141-L179) · [RecognitionResultScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L1408-L1423) · [FishRecordEditSheet](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordEditSheet.kt#L374-L422)

**对应条目**　P1.1/PRIV-12、P3/PT14

### L2　定位与双保存竞态　·　P1

自动定位在高置信直达分支；保存时直接取消定位，没有利用待存窗口，缺本条自动值和手动值的明确来源。

**实施**　统一已确认结果下 P09–P13。保留已有请求票据，增加来源、抑制位、首个目的地与同代快照。定位中点保存可跳过，建议最多等 1200 ms 且不超过剩余期限。冻结后迟到值丢弃。权限策略沿用已获准能力，不自动扩大采集。

**验收**　相机/相册、确认前后、两个目的地连击、超时和回包同帧、手改后迟到、关闭时仅清未保存的自动值。一次请求一次保存，不填旧地点。

**代码**　[RecognitionResultScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L406-L451) · [RecognitionResultScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L639-L658) · [RecognitionResultScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L996-L1003) · [RecognitionResultScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L1099-L1103) · [LocationPrivacyState](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/application-core/src/main/java/com/yujian/ai/privacy/LocationPrivacyState.kt#L345-L363)

**对应条目**　P1.1/PRIV-14、P3/PT01、P3/PT02、P3/PT08、P3/PT12、P3/PT18、P3/PT21、P3/PT24、P3.1/FOCUS-08

### L3　地点显示与回读一致　·　P1

创建写显式空，解析时空 location 仍可回退 location_name；最近项已在保存后按归属提交。

**实施**　增加纯解析与显示层断言，区分字段缺席与显式空。新提交不从旧分类复活地点，历史语义未知留样例交服务复核。保留原始识别证据、兼容读取及原有最近项提交点，禁止批量改数据。

**验收**　缺字段、显式 null、空串、旧值冲突、保存失败、重试及多账号。写入和确认读回一致才更新最近项；若需更改服务或存储协议转 X4。

**代码**　[CatchRepository](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/application-core/src/main/java/com/yujian/ai/catches/CatchRepository.kt#L177-L183) · [CatchRepository](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/application-core/src/main/java/com/yujian/ai/catches/CatchRepository.kt#L284-L290) · [RecognitionResultScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L678-L687) · [YujianApp](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/YujianApp.kt#L3095-L3105)

**对应条目**　P3/PT22

### A1　认证切换与失败续登　·　P1

两个独立路由各持输入，现有尺寸动画不能传递草稿。建号后登录失败仅设错误信息并导航，authContext 未传已建账号。

**实施**　沿用路由语义和现有接口，以同一次认证入口共享短生命周期草稿。切换保留账号与内存密码，隐藏明文，协议不默认勾选。建号成功后消耗注册意图，自动登录失败只续登录，带回账号与入口，立即清密码。

**验收**　普通入口与带鱼获入口分别试登录→注册→登录、注册成功且自动登录失败。只一次创建，旧响应不能导航，无明文落盘。

**代码**　[YujianApp](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/YujianApp.kt#L1880-L1985) · [LoginV2Screen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/auth/LoginV2Screen.kt#L62-L83) · [RegisterV2Screen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/auth/RegisterV2Screen.kt#L71-L101) · [AuthV2Components](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/auth/AuthV2Components.kt#L158-L182)

**对应条目**　P1.1/AUTH-05、P1.1/AUTH-10、P1.1/AUTH-11、P1.1/AUTH-14、P1.1 专项/R3-05、P1.1 专项/R3-08、P3/AT06

### A2　单一头像和照片过渡　·　P1

入口已有本机照片与头像上下文，常量及局部尺寸动画不负责跨页共享几何。

**实施**　读取实际可见圆与照片窗口坐标，统一宿主一次交接。空游客进登录 480 ms，切表单 330，返回或入设置 380，照片进认证 480、切换 330、原路回 460。只有真实照片倾斜 6°，缺照片用头像。保留首存落位。

**验收**　空、有鱼、首存三入口，切换不拉伸文字，底边锁定。返回、取消及减弱动效后可点区域只剩目标，照片不得交给其他身份。

**代码**　[YujianApp](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/YujianApp.kt#L982-L993) · [YujianApp](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/YujianApp.kt#L2019-L2059) · [AuthV2Components](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/auth/AuthV2Components.kt#L120-L182) · [P1DesignTokens](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/p1/P1DesignTokens.kt#L70-L76)

**对应条目**　P1.1/AUTH-03、P1.1/AUTH-04、P1.1/SAVE-09、P1.1/VIS-01、P1.1/VIS-02、P1.1 专项/R3-02、P1.1 专项/R3-09、P1.1 专项/R3-11

### A3　认证回执和同步状态入口　·　P1

有 AuthSuccessReceipt 和同步 UI，登录及建号成功分支保存会话后直接导航，未见这些分支投递一次性回执。

**实施**　请求仍属本入口且身份保存成功后，在目标页按事件 ID 消费一次，约1490 ms。无记录显示已登录或账号已创建，有记录用单一状态位区分同步中、部分失败、已核对。无可信计数时显示待核对，禁止推断已同步。

**验收**　重组、切后台、重新进入不重放。取消、过期与失败不报成功。重试只接 X1 已有可信队列，不新建第二迁移入口。

**代码**　[P1Contracts](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/p1/P1Contracts.kt#L19-L35) · [P1Contracts](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/p1/P1Contracts.kt#L239-L257) · [YujianApp](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/YujianApp.kt#L1895-L1905) · [YujianApp](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/YujianApp.kt#L1942-L1957) · [AquaGlassHomeScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/home/aquaglass/AquaGlassHomeScreen.kt#L601-L626) · [FirstSavePromptBanner](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/home/FirstSavePromptBanner.kt#L179-L242)

**对应条目**　P1.1 专项/R3-07、P1.1/ME-02、P3/AT08

### A4　首错、资料反馈与可访问性　·　P1

表单有校验与字段错误，CTA 在无效时禁用，不能依靠点击禁用按钮触发首错。资料保存已有部分成功分支。

**实施**　在 IME 完成或失焦时明确首个非法字段并滚入可视区，保留合法草稿。沿用昵称按码点计数和既有账号规则。授权或接口反馈只绑定当前目标。资料只补经测试证实缺失的失败项提示，不重写上传。

**验收**　空白、边界、组合输入、昵称更新成功但头像失败、焦点和返回；失败不丢输入，密码无障碍不读明文。

**代码**　[AuthValidation](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/screens/AuthValidation.kt#L3-L8) · [RegisterV2Screen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/auth/RegisterV2Screen.kt#L89-L101) · [RegisterV2Screen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/auth/RegisterV2Screen.kt#L141-L233) · [AuthV2Components](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/auth/AuthV2Components.kt#L314-L334) · [AccountPrivacyScreens](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/screens/AccountPrivacyScreens.kt#L606-L672)

**对应条目**　P1.1/AUTH-06、P1.1 专项/R3-06

### A5　隐私设置请求不确定时对账　·　P1

写入后主要依赖返回体；异常分支显示错误，未见失联后先 GET 再决定是否重试。

**实施**　仅在现有权限内用已有读取能力对账。未确认呈未知或待核验；同身份回读匹配时才结束，未匹配由用户重试，不自动重复写。撤回未确认不得继续派发依赖授权的新增任务。

**验收**　2xx 不一致、写成功回包丢失、401、换号晚回、拒绝、取消各一例。实际同意策略及上传边界不得由本轮扩展。

**代码**　[AccountPrivacyScreens](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/screens/AccountPrivacyScreens.kt#L1598-L1644) · [AccountPrivacyScreens](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/screens/AccountPrivacyScreens.kt#L1939-L1962) · [AuthRepository](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/application-core/src/main/java/com/yujian/ai/auth/AuthRepository.kt#L81-L100)

**对应条目**　P1.1/PRIV-04、P1.1/PRIV-05

### D1　双面切换反向与资料稳定　·　P1

状态层已有反向和按剩余距离计时，入口仍检查 busy、flipMoving 或用 turn==0。详情资料仍受 metaAlpha 影响。

**实施**　两个页面统一调用目标反向能力，允许切面输入抢占动画，保留保存、全屏、编辑互斥。旧协程不得清新令牌。详情静态资料独立绘制一次，转翼不带走单位、手记、按钮。不改 B 面鱼体与场景选择。

**验收**　正反两向及 10/50/90% 连按，890 ms 等比剩程映射 620，资料 alpha=1、偏移 0，无 B 不展示切换。

**代码**　[ResultSurface](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/ResultSurface.kt#L89-L121) · [RecognitionResultScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L996-L998) · [RecognitionResultScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L1153-L1163) · [RecognitionResultHeroABFlip](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-result-components/src/main/java/com/yujian/ai/ui/screens/RecognitionResultHeroABFlip.kt#L92-L96) · [FishRecordDetailScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordDetailScreen.kt#L718-L734) · [FishRecordHeroCard](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordHeroCard.kt#L318-L320) · [FishRecordHeroCard](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordHeroCard.kt#L869-L871) · [FishFilmMotion](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/home/aquaglass/FishFilmMotion.kt#L132-L132)

**对应条目**　P2 R2/B03、P2 R2/B05、P2 R2/B06、P2 R2/D02、P2 R2 路径/B-RESULT-REVERSE、P2 R2 路径/B-DETAIL-REVERSE、P3/GT10

### D2　菜单与全屏手势　·　P1

当前系统菜单最多三项，主图使用 combinedClickable，双击 2.2 倍、上限 4 倍、下拉阈值与冻结稿不同。

**实施**　保留真实全屏、鱼鉴和系统分享，第四项删除依赖 X3，未开放时明确不可用。主图与全屏各自计时，保留真实面别、来源锚点、滚动状态。禁止菜单穿透和双击先翻面。

**验收**　主图 255 ms/<34 点，全屏 260 ms/<38 点，双击 2.5、按钮 2、捏合 1–5。原倍下拉超过 min(110,0.115H) 松手才关，放大只平移。

**代码**　[FishRecordDetailScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordDetailScreen.kt#L1107-L1115) · [YujianApp](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/YujianApp.kt#L2256-L2276) · [RealmGestures](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmGestures.kt#L17-L29) · [FullScreenOriginalPhotoViewer](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FullScreenOriginalPhotoViewer.kt#L61-L88) · [FullScreenOriginalPhotoViewer](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FullScreenOriginalPhotoViewer.kt#L131-L180)

**对应条目**　P2 R2/D03、P2 R2/D06、P2 R2/D07、P2 R2/D08、P2 R2 路径/D-MENU、P2 R2 路径/D-CANCEL、P2 R2 路径/D-FULL

### D3　A＋C 原位编辑与长重键盘　·　P1

已有 inlineEditor、字段目标和独立滚动状态，长重输入按 take(8)，手记 2000，地点仍用独立弹窗。

**实施**　复用原位槽和同一份草稿。整页 A 与字段 C 可直接切换，三列四排数字键盘 291 ms，长重互换只换焦点。四位整数两位小数且服从既有更严限制；手记新输入 300 码点，语音去重，既有超长值不自动截断。地点复用 L1。

**验收**　进入和退出恢复 B 面与滚动，键盘先退、脏草稿再确认。保存失败保留编辑，成功按稳定 ID 刷新。小屏、IME 和大字按 DetailHeights 对照。

**代码**　[YujianApp](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/YujianApp.kt#L2276-L2302) · [FishRecordDetailScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordDetailScreen.kt#L828-L854) · [FishRecordEditSheet](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordEditSheet.kt#L212-L266) · [FishRecordEditSheet](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordEditSheet.kt#L286-L313) · [FishRecordEditSheet](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordEditSheet.kt#L374-L456)

**对应条目**　P2 R2/E01、P2 R2/E02、P2 R2/E03、P2 R2/E04、P2 R2/E05、P2 R2/E07、P2 R2/E08、P2 R2/E09、P2 R2/E10、P2 R2/E12、P2 R2 路径/E-PAGE、P2 R2 路径/E-FIELD、P2 R2 路径/E-KEY、P2 R2 路径/E-HEIGHT

### M1　补拍、视频与预览　·　P1

已有拍摄和播放能力，补拍按钮按压计时为 240 ms，录像仅处理开始和结束分支。

**实施**　补拍复用 CAMERA 540 ms 双波，240 ms 按压不能截断水体。录像按真实录制事件或有效时间显示时长与停止方块；当前媒体单播放器、切项暂停。添加层和预览手势对照 P2 §12，保留现有混选和取消清理。

**验收**　按下两次只一个文件，补拍不触发识别，拒绝麦克风、退出、切后台、存储不足无残留误挂。原格返回，视频仅当前播放。

**代码**　[FishMemoryCaptureScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/recorddetail/FishMemoryCaptureScreen.kt#L271-L338) · [FishMemoryCaptureScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/recorddetail/FishMemoryCaptureScreen.kt#L351-L376) · [FishMediaPicker](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/recorddetail/FishMediaPicker.kt#L454-L543)

**对应条目**　P2 R2/M02、P2 R2/M04、P2 R2/M05、P2 R2/M07、P2 R2 路径/K-MEMORY、P2 R2 路径/M-VIDEO

### M2　撤回媒体解除关联　·　P1

已有 onRestore 参数，详情只传 onRemove，导致 removedEntry 为空。仓储移除关联后缺恢复调用。

**实施**　首选可取消的界面暂存，在 5600 ms 期限内可按媒体 ID、owner、记录和原索引恢复，过期才调用已有解绑能力。多次移除按独立键处理，失败恢复。不得删除源文件、复制媒体或变更永久存储格式。

**验收**　撤回后顺序和计数一致，重复点击、批次、旋转、切号、离页、目标消失、写失败均验证。无有效归属取消待办，禁止提交至邻项。

**代码**　[FishMediaPicker](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/recorddetail/FishMediaPicker.kt#L89-L106) · [FishMediaPicker](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/recorddetail/FishMediaPicker.kt#L278-L306) · [FishRecordDetailScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordDetailScreen.kt#L864-L868) · [YujianApp](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/YujianApp.kt#L2317-L2326) · [CatchLocalOverlayStore](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/application-core/src/main/java/com/yujian/ai/catches/CatchLocalOverlayStore.kt#L103-L115)

**对应条目**　P2 R2/M08、P2 R2 路径/M-UNDO

### H1　取景水波单一绘制　·　P1

背景已支持 CAMERA，IdentifyScreen 仍独立按活动状态画旧细波。存在双画条件，是否同帧需核验。

**实施**　用同一帧 owner、圆心、时间作互斥判定。已有 CAMERA 或 NAV 接管实际按下时停对应旧波。相册、等待及不支持折射时保留各自反馈。保留双首页现有曲线，不新建控制器。

**验收**　用状态表证明每事件仅一个绘制者。0/160/230/540 ms、相册取消、快速重按、等待、前后台，取景缩放峰 1.06，首页 1.20。

**代码**　[R3ShutterLens](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/home/R3ShutterLens.kt#L55-L77) · [CaptureFrostedBackground](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/screens/CaptureFrostedBackground.kt#L76-L83) · [IdentifyScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/screens/IdentifyScreen.kt#L1271-L1312) · [R3ShutterPulse](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/home/R3ShutterPulse.kt#L7-L56)

**对应条目**　P2 R2/K03、P2 R2 路径/K-SHOOT、P3/CT03

### Y1　原位鱼尾引光消费端　·　P1

主路径已有投影和真实快门，审计的 Overlay 未找到按 P3 锁定的引光输出。

**实施**　基于已合入的 V13.1 复核只读可视投影。如已有同等效果跳过。使用同一帧可信尾尖，按 P3 轨迹发到实测快门上缘。无可信点单独省略并记原因。没有投影接口登记依赖，不改鱼体、不造点、不等待。

**验收**　零增量 3448 ms 在游动前可锁静态可信点。延长档用当帧投影。验证透明边界、唯一终点、取消无拖尾。

**代码**　[RealmMaster](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmMaster.kt#L132-L168) · [Swim](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/Swim.kt#L90-L105) · [FishScanRevealOverlay](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealOverlay.kt#L541-L589) · [FishScanRevealScene](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L430-L458)

**对应条目**　P3/LT01、P3/LT02、P3/LT03、P3/LT04、P3/LT05、P3/LT06、P3/LT07、P3/LT08、P3.1/FOCUS-01、P3.1/FOCUS-02

### Y2　揭晓绘制互斥与回执　·　P1

旧解体、墨字、三圈和庆祝批次与 FishLeapR1.draw 在同一入口；旧 rScaledMs 可先到完成，延长档仅增持字时长。

**实施**　仅补 V13.1 之外的快门及文字演出。统一帧计划，旧解体、旧庆祝与新版只能择一。保留唯一真实快门，绑定真实字形绘制、末帧、表单和接收回执。严禁重排 V13.1 鱼体时序。

**验收**　各档只移动揭晓段。3860 不提前解体，5430 字稳定，5680 起唯一接管，回执缺失不提前发布。旧帧、退出、减弱动态各有单一路径。

**代码**　[FishScanRevealController](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealController.kt#L164-L167) · [FishScanRevealController](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealController.kt#L324-L357) · [FishScanRevealOverlay](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealOverlay.kt#L576-L588) · [FishScanRevealOverlay](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealOverlay.kt#L628-L684) · [FishScanResultHandoff](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanResultHandoff.kt#L78-L99)

**对应条目**　P2 R2/G08、P2 R2/G15、P3/YT01、P3/YT03、P3/YT07、P3/YT10、P3.1/FOCUS-03、P3.1/FOCUS-05

### Y3　水晶切片、粒子与双弧落笔　·　P1

266 已有数量，序列与字形目标不同。第二控制点混入 .18 和 .72 插值，旧快门样本不能证明实际裁出 64 个纹理片。

**实施**　使用随包 Shards64、Sparks266、sharedReveal、Bezier。裁真实快门，双鱼落实际字形首尾点，按字形采样落墨。归一化后映射实际中心、直径、标题，禁硬编样片和鱼名。

**验收**　以固定首尾点隔离双弧误差，按 prototype_y 比较；同一字形采样验证两字三字、空字降级、粒子数和顺序，无原型兜底字。

**代码**　[FishLeapR1](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishLeapR1.kt#L84-L100) · [FishLeapR1](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishLeapR1.kt#L128-L145) · [FishLeapR1](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishLeapR1.kt#L288-L328) · [FishScanRevealOverlay](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealOverlay.kt#L576-L588)

**对应条目**　P2 R2/G05、P2 R2/G06、P3/YT02、P3/YT04、P3/YT05、P3/YT06、P3.1/FOCUS-04

## 05　6 项专项依赖与防护边界

### X1　游客迁移、跨身份与失败恢复　·　专项

guestMigrationPending 仅成功分支复位。active 非空且 pending 时仍读游客列表并标当前账号键，存在混显风险。

**实施**　本轮补合成账户隔离回归及安全显示层防护。迁移写入、归属变更和持久层修复按主仓高风险规则独立处理。令牌校验 owner、generation、request，所有结束出口仅释放自己的锁；失败显示真实部分状态，重试仅未确认。

**验收**　A 迁移失败→切 B→A 晚回，B 不读取游客列表，不清 B 锁，照片仍在。不得真实迁移、清库或用空列表伪造成功。

**代码**　[YujianApp](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/YujianApp.kt#L1268-L1305) · [YujianApp](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/YujianApp.kt#L1365-L1383) · [GuestCatchRepository](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/application-core/src/main/java/com/yujian/ai/catches/GuestCatchRepository.kt#L230-L269) · [P1Contracts](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/p1/P1Contracts.kt#L251-L258) · [CatchLocalOverlayStore](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/application-core/src/main/java/com/yujian/ai/catches/CatchLocalOverlayStore.kt#L21-L44)

**对应条目**　P1.1/SAVE-11、P1.1/SAVE-13、P1.1/SAVE-14、P1.1/SAVE-15、P1.1/SEC-04、P1.1 专项/R3-13、P2 R2/S07、P2 R2/M09、P2 R2 路径/S-MIGRATE、P2 R2 路径/M-SWITCH、P3/AT09、P3/QT04、P3.1/FOCUS-09

### X2　注册协议与服务真实性　·　专项

协议目录仍为 REVIEW_PENDING，提交条件为表单和同意，正式协议可用性未进入这条判定。

**实施**　复用 REG01_FIX01 任务的正式版本判定和注册闭锁。先查是否已接入，正式协议不可用时说明原因并禁提交，不能自行生成法律文本或测试授权。真实身份、服务会话相关改动独立审查。

**验收**　未同意、待审、版本切换、返回与同意后变更。不可用时注册 POST 为零，合法模拟输入另测，不连真实账号。

**代码**　[P1Contracts](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/p1/P1Contracts.kt#L269-L310) · [RegisterV2Screen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/auth/RegisterV2Screen.kt#L89-L101) · [RegisterV2Screen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/auth/RegisterV2Screen.kt#L206-L233) · [AuthRepository](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/application-core/src/main/java/com/yujian/ai/auth/AuthRepository.kt#L34-L69)

**对应条目**　P1.1/AUTH-09、P1.1/PRIV-15、P1.1 专项/R3-19、P3/AT05

### X3　整条鱼获删除能力　·　专项

菜单无整条删除，两仓储审计范围内未见公开用户删除入口。迁移清理与附件解绑不能代用。

**实施**　只补能力不可用说明和无副作用的界面状态测试。真实删除、权限和回滚由独立高风险任务验证。有合法能力时需两次独立确认，第二步 400 ms 防连击，再核对归属和版本，仅后端或本地确认后重算统计。

**验收**　取消、越权、连点、失败、最后一条、邻卡重定位。禁止假成功，不从本任务调用删除。

**代码**　[FishRecordDetailScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordDetailScreen.kt#L1107-L1115) · [CatchRepository](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/application-core/src/main/java/com/yujian/ai/catches/CatchRepository.kt#L220-L268) · [GuestCatchRepository](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/application-core/src/main/java/com/yujian/ai/catches/GuestCatchRepository.kt#L230-L292)

**对应条目**　P2 R2/D04、P2 R2/D05、P2 R2 路径/D-DELETE

### X4　存储响应与幂等边界　·　专项

对象、列表和 multipart 响应解析不一，业务码未统一判断。查重 404 直接返回 null，路由缺失与确实无记录可能混同。

**实施**　先以脱敏响应夹具证明风险。按服务已确认的信封协议区分业务失败、空数据、路由异常和未找到。保持同一个 clientRecordId，未知结果先查证，不能重建。生产写入和持久化协议需专项。

**验收**　2xx 业务失败、扁平旧格式、超时后已成功、路由 404、确实未建、重复键、空 location。禁止伪造回读。

**代码**　[CatchRepository](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/application-core/src/main/java/com/yujian/ai/catches/CatchRepository.kt#L143-L166) · [CatchRepository](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/application-core/src/main/java/com/yujian/ai/catches/CatchRepository.kt#L237-L242) · [CatchRepository](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/application-core/src/main/java/com/yujian/ai/catches/CatchRepository.kt#L362-L384) · [GuestCatchRepository](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/application-core/src/main/java/com/yujian/ai/catches/GuestCatchRepository.kt#L242-L255)

**对应条目**　P1.1/SAVE-12、P2 R2/S05、P2 R2 路径/S-LOST、P2 R2 路径/S-ENVELOPE、P2 R2 路径/S-404

### X5　单次授权及位置新鲜度　·　专项

已标记授权时效不明，两入口仍按 hasAnyGrant 写 ENABLED。定位优先取 120 秒内缓存，不能证明来自本条。

**实施**　本轮用假时钟和假提供者补断言及保守 UI，不允许把不明时效描述为持久。涉及实际权限和持久同意策略走专项。审查隐私、首问和选择器三入口，同一条请求按单调时间检查新鲜度、服务与同代用户；无可靠值留空。

**验收**　一次许可、粗略、拒绝、系统关闭、权限撤销、手动覆盖、下条、旧缓存。无新许可不得默认下条持续采集。

**代码**　[LocationPrivacyState](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/application-core/src/main/java/com/yujian/ai/privacy/LocationPrivacyState.kt#L312-L333) · [LocationPrivacyState](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/application-core/src/main/java/com/yujian/ai/privacy/LocationPrivacyState.kt#L347-L363) · [RecognitionResultScreen](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L457-L469) · [AccountPrivacyScreens](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/ui/screens/AccountPrivacyScreens.kt#L1575-L1586) · [RecognitionLocationSearch](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/result/RecognitionLocationSearch.kt#L122-L142)

**对应条目**　P1.1/PRIV-09、P1.1/PRIV-10、P1.1 专项/R3-18、P3/PT03、P3/PT04、P3/PT07、P3/PT17、P3/PT19、P3.1/FOCUS-07、P3.1/FOCUS-09

### X6　认证持久化与过期响应　·　专项

认证入口调用 save 的 apply，已经存在 saveCommitted。界面不能仅凭导航完成宣告持久成功。

**实施**　和 REG01_FIX01 共用同一负责人，区分账号创建、认证、资料、持久会话。审查用户 ID、generation 和入口有效性，不将空资料、落盘失败或 A 的迟到失效交给 B。持久化实现调整转专项，本轮只补异常测试与非成功展示。

**验收**　合成空身份、失败存储、过期回调与连续切号。不得二次建号或把未确认登录发布为已同步。

**代码**　[YujianApp](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/YujianApp.kt#L1888-L1904) · [YujianApp](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/app/src/main/java/com/yujian/ai/YujianApp.kt#L1939-L1956) · [UserSessionManager](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/application-core/src/main/java/com/yujian/ai/session/UserSessionManager.kt#L36-L70) · [AuthRepository](https://github.com/pan277942135/Yujian_App_Aistudio/blob/3218dc7d78c3f9cf38f6ffd59d665b3a9e6374ab/application-core/src/main/java/com/yujian/ai/auth/AuthRepository.kt#L41-L69)

**对应条目**　P1.1/AUTH-12、P1.1/AUTH-13、P1.1/ME-10

## 06　按依赖分离的执行规则与测试向量

**揭晓参数。** 用 S 后的单调前台时间 t。H=5680+Δ，O 的逻辑目标为 6200+Δ，实际可编辑时刻仍取原有实帧。r=t−H+6200，m=t−H，h=440×clamp(m/520,0,1)。正式 Δ=0；800、1600、2400 仅已有对照配置。禁止全程变速、重置等待或对 h 二次换算。交接 m=260 对应 h=220。快门初始光学与鱼体回弹沿用当前代码。不要修改 V13.1 的锁点，单独让后段消费原有时钟。

| t，默认档 ms | 约束 |
|---|---|
| 3375 / 3448 / 3477 | 引光透明边界、锁尾、满亮。默认档尾点用静态投影，不能要求 3860 前已有网格摆动 |
| 3990 / 4013 / 4090 | 淡出、到达、引光交水晶。透明度和坐标分别核对 |
| 4330 / 4340 / 4410 / 4415 | 裂纹、压低、解体、交给晶片 |
| 4460 / 4490 / 4830 / 4850 | 青金双鱼、落笔采样和墨字起势 |
| 5090 / 5260 / 5430 / 5510 | 两鱼依次抵达、字稳、末闪结束 |
| 5680–6200 | 520 ms 一次接管。顶栏按 h=95–215。真实绘制与目标页可编辑分别回执 |

- 引光按 694 设计宽归一化。尾点来自当前可见真实鱼的同帧坐标，终点为实测快门中心沿 Y 上移 0.489 倍直径。当前 RealmMaster.revealSubject 在 time≤3860 或 register≥220 回到静态绘制，游动时用主体网格而非带边缘的网格。tailResidual 只有标量位移。只读可用点和原变换，不能以最右点或样图坐标代替。旧层静态起点合格才发光，不可靠保持正常下一阶段。
- 晶片 64 个，参考半径 80.5。现有 264 个预采样和 266 粒喷光用途不同，禁止直接替换集合长度。双鱼使用真实字形首尾点，694 坐标第二控制点 x=347±348，青 y=854、金 y=744。以 reference/P3.1/trace/Bezier.csv 的 prototype_y 作预期，main_y 是历史反例。共享一个墨字栅格和实测标题宽度。参考脚本只供移植与校核，不能运行于产品。
- 揭晓新增效果与鱼体处理独立。无尾点只跳引光；无可靠物种或无合格演出沿用原降级，禁止为通过时序补出鱼体或伪造回执。减弱动态时保证结果可读、可用。

**保存与地点。** tests/Save16.csv 对应同一组 16 场景。HOME 以目标卡落稳为准，首条游客仅在 HOME 用 490 ms，其余 320 ms。MEMORY 用已有 catch/{catchId}?section={section} 与 initialSection 传递并消费一次性标志。S1 不影响日历与历史详情。手动、清空、跳过优先于晚回；权限不明不承诺后续自动，偏好、模型改进和系统授权三者独立。取景、相册各覆盖一次新结果及再次识别，最近地点仅成功回读后更新。不要在结果、隐私页和编辑器分别实现三套规则。

**专项限制。** 第 05 节的风险是本次审计发现的待办。对 X1–X6 各自提供无副作用的最小复现、相关文件和未决依赖。已证实的严重风险不得伪装成普通缺陷。可独立落地的只读展示与回归断言继续做。凡实际触及账号权限、永久写入、迁移、删除、凭据和安全边界，遵守主仓强制验证，单列 FULL_VERIFY_REQUIRED，不用改任务名、改开关或删断言绕开。若风险影响整个候选而无法隔离，停止该候选推送并准确报告阻断条件。没有能力时不得制造完成态，不启动新的全验任务。

## 07　BASIC_PUSH 唯一开发结束条件

**基础检查。** 单一最终候选上执行主仓准入、受影响模块与直接消费者编译、必需的资源校验、真实定向单测和必要回归。运行 git diff --check、git diff --cached --check，审查暂存内容、模块边界与资源。确认没有构建产物、个人信息、原型或测试图进入应用。保留当前 JDK、SDK、Wrapper 与源码身份要求。

以下为本范围基础编译示例，按最终差异补增直接调用模块。tests/Existing.csv 列出本基线下 18 个本地测试类与 6 个设备测试类，脚本只打印本地命令，不代跑。选择相关类并补新增测试，不能只校验旧常量。

```bash
python3 scripts/validate_control_plane_admission.py
./gradlew :application-core:compileDebugKotlin :recognition-result-components:compileDebugKotlin :recognition-result-ui:compileDebugKotlin :recognition-ui:compileDebugKotlin :app:compileDebugKotlin
python3 "$KIT/tools/test_commands.py"
```

| 覆盖面 | 至少证明 |
|---|---|
| 认证与隐私 | 切换不重复建号、会话回执仅一次、部分成功、未知或过期不写错、未同意不可提交 |
| 结果与选择 | 中低置信初态未选，确认或取消不自动存，手动改名保留预测，技术失败分离，两个保存目的地互斥 |
| 位置与保存 | 40/41 码点、无网、清空、跳过、失效回执、队列竞争、空地点、16 项参数化保存路由 |
| 详情与记忆 | 反向相位、资料恒定、手势取消、超长旧手记、编辑失败、记忆定位、撤回顺序及重复点击 |
| 动效 | 单一水波所有者、四档时钟、无可信尾点、真实字形、回执不早发、原生曲线与参考数值比较 |
| V13.1 回归 | 受影响时跑 V131Test 及相应交接测试，确保普通 Debug、截止期、单次 claim 及保存 lookup 不回退 |

把新增的 Kotlin 计算值与 reference 下的原型向量比较。至少采集两条快门曲线、揭晓及翻面关键点。tools/compare.py 能检查按相同 CSV 列名导出的完整曲线。生成端必须调用候选原生计算函数，不能拿包里的预期文件冒充实际。缺少完整帧导出时可用等价 JVM 参数化断言，视觉差异仍单列。测试零命中、过期 XML、构建变体不符、必验失败或跳过都不算通过。修复后按最终候选重新绑定证据。

**本轮不执行**模拟器、设备测试、全应用轮次、逐帧录屏、全量视觉验收和本地 APK 下载或安装。非必需的全模块测试、全量 Lint、组装 AndroidTest APK 不作为基础提交条件。已有 CI 不裁剪，不自动追加独立 QA、后台轮询或定时任务。

**推送和结束。**

1. 基础项通过即复核 origin/main、实际暂存树和授权范围。远端变化时安全整合并复核受影响项，不强推、不重写他人历史、不捎带其他候选。仅有已覆盖项且无新增改动时报告依据，不制造空提交。
2. 按主仓要求创建产品提交和必要状态记录，正常执行 `git push origin HEAD:refs/heads/main`。回读产品 SHA、最终远端 SHA。通过 main 的 push 触发 `.github/workflows/android.yml`。禁止跳过 CI，禁止为同一提交重复派发。
3. 仅查询本次 push 对应 main、head_sha、事件和 Android CI 运行链接。若另有状态检查点，记录产品与实际触发 SHA 的关联。查到已排队或已启动即返回。触发记录尚不可见时总计最多短查 60 秒，不固定等待。不可确认标 CI_TRIGGER_UNCONFIRMED，已知失败如实报告。禁止把准入工作流当作 APK 构建。
4. **确认触发即结束，不等结果。** 不打开构建日志、不 watch、不追踪产物、不再自动启动新任务。

回执限列任务号、改动及已覆盖编号、专项依赖、测试实际执行数/通过数/失败数/跳过数、提交及 Main 链接、CI_TRIGGERED 与 Run 链接或未确认原因、APK 未核验和独立 QA 待验项。未执行检查保持 NOT_RUN，不签发设备、视觉、发布或 APK_READY。推送失败保留候选与具体错误。安全回退优先撤回本次对应改动，保留 V13.1、真实鱼获、原图和现有存储。
