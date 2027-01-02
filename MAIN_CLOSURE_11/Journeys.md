# 生产增量、反例与相邻回归

文件路径按 baseline/Source.tsv 重定位，行号仅对应 a2fdcea。优先查实际调用和最近改动，单一故障只改最早出错的所有者。用真实入口先复现；必要测试钩子只放测试源集。下列与原表并集执行，不允许为增加通过率只跑成功路径。

## S1　保存、回卡、归档

从 YujianApp、RecognitionResultScreen.save、CatchRepository、SavedPhotoFlight、HomeRealmState、HomeRealmScene、RealmMaster/Archive/Recovery、RealmShoal 串起生命周期。跟踪 owner 别名 → session/attempt → draft → clientKey → committed recordId → photoRevision → realmRevision → 当前可见页/绑定页/可点击页 → 列表/详情 → 冷开。各步写单调时间与失效原因，不记录原图或身份原值。

- 延用 CL10 C03–C11、S01–03、R01–03、X02–05。隔离游客旧库先记总数及逐条摘要。F1 竖持鳜鱼 A 连续输入 1、8、Next、1、.、6、完成，双击保存；F2 同分钟草鱼 B 停 20 秒再保存；反向 F1 B→F2 A→F5 B。独立空间 F3 双鱼左右主选、查看器返回、F4 逆序，保存与保存并补充分开测。同秒同名、并非列表首条、同图新尝试、手动离开、旧回调迟到、慢解码、失败重试、提交状态未知、后台重建各有正反例。新尝试可新增，重试先按本次键核实，不能吞单、重复写、靠重排列表制造正确首卡。首次可见、首次可交互、落定与详情分别核 ID 及实际内容。禁止拿最终页正确抵消中间空底。
- 目标未就绪保留同归属可见源，只有同版本有效绘制回执能接管。过期、跨用户、删除后的回调不能写。合格的迟到素材只补该记录，不抢焦点、不重排当前原照、不补播入境。真实结果可播后逐条验证首页、选择器、详情、强停冷开，前后档案主体/场景/记录一致。受控注入 stage、bind、seal、删除、损坏、旧档、离线、换主和换版；无合法体回本条原照，不造入口、不弹恢复按钮。故障注入仅限隔离副本，补测普通入口，保留旧档摘要。
- F1/F2 取合同仓 AISTUDIO_MAIN_CLOSURE_10/fixtures 的 mandarin.webp 和 grass.webp。若不是同一原件需标记。pair-screen.jpg、ground-view.jpg 只作代理；F3/F4 原件、主实例交界标注和可信鱼种、F5 竖持黄骨鱼原片与视频按授权从私有证据定位。缺失时先做其余反例；明确缺哪一张、哪个动作和哪项真值。不得公开新增私有样本。

## S2　C04 / X09　保存离场至新鱼入境

沿 SavedPhotoFlight → RealmDeparture/RealmCanvas → RealmMotion.lane/leap/join → RealmWater → RealmWorld 追最后源帧和第一目标帧。R040 已有配对轨道、旧层合成和标题独立绘制。禁止盲目重复改过的方向或淡出时长。现有输入不变，分别记录鱼嘴/躯干/尾、世界速度、相机变换后速度、实际屏幕位移、角度、裁区、背景 ID、alpha、标题 bounds 和水花事件。双击、重播、延迟、失败、后台、减动、明暗、结果 A/B 都覆盖。

1. 给源、桥、目标各一个可见性所有者。源保留至同版目标已呈现；叠层只能有一个主鱼。对比相邻帧三点的位置、比例、方向、相机偏移变化；查左右支路是否二次镜像、坐标单位重复乘密度、时钟归零或旧值覆盖。必要时从已提交变换与一阶速度平滑接曲线，维持原触水、时长与路线约束。静态原照兜底不等超时强补动效。
2. 旧背景和新背景独立于鱼层和标题。查首个不透明目标、旧层撤销顺序、透明混合重复、黑底与亮度变化，防全屏离屏层多次相乘。标题按真实字形外延、铅笔与金线联合边界合成，不能随主图硬裁。保留原表单反馈。统计固定背景 ROI 相邻帧变化，与母版同窗比，禁止整片背景闪切、矩形硬边、空帧和重影。
3. 对相同时刻实际交接，锚点差 ≤2 物理 px、轴长差 ≤1% 画布宽、角差 ≤3°，全程没有额外反向跳动与突放，四触水一次落定，7.2s 后继续原时钟。无法同步时标缺证，严禁凭公式替代画面。A/B 两条路径分别验证唯一记录和落卡。

## D1　结果页与输入

