# 渔见 AI｜两次手机录屏联合验收与修复顺序

2027 年 1 月 1 日　·　MAIN_CLOSURE_09　·　审核结论为未通过

两段录屏共四次相册识别。最先要解决的用户问题是「明明保存了新鱼，回去却还在看上一条」和「明明已经游了，结果页却没有鱼境」。前者两段各出现一次，后者集中在第二段。另有一条手持鳜鱼虽缩小却横漂。应分别取证，避免调整一条公共动画曲线后把三个问题一并标为已解决。

## 证据边界

| 代号 | 录屏文件 | 手机显示 | 覆盖范围 |
|---|---|---|---|
| T1 | 88214264af491d82d5f4589b66e506b8.mp4 | 09:37–09:38 | 手持鳜鱼、手持草鱼，翻面保存、首页切卡、单鱼与选择面板 |
| T2 | 98a3e8c362a363c71732eec81335aba2.mp4 | 09:49–09:50 | 空首页、水槽双鱼、草地单鱼，两次看原图与保存 |

时间为每段视频文件从零起算的秒数。T1 顶部系统录制计时已走过约 32 秒。下文为关键帧抽样，位置由画面估读，不等同于设备日志、GPU 帧率或连续光流测量。两段首页可见 V13.1，未见 APK 唯一构建号。T2 从空首页开始，不能由此认定 T1 档案丢失，也不能推定两次使用相同安装包或用户空间。

