# 渔见 · UIUX_1229

**2026-12-29 · Android Main 增量交付 · BASIC_PUSH**

首次体验 OOB R2.3「鱼线与浮漂精细优化」已按用户确认冻结。设计、交互和原始文件摘要已登记。当前交付用于原 Main Codex 接续开发，尚未执行 Android 产品修改或设备验收。

|设计|本次确定的内容|
|---|---|
|产品名「渔见」|从系统安装和桌面到应用内统一使用两字产品名|
|B「一眼映月」R1.4.1|双角取景、单一暖月、湖上薄雾与水面流金|
|启动与首页 R2.2「星月同汇」|星光与暖月汇向同一朝阳，再引光至空首页或有鱼获首页的快门|
|OOB R2.3「第一次上鱼」|选鱼、自动匹配水境、真实漂相、用户起竿、原位拍照、原景识鱼、同一张照片落入示例卡|

## 使用顺序

1. 以用户下发的同一 GitHub 提交内 START.txt 为入口。获取同目录 Yujian_UIUX_1229_Kit.zip 和 SHA256SUMS，校验后在主仓外解压。
2. 阅读 [开发合同](Contract.md)、[代码审查与接入点](Audit.md)、[资源和动作参数](Resources.md) 与 [基本验证和结束条件](Verification.md)。[用例矩阵](Cases.csv) 覆盖静态检查、主机侧逻辑及另行安排的设备观察点。
3. 开发时跟随 `pan277942135/Yujian_App_Aistudio` 最新 origin/main。审查时的 7c780fe 已含 RESULT_FIX_01。实际执行时再次核对，保留后续变更。只在最新实现上补缺口。
4. 只做代码、本地资源与必要基本检查。普通推送 Android main 后确认本次 CI 已创建即停。禁止模拟器、设备测试、等待 CI 完成或拉取构建产物。

## 交付文件

- GitHub 目录内有启动入口、合同、ZIP、公开版 Demos、全程视频和浮漂对比。ZIP 内含必要代码参照、19 个关键画面、26 个素材、动作采样及两项离线校验工具。无需联网播放或访问私有站点才能开发。
- 公开版交互 Demo 已用无人物示例替换内嵌实拍样本。动画函数保持原样。浮漂视频右侧为 R2.3，左侧只作对比。原件与公开版摘要在 Freeze.json，包内资产清单在 Assets.json。
- 核对顺序为 `python3 tools/check.py`，再按合同在主仓 fetch 和准入后执行 `python3 tools/preflight.py /path/to/Yujian_App_Aistudio`。后者只读比较已获取的本地 Git 引用，不代替仓规验证。
- 启动与 Logo 的历史视觉入口为 [原型中心 · 星月同汇](https://yujian-prototype-lab.pan277942135.chatgpt.site/#/review/startup/R2.2?run=play) 和 [原型中心 · 一眼映月](https://yujian-prototype-lab.pan277942135.chatgpt.site/#/review/logo/R1.4.1?view=single&s=0)。本次交付的不可变参照为入口指向的同一 GitHub 提交。