RecognitionResultScreen、ResultSurface、ResultControls04、ResultOptics04、InkSpeciesTitle 与 PondView。以 [R26.2-R3](https://yujian-prototype-lab.pan277942135.chatgpt.site/#/review/result/R26.2-R3?view=single&s=0) 及 RESULT_IMMERSIVE_FIX_04/reference/Result04.site.avif 为准。检查全屏安全区、标题、单位、待补充、柔性水光、分割边缘、地点和时间、手记、按钮。禁越界硬切、白矩形、背景盖字、网格露出或复制一份透明假表单。

- 保留 R040 限定 AndroidView 可触区和 R041 IME 提升时的实表单层级。明暗同景，短名、长名、极限输入与修改鱼名；A/B/A 三轮、半翻取消、打开原图回退、键盘升降及系统返回。检查三真实编辑框与两保存动作、合并及未合并语义树、读屏、点击坐标和焦点，同步裁剪、合成与层级。长名先保障可读与编辑入口，按原型容器布局，不能简单缩小整页。
- 用字段语义定位并先读确认焦点。逐键核 selection 1→2、1→2→3，小数中间态、替换、清空、重组、无效零值拦截和自动聚焦；改 0.6 跨面输入 18，不能误写手记。另测标准 18 cm / 1.6 kg 双击、完整入档和重开。检查负值、分隔符、越界及错误后恢复，不改原验证业务。原照和鱼境相同表单锚点不漂移，IME 升降按相同状态比较。

## D2　详情 05.1

对照 [R28-B.1](https://yujian-prototype-lab.pan277942135.chatgpt.site/#/review/detail/R28-B.1?view=pair&s=0%2C1)、DETAIL_IMMERSIVE_FIX_05.1/reference 的 A/B 和 Result04.site.avif。按 matrix/Detail051.tsv 全 28 行核对。YujianApp、CatchDetailTransition、FishRecordDetailScreen、DetailPhoto05、DetailFacts05、DetailOptics05 先查源图复用、主线程 decode、布局重复、首可见反馈及水膜接续。

- 普通首页、列表、保存并补充三入口；鳜鱼和草鱼相同条目各冷开/热开各五次。冷开清进程不清档。逐次列点击、受理、首个用户可见反馈、源开始移动、目标首绘、接管、稳定、退场和释放，P50/P95/最差值，受理至实际反馈 ≤100ms，首绘与详情完整可用时延分开。不要用日志先打点、不可见占位或延长动画取巧。先复用合法源画面，异步准备目标，不阻塞首次反馈。首差落到实际线程、阶段和帧。
- 双锚、边缘、进退方向、旧背景水光、真实中间帧和接管前后各 300ms。记忆区只补实际遮挡量，避免接管后滚至项首导致 56px 或分两段上移。360×740dp 字号 1.0/1.3、长地点和分钟、长手记、附件、顶底安全区。25%/65% 系统手势取消及完成分别取证，实际返回不能算取消。快退、连点、切条、编辑、查看器、减动后同 ID 同面同位置，释放一次，不触发新鱼入境。

## P　保护验证及已授权缺陷修复

1. [R27](https://yujian-prototype-lab.pan277942135.chatgpt.site/#/review/capture/R27?view=single&s=0) 取 CAPTURE_R27 和 CAPTURE_LIGHT_FIX_03。相机、相册、长竖横方、EXIF、亮暗；检查满框圆角同裁区、主体安全、四边多色光点汇聚到真实目标、三套随机背景 A/B/C 每次识别稳定、下沿与水波相接。不得为视觉改推理输入。相同业务入口分别覆盖三款，测试固定种子不得进入生产。
2. SHUTTER_MOTION_FIX_06/reference 的 R1、R1_1、R1_2 与 track.tsv、frames.tsv。首页、相机、拍后呼吸和折射双波连续；引光、流化解体、双鱼先慢后快凝字、庆祝、进入结果。按冻结时间表和节奏看提前结束、漏层、重启、跳闪、遮挡及降动效。保护现有识别等待与保存时钟。
3. LOCATION_FIX_07/reference/ref/Yujian_Location_R3.1.html。RecognitionLocationPicker、PlaceMapHost、RecognitionLocationSearch 和结果屏 locationJob。正式签名 QA 验地图、POI、搜索回填、精确/大致、60 秒内关开、拒绝、服务关闭、弱网、授权改变、取消重试及两次实拍。记录 request/revision、provider、点的新鲜度和各段耗时，区分 FIX_TIMEOUT 与 REVERSE_TIMEOUT。R041 取点 8 秒、总预算 12 秒；先诊断 fresh 拒绝、老请求覆盖、listener 注销和权限降级，禁止直接改长超时、旧坐标伪成功、强要精准或双层权限面板。单层面板可关闭、安全区完整，拒权手填可保存。无坐标或凭据入报告。
4. C07/V04 只复核标签链、错误处理、展示纠正和入档；有可靠真值再区分映射、裁剪链路与模型本身。模型问题原样保留，禁止改模型或分数。Z07 仅使用已授权测试账号与非生产网关，校验登录、双记录、同步、刷新、退出、缓存隔离。无授权保持 BLOCKED 并推进独立任务。保护无鱼、取消、同图重试、游客、旧档恢复及已有 01–08.1 成果。