源码参照 [Android Main · R035 · 695ee87](https://github.com/pan277942135/Yujian_App_Aistudio/commit/695ee87430b8a029b699bd09970455e52e35d6b3)。以下把画面事实、代码可解释的条件和待验证假设分开。本轮审核未变更生产代码、数据或 CI。

## 1　四次操作逐项对照

| 操作 | 分离与推进 | 结果页 | 保存后的可见状态 |
|---|---|---|---|
| T1-1 手持鳜鱼 | 10.89–14.45 秒，先缩小，仍头向左上，躯干近水平向右漂。12.31→14.45 秒中心约从 42% 到 57% 屏宽 | 15.80–16.45 秒右上有「鱼境」，未翻面 | 17.09 秒见保存中，17.44 秒恢复按钮，19.02 秒再次见保存中，19.19–19.35 秒深色底和加载圈，19.52 秒鳜鱼卡，随后首条保存提示。不能据此断言发生两次点击或写入 |
| T1-2 手持草鱼 | 36.71–40.70 秒缩小后头向左，38.70→40.70 秒躯干中心约向左移四分之一屏宽 | 42.86 秒有入口，43.22–44.80 秒翻面、缩小，44.8–47.8 秒继续向左。46.94 秒可见硬鱼影和网格 | 47.80 秒保存中，48.60 秒仍为草鱼鱼境，约 48.62 秒已是旧鳜鱼卡，计数 2 鱼种、2 鱼获、1 天。51.40 秒仍为旧卡。52.40 秒后能看到草鱼，支持记录可达，未验证冷读 |
| T2-1 水槽双鱼 | 16.73–19.13 秒描边并取左鱼，接触侧近直线、阶梯状削边。19.40–20.73 秒转正，21.31–22.63 秒头向右并前进，显示「鳜鱼」 | 23.97–25.30 秒仅「…」，打开原图后 28.62–30.89 秒仍无「鱼境」 | 31.09 秒浅色空屏，31.19 秒有文字无主图，31.29 秒见双鱼原照。首条提示、1 鱼获。一次拍摄一条记录符合当前保存方式 |
| T2-2 草地竖鱼 | 50.48–52.86 秒转平缩小，52.86–55.06 秒向右游，凝字「黑鱼」 | 56.79–57.66、59.40–60.33 秒右上仅「…」。58.54 秒原图可见背鳍和斑点尾，需复核物种 | 60.82 秒保存中，60.96–61.04 秒浅色空屏，61.07 秒先见上一条标题，61.10–62.01 秒双鱼图，2 鱼种、2 鱼获、2 天。新照片时间为 2026-12-23 23:20，先前记录为 2027-01-01 09:49 |

手持鳜鱼能见入口但没有转正。第二段两条主鱼能转正却不见入口。这组交叉证据足以把“朝向判断”和“鱼境可用”分成两条验收项。四个案例只描述这两段录像，不可推算总体成功率。

## 2　先解决保存后回错卡与空屏

**用户看到的结果**　两次第二条保存都在计数变化后显示上一条。T1 从鱼境面保存，T2 从原照面保存。T2 新记录的照片拍摄时间更早，按拍摄时间排序可能把它放在后面。T1 两条同一分钟，亦需检查排序。保留时间排序规则，保存返回时单独定位这次新建的记录。确认数据库写入、可重读、首屏展示分别判定。

**代码核查**

- [保存成功与目标记录](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/app/src/main/java/com/yujian/ai/YujianApp.kt#L3478-L3576) 在写入成功后先置 navigatingFromResult，再关闭 catchSaving，随后准备动画和指定首页记录。[结果按钮状态](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L961-L975) 另行计算保存忙碌状态。T1 按钮复原的首要排查点在这里，未证实实际可以重复提交。
- [HomeAnchor](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/app/src/main/java/com/yujian/ai/ui/home/aquaglass/HomeInteraction.kt#L15-L40) 已保存待选 ID。[首页数据与焦点](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/app/src/main/java/com/yujian/ai/ui/home/aquaglass/AquaGlassHomeScreen.kt#L135-L156) 优先使用本次创建记录。[首页当前卡](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/app/src/main/java/com/yujian/ai/ui/home/aquaglass/HomeRealmScene.kt#L70-L119) 把目标用于 rememberSaveable 初值，展示却取决于独立的当前 id。恢复旧状态、记录迟到或焦点变化后未更新 id 都是可证伪假设。即使锚点拒绝发布旧卡，也要确认屏幕真正切到新卡。
- [入境准备与降级](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/app/src/main/java/com/yujian/ai/YujianApp.kt#L3549-L3566) 对未准备好、不可播放、减动或翻面未完成的情况停止入境。[首绘与入境完成](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/app/src/main/java/com/yujian/ai/ui/home/aquaglass/HomeRealmScene.kt#L329-L356) 还依赖目标匹配与实际绘制。T1 草鱼可在首页出现，但这次从鱼境保存时未见连续入境。不能用手动重播成功抵销。

**最小修复和验证**

1. 每次保存为本次请求记录匿名标识，关联目标、当前选中、首帧真实绘制的记录和照片版本。并记下来源面、列表首次含目标的时刻、停止原因、是否减动。仅在测试构建输出短期别名和相对毫秒，避免写入用户原图、地点和凭据。
2. 若目标存在而当前仍旧，按新请求显式选中它一次。若目标未到，保留本次照片并补入已提交的记录直到正式列表接管。首次实绘匹配后清除该请求。用户主动切卡、离开或切账号应废弃旧请求。正常详情返回保留浏览位置。
3. 将“已提交，等待展示”与“可再次保存”区分，预防闪回按钮。降级到静态新图也必须保留原图和标题到新卡首帧，不能把入境失败当作保存失败或重新写库。
4. 回归同时覆盖同一分钟两条、倒序导入旧照片，分别从原照、鱼境保存，增加单击与快速连点。验每次只增一条，首张主图与该次目标一致，零旧图、零空主图、零误重提，强停重开可读。无鱼境场景也要落在新图。另验「保存并补充」进详情及退回，不共用首页选卡结论。

## 3　再解决鱼境入口与档案恢复

**入口为何可能消失**　[演出向结果交接](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanRevealScene.kt#L1375-L1413) 和 [独立资源交付](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/FishScanResultHandoff.kt#L112-L137) 都会检查素材资格。演出中有分离图，不能证明已经交付可用资源。[素材校验](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmBase.kt#L94-L141) 涉及归属、尺寸、排除像素及原生连通性。[结果页取资源](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L429-L441) 再匹配当前识别身份，[控制入口](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L1418-L1436) 还会受页面状态影响。T2 缺入口的判定主要取保存前、非查看器状态，且关闭查看器后仍缺失。

**首页为何可能少一条**　T1 在 62.1–64.1 秒打开「我的鱼境」，只看到草鱼。[鱼境选择列表](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/app/src/main/java/com/yujian/ai/ui/home/aquaglass/HomeRealmScene.kt#L528-L561) 只列成功恢复并匹配场景的记录。[恢复和头尾推断](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/HomeRealmBody.kt#L20-L92) 即便读到存档，也可能因比例、头向或形态不满足而返回空。不能从一行列表推断另一条记录已删除。面板标题紧贴左边、下方大面积为空，也可独立改进。

**定位方法**　用同一张原照片贯穿检测、主实例、隔离、封存、交付、入口、提交、绑定、冷读和首页显示。每阶段只记录结果、拒绝原因和关联标识。先找第一处从成功变为失败的阶段。

| 首个异常 | 优先处理 | 验收 |
|---|---|---|
| 有分离图，封存失败 | 查看分量、污染、原图及遮罩归属。双鱼只在接触区重算主鱼边界，保留另一条为排除区 | 无邻鱼偷入、无直切腹部，原图不变 |
| 封存成功，结果没收到 | 核对版本、交付登记、清理时点和延迟回调。绑定当前尝试，拒绝旧回调 | 可用素材稳定出现入口，看原图返回仍可翻面 |
| 结果可进，保存或重开后缺失 | 分开记录准备、记录绑定、场景匹配、恢复和方向降级 | 同档原图与鱼境一致。失败有明确内部原因，不用历史鱼体代替 |
| 缺可靠素材 | 保留原照、编辑和保存，允许符合条件的本地修复 | 不强开空白入口，不伪造鱼体，不让恢复失败阻塞保存 |

双鱼同时出现时，本轮只证实提取了一条主鱼。左右各指定一次主鱼并交换输入位置，确认选择与像素归属。是否增加双鱼同游或一次新增两条，属于独立产品决策，不混入此修复。

## 4　姿态、物种与视觉

### 手持鳜鱼横漂

[方向融合](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/PhotoPose.kt#L26-L42) 遇到头向证据冲突可能返回空，背腹证据冲突可仅保留头向。[路线选择](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/RealmMaster.kt#L367-L392) 在无方向时可进入 CURRENT，转正条件不足时还会尝试 STRAIGHT，失败也可回到 CURRENT。T1 与保留原始姿态随流移动的现象相符，真实运行分支要用日志确认。不能仅凭画面断言鱼头被识反。

- 用 T1 手持鳜鱼与 T2 两条成功转正样本交叉对照。记录头尾向量、眼和尾柄证据、背腹投票、旋转拒绝原因、实际路线、逐帧躯干位置和屏幕可见头向。保留原始证据，显示决策单独存档。
- 头向可靠而背腹不稳时，在受约束的角度候选中选能保留背腹关系、能前进的姿态。若原路空间不足，先缩小再重新计算安全短弧。方向仍不明时继续自然随流且不伪造转正，单计降级。禁止按鱼种、文件名或原始竖图方向写死旋转方向。
- 识别演出按实际可见时段判，分开计算缩放、转正和前游。用躯干位移与可见头向的点积确认推进，横漂不能计为正向游动。结果和详情另录完整 20 秒、32 秒，首稳后 4 秒复核既有 ≥20% 屏宽的推进目标和接管回跳。本次草鱼 B 面片段不够覆盖完整循环。

### 草地鱼疑似错分

T2 55.06 秒凝字和结果均显示「黑鱼」。58.54 秒原图的体型、背鳍和尾斑值得按鳜类候选复核。未取得原图准确标签及推理记录，保留“疑似”判定。先用原文件校验目标框是否纳入鱼竿及草地，对照原生产裁剪与主鱼区域的候选前三名、分数差和类别映射，再核对揭晓、结果与存档。不要据一张图调整全局阈值或强制改名。

### 翻面与首页视觉

| 观察 | 源码线索与修复建议 |
|---|---|
| T1 42.86→43.22 秒从原照翻面，顶部突然出现「识别结果」，待补充数值改成粗斜体，表单与按钮发生位移。进入鱼境后草鱼名部分压在浅岩石上 | [正面内容切换](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L1305-L1316) 在翻动时撤下 frontPhoto，顶栏也分支渲染。先对齐原照和鱼境共用的标题、表单字体、单位、行高和底部安全区，翻面只切换上方图像。页内焦点、键盘和保存状态保持不变 |
| T1 46.94 秒鱼下方有轮廓分明的第二个暗鱼形，水中有规则网纹 | [绘制顺序](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/PondRenderer.kt#L169-L191) 有独立倒影和阴影。[投影位移](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/PondShaders.kt#L54-L60) 和 [着色](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/PondShaders.kt#L77-L82) 对鱼形做偏移和暗化。先仅关阴影对拍，再分别关水纹检查网纹来源。优先降低不透明度、软化边缘、随深度改变偏移。不要同时重做鱼材质和路线 |
| T1 52.4–57.4、65.7–70.9 秒单鱼近景约占八成屏宽，逼近左边再压窄转身。能转向，但最窄处侧身难辨 | 首页单鱼单独评估是否提前入弯、保留厚度及边距。不要把结果页体长阈值照搬到首页。面板用内容高度、水平内边距和底部安全区，一条时避免空半屏 |
| T2 24.76→25.30、56.79→57.66 秒先有表单，再补出较深的水光和亮线 | 对比结果首帧与稳定帧。渐亮可保留，鱼名区域首帧需要足够的暗底，避免短暂白字压亮底。识别阶段四角贴合、彩色汇聚点、快门双波、双鱼凝字可见，保留作为回归项 |

## 5　为何多轮通过部分检查仍会漏问题

[R020](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/harness/reports/MAIN_CLOSURE_09/R020.md) 验到了草鱼原照保存和入境。[R024](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/harness/reports/MAIN_CLOSURE_09/R024.md) 在模拟器成功翻面并冷读双鳜鱼。[R033](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/harness/reports/MAIN_CLOSURE_09/R033.md) 用既有片段复算稳态推进。[R035](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/harness/reports/MAIN_CLOSURE_09/R035.md) 验证了手动重播、部分详情与导航行为。它们各自有价值，但无法回答本次两个关键问题，即连续保存第二条后第一帧展示谁，以及每一个已游过的主鱼能否在结果、归档和重开后继续使用。不同图片、包、入口、运行环境和观测时段不能拼成同一条成功记录。

**建议下一轮执行顺序**　先锁定候选包与四张原图，复现并记录首个分歧。先修保存选卡和空屏，再修鱼境交付与恢复，再修手持姿态。翻面视觉与分类单独验证，避免与前三项互相干扰。逐项保留一次自测、一次针对性修复和一次回归的证据。记录源码 SHA、安装包摘要、设备、样本、预期、实测、失败原因和视频时间。无法重放原图或无法取得日志的项列待证，禁止把录屏截图冒充原始输入。

**本次未覆盖**　鱼获详情真正进退场、保存并补充、长度重量编辑、定位权限、系统返回手势、强停恢复、长时间巡游与多鱼共游。T1「鱼获详情」是首页入口，T2 的全屏照片为查看器，二者都不能签收详情专项。
