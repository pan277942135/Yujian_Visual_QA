# RESULT_FIX_01 开发资料

唯一执行合同为 [Contract.md](Contract.md)。先核对 [Audit.md](Audit.md)、[Verification.md](Verification.md) 和 [40组用例](cases.csv)。本包无产品代码、私照与原始用户录屏。资料基于 2026-12-29 上海时间的审查点。

|路径|用途|
|---|---|
|reference/result-1.webp|s=0 原型冻结对照。来自同一 QA 仓已发布的 FLOW_R1/Yujian_FLOW_R1_Kit.zip 内 reference/frames/result-1.webp，原包 SHA-256 为 1a0a64388c410f76f7d79b615d143a3a474bc34c7957a99915b4c0cc5bd3ba08|
|reference/frozen.json|v51 的五张图摘要、R3 与关联 Demo 摘要、同仓原型分卷清单和固定提交。另四视图仅登记，不重复分发站点资源|
|reference/main.json|Android 审查基线、相关文件 Git blob 与中午对照版本。定位后以执行时最新主线为准|
|evidence/|匿名历史时间轴、场景与量化测点。具体地址、照片和私有视频不进入公开仓|
|plans/|开工前核对的40组初始计划与隔离输入样例。不得覆盖已存在的累计台账|
|templates/|中文报告、跨轮台账、设备证据与测量输入模板。空白不代表通过|
|tools/|只读还原既有公开 Demo 和分析数值的 Python 3 小工具。详见 [说明](tools/README.md)|

## 固定引用

以下归档用于核对标准和并行工作边界，只读，不执行其中历史启动指令。

- [R27 接管和分流](https://github.com/pan277942135/Yujian_Visual_QA/blob/08d6f8c6c0482e568397a70236f1845e587272d6/CAPTURE_R27/Contract.md)
- [RF-01 选种、重拍与反馈](https://github.com/pan277942135/Yujian_Visual_QA/blob/08d6f8c6c0482e568397a70236f1845e587272d6/RF-01/Yujian_Result_Feedback_Contract.md)
- [FLOW_R1 连续交接和保存](https://github.com/pan277942135/Yujian_Visual_QA/blob/08d6f8c6c0482e568397a70236f1845e587272d6/FLOW_R1/Contract.md)
- [FLOW_R2 主线接口](https://github.com/pan277942135/Yujian_Visual_QA/blob/08d6f8c6c0482e568397a70236f1845e587272d6/FLOW_R2/Contract.md)
- [识鱼与 Main 交接](https://github.com/pan277942135/Yujian_Visual_QA/blob/08d6f8c6c0482e568397a70236f1845e587272d6/CAPTURE_R27_BRANCH_01/MAIN.txt)

先做 `sha256sum -c SHA256SUMS`。从本包外层直接阅读时，reference、evidence、plans、templates、tools 等目录均在同版 ZIP 内。
