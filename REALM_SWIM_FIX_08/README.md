# REALM_SWIM_FIX_08 · Android 开发包

先读 [完整开发合同](Contract.md)，执行入口为 [一行启动指令](START.txt)。本目录和根目录同名 ZIP 为同一版。下载 ZIP 时另取同一 GitHub 提交的 `REALM_SWIM_FIX_08.zip.sha256`，在父目录用 `sha256sum -c REALM_SWIM_FIX_08.zip.sha256`，解压后进入本目录，执行 `python3 tools.py verify`。

|需要确认|随包文件|
|---|---|
|为什么切腹、横移、丢入口|[真机与源码定位](Investigation.md) · [原速脱敏片段](evidence/06-review.mp4) · [历史](History.tsv)|
|如何实装|[主合同](Contract.md) · [Pose R1 移植规则](Pose.md) · [258 路径清单](Source.tsv)|
|复现姿态|[离线界面](pose/R1.html) · [JS 核心](pose/FishPose.js) · [冻结结果](pose/results.json) · [五份同字节夹具](pose/smoke/) · [完整对照](pose/oracle.tsv) · [再生成](pose/replay.cjs)|
|实际输入|[双鳜鱼复现帧](samples/pair-screen.jpg) · [草鱼](samples/grass.webp) · [鳜鱼](samples/mandarin.webp) · [评估粗标](samples/pair-labels.json)|
|保护资产|[五套 V10 双图](V10.tsv) · [识别阶段三底](backgrounds.tsv) · 04 水下纹理摘要在 tools.py。复用应用已有文件，无需增加 APK 资源|
|如何验收|[验收规则](Acceptance.md) · [36 项矩阵](Cases.tsv) · [轨迹输入](evidence/motion.tsv) · [交接记录](evidence/trace.tsv) · [72 行报告模板](report.tsv)|
|怎么直推和核 CI|[交付规程](Delivery.md) · [空轮次台账](ledger.empty.json) · [双 CI 回执](CI.receipt.json)|

## 工具范围

- Python 3 标准库用于 `tools.py`、`tools/compare.py` 和 `tools/motion.py`。多鱼隔离初筛 `tools/pair.py` 另需 NumPy 和 Pillow。`node pose/check.js` 检查反例及行数。离线页面无需安装依赖。可选批量导出用 Node、Playwright 和现有 Chromium，详情见 Pose.md。应用端不依赖这些工具。
- 公开版移除了录屏无关片段、音轨和账号区。双鱼复现帧与浏览器固定栅格源自同一场景，经过不同编码，输入不能混用。两张手持 WebP 沿用此前用户授权公开的测试资产。标注与夹具只供实验，不作训练、上架素材或 APK 资产。
- 此包为开发委托与基线，验收模板全部留空。历史结果、JS 实验、合成自检、应用主仓执行结果各自独立。
