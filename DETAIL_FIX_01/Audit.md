# DETAIL_FIX_01　源码审计与问题映射

## 基线与证据级别

[8c7f890](https://github.com/pan277942135/Yujian_App_Aistudio/commit/8c7f8905c484b0029f13d5c702f8bfda66330c13) 从 f177361 演进，共改 34 个文件。[随后两个提交](https://github.com/pan277942135/Yujian_App_Aistudio/compare/8c7f8905c484b0029f13d5c702f8bfda66330c13...9dd0169969f6e241b91d06e1b032386e5bb7339e) 只涉及 76 个报告目录文件和 2 个状态文件。详情目录在该次产品变化中未改；下述历史观察需要在新的普通候选上确认。`source_blobs.json` 提供 Git 对象索引，可用 `git rev-parse "$BASE:$path"` 核对。文件行号仅用于定位，后续以符号和真实调用为准。

- 四张手机截图均为 694×1536。以下只保留匿名测量。截图不能识别手机安装摘要，不将其标作 8c7f890 实测。四个状态分别是长度编辑、手记输入、整页编辑、详情浏览。
- 之前 [三版组件观察](https://github.com/pan277942135/Yujian_Visual_QA/actions/runs/52459570316) 与 [窄屏及大字](https://github.com/pan277942135/Yujian_Visual_QA/actions/runs/52460264418) 基于 f177361 独立测试宿主。API 35、393×872、160 dpi、Gboard。R1 系统键盘 299 时根窗口 y 从 0 变成 −39，保存顶边从 32 变成 −7。R2 实验数字面板误停在 y=0。R3 标准屏键盘 y=624，347×768 却在 520，对照应在 550。旧实验首个手记样本 IME 读数为 0，补点后 299，另一个大字样本首次已为 299。设备事件与 ADB 截图非同一时刻，须用一次真实点击和连续时序确认，不能断言必需点两次。
- R3 使用公开横向样图时，三个状态的主图区高度按鱼种行位置反推均约 262。横向照片铺宽不能独立决定高度。原型数字态、整页态和手记态对可用空间的需求不同。切勿复制 R2/R3 的固定面板高度、边缘像素条拉伸或只允许缩小的方案。

## 十四项处理表

下表优先级表示本次修复顺序。D01～D14 是缺陷编号，DETAIL-01～10 是中心验收编号，两者分开。源码简称 Screen、Hero、Edit 分别为 FishRecordDetailScreen、FishRecordHeroCard、FishRecordEditSheet。

|编号|观察与定位|修复和验收路径|
|---|---|---|
|D01 · P0|照片仅 x=111…582，共 472 px，左右各 111。Screen 331–340、763、901 将数字键盘目标设为 0.68，并同步缩窄规划宽度与容器，694 × 0.68 可解释其宽度|取消外框缩窄，按高度规划内图和同源背景。用横、竖、贴边主体实测首帧与收起帧。DETAIL-07、VIS-01|
|D02 · P0|Hero 972 在两排字段中间直接调用 editor.pad。Edit 309–338 展开裸文本键及延时滚动|根布局停靠，自绘一套键盘；首键按选区替换，目标切换不重复开合。DETAIL-01、PAD-01|
|D03 · P0|手记出现后顶栏和保存滚出。Screen 890–896、主窗口输入法策略与 Edit 351、427 的焦点滚动需联查|只移动内容必要的距离；日志记录窗口 y、滚动偏移、保存外框、可见与可点。DETAIL-04、IME-01|
|D04 · P0|真机手记外框下沿约 325，键盘上沿约 841，间隙约 516 物理像素。列表 imePadding 与 safeDrawing 底值并用，照片预算也读取下沿。重复预留是重点假设，厂商输入法影响仍待同机确认|先测真实 IME 和父层已消费值，再统一底部遮挡。按同等可视高度比较手记外框，不能直接照搬 px。IME-01、IME-02|
|D05 · P1|Hero 880 起主要复用浏览布局。Screen 1120 起只按是否有 editor 改标题|分清初始 A/C 入口与活动字段；保留同页草稿与锚点。EDIT-01、EDIT-02|
|D06 · P1|Hero.metricCell 约 896–928，缺完整玻璃卡、标签重排、选择和光标反馈。Edit.DeltaEdit.digit 默认追加尾部|按冻结态切换数值、笔标、单位、选区。DETAIL-09、PAD-01、PAD-02|
|D07 · P1|Hero 974–999 编辑仍双列，时间附加换行时区，实际时间列挤成三行|浏览双列，编辑两行，保留真实时间编辑器。DETAIL-03、TIME-01|
|D08 · P1|Screen 1132 固定暗色背景配权重文本，手机 y≈182 呈硬直线|渐变保护标题、主体安全区与对称布局。VIS-01、VIS-02|
|D09 · P1|Screen 1147 编辑保存为普通白色文字|还原浅金胶囊和真实禁用、忙碌状态，单次提交。SAVE-01、VIS-02|
|D10 · P1|Screen 1096 的浏览手记与 Edit.StoryEditor 样式不同，缺完整计数和焦点框|标题、笔、语音、输入框、计数按状态恢复。NOTE-01、NOTE-02|
|D11 · P1|Screen 1165–1174 在 32dp 圆内排版三个字符，手机只见两点。弹层 136/15 已存在|保留尺寸和菜单动作，替换图标并测字体倍率、点击穿透。DETAIL-08、VIS-02|
|D12 · P1|Screen 729–775 与 1230 附近预算测量按浏览结构，内容高度同时受照片比例、预算及滚动影响|按场景预量真实非图内容，分离画布高度与保存裁剪，测鱼名、水缘、手记和记忆坐标。VIS-01、DETAIL-10|
|D13 · P2|Hero.number 去尾零，Edit 119–120 使用 Float.toString。手机 12 与 12.0 切换|本次统一非输入显示，不改数据精度。DETAIL-09、PAD-02|
|D14 · P2|Hero 的 dateTime 另拼时区行|时区在时间编辑器保留可见，时间未修改时 ISO 字符串逐字节不变。TIME-01|

## 当前生产调用与保护范围

1. [YujianApp.kt 2399–2486](https://github.com/pan277942135/Yujian_App_Aistudio/blob/8c7f8905c484b0029f13d5c702f8bfda66330c13/app/src/main/java/com/yujian/ai/YujianApp.kt#L2399) 已提供 onEditRecord、onQuickEdit、rememberRecordEditor、mediaTargetActive、记录及原照身份核对、localCatchOverlays.saveEdit 和 refreshLocalCatch。优先复用。保留记录归属与图片版本校验。application-core 的 CatchLocalOverlayStore.saveEdit 写本地偏好，不能声称完成云端同步。
2. [详情目录](https://github.com/pan277942135/Yujian_App_Aistudio/tree/8c7f8905c484b0029f13d5c702f8bfda66330c13/app/src/main/java/com/yujian/ai/ui/recorddetail) 新增逻辑优先放在本目录。FlowR2VisualAnchor 当前存列表序号和偏移，核对项目增减时的稳定键及面别。FishRecordDetailGeometry 仍有旧分桶，先确认最终 Success 真正采用的 PhotoDisplayPlanner.solveCanonical / solve、ResultFormBudgetSpec 和 DetailFirstScreenBudgetMeasurer，不能只改加载占位。ResultPhotoCompositionStore 及照片授权构图不可重写。编辑时隐藏记忆符合 AC1。
3. [8c7f890 的配置变更](https://github.com/pan277942135/Yujian_App_Aistudio/blob/8c7f8905c484b0029f13d5c702f8bfda66330c13/app/src/main/AndroidManifest.xml#L24) 由 MainActivity 自行处理 orientation、screenSize、smallestScreenSize、uiMode。旋转、分屏、明暗切换会重新测量，不可依赖 Activity 重建刷新旧缓存。保护 YujianApp 的 photoReveal 回执、NaturalFraming、RealmMaster 和 PageMatte 的 V131.presentation 分支，检查普通 Debug 与 Release 的配置差异。不得改全局 Manifest 输入策略解决局部页面问题。
4. RealmGestures 的详情配对判定与全屏策略不同，不能全局替换。FishRecordHeroCard 旋转内部 localT 范围并非实际毫秒。既有 onDismissInput、AboutCatchSection、memory_undo_remove_button、onRemoveMedia、三入口和鱼种图鉴均须回归。保存失败走已有反馈，不能把错误文字叠在鱼头上。
5. 保留 FishRecordDetailRuntimeTest、FishRecordEditSheetRuntimeTest、FishRecordEditTimeTest、FishRecordDetailGeometryTest、FishMemoryActionLayoutTest、FishRecordHeroMediaPolicyTest、DetailViewerSourceTest 等现有覆盖。注意 FishRecordEditSheetRuntimeTest 按位置调用 FishRecordMetadata，第六参是回调。新增参数向后兼容或改为命名调用并核对全部调用点。测试不能靠删断言、隐藏失败或仅渲染假宿主通过。
