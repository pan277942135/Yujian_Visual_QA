# 渔见 AI｜R27 识鱼原照双模式智能展示

**CAPTURE_R27_DUAL_FRAME_R1** · 2026-12-30 · 交付内容为开发与验收合同，Android 产品待 Main 接续。

从 [START.txt](START.txt) 启动，固定这份 QA 目录的交付提交，Android 产品动态跟随 [最新 Main](https://github.com/pan277942135/Yujian_App_Aistudio/tree/main)。本目录不含用户原照或应用安装包。

|资料|用途|
|---|---|
|[Contract.md](Contract.md)|冻结安全满幅与悬浮画框、首帧锁定、外光、卡顿保护和 R28 隔离|
|[SourceMap.md](SourceMap.md)|原型中心 R27、Android 生产路径和旧测试冲突定位|
|[Acceptance.md](Acceptance.md)|三栏对照、6 个定向用例、性能量测、计轮和直接推送要求|
|[geometry.py](geometry.py) · [vectors.csv](vectors.csv)|32 组几何预期与 4096 组离线不变量检查|
|[ledger.empty.json](ledger.empty.json)|首次开工在仓外创建 C 档计划，续接使用原台账|
|[SHA256SUMS](SHA256SUMS)|其余 8 个文件的完整性校验|

首图只选一次。满足安全条件才铺满，普通 3∶4、方图、常规横图分别以有效宽度的 89%、90%、92% 为目标上限。禁止用后到检测结果改变构图。识鱼框在正式交接时退出，结果和详情按各自既有计划绘制。
