# 渔见 AI · 主鱼游动与首帧构图专项

**CAPTURE_R27_FIX_01　｜　Android Main　｜　2026-12-29　｜　待开发与实测**

|优先级|真机观测|签收目标|
|---|---|---|
|P0-01|三条主鱼均停留在原照，底部快门小鱼和鱼名正常|原鱼从照片中分离，转正、正向前游、非刚体摆尾，用户三图各自可见。危险样本不放行|
|P0-02|三次先有框，随后整图放大|自第一帧可见就使用一种安全构图，直到正式退场或结果交接，切换 0 次|

阅读顺序为 [根因与证据](Audit.md) → [开发合同](Contract.md) → [自测验收](Verification.md) → [工具与资源](Tools.md)。四份文件与 [53 组用例](tests/cases.csv) 共同构成合同，门禁和证据要求累积生效。

核查版本为 [Android aa68466](https://github.com/pan277942135/Yujian_App_Aistudio/commit/aa6846639b579649f6df993ec08ff2c23a6b8a53)。开工先复核最新 main。上轮 12 次高置信成功中有 2 次 SWIM、10 次 PHOTO，动作验收 12 项均为 BLOCKED。拆解独立鱼体拦截、运动和绘制。首帧锁定替代 R1 晚到构图。三次真机精确拒绝码仍待实包逐图复现。

- [真机观察时间表](evidence/device.csv) · [历史逐图复算](evidence/r1.csv) · [52 个源码指纹](evidence/source-index.csv)
- [历史复算脚本](tools/audit.py) · [证据检查器](tools/check.py) · [自测夹具](tests/test_check.py) · [Kotlin 基线诊断](tests/R27BaselineProbe.kt.txt) · [包内自检](tools/verify.py)
- [R27 原型](https://yujian-prototype-lab.pan277942135.chatgpt.site/#/review/capture/R27) · [冻结视觉合同](https://github.com/pan277942135/Yujian_Visual_QA/blob/17a691b1a630e352391d12d1c229639fe46eefe5/CAPTURE_R27/Contract.md) · [上轮增量](https://github.com/pan277942135/Yujian_Visual_QA/blob/d14e1413cc4ea663150f5219ad90a2eb31843ab4/CAPTURE_R27_NATURAL_R1/Contract.md)

本目录交付开发任务和验收材料。当前没有 Android 修改、已验证修复包或新的设备验收结论。公开内容不含用户原片、录屏、标识和原始日志。
