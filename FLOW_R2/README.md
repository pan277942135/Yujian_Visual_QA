# 渔见 AI｜FLOW_R2 识鱼全链路根治与真实业务闭环

[共同合同](Contract.md) · [Android Main 专项](Main.md) · [视觉交互专项](Visual.md) · [操作手册](Runbook.md) · [59 项任务](cases59.csv) · [28 项阻塞](blocked28.csv) · [写集](files.csv)

开两个 Codex 窗口分别执行 [MAIN_START.md](MAIN_START.md) 与 [VISUAL_START.md](VISUAL_START.md)。推荐同机同用户、两个隔离目录，允许同时开始。原后端由负责人单独处理。新五轮由 Main 统一计数，开发包本身不启动设备或修改产品仓。

## 资源还原

优先读取本次提交中的 [restore.py](restore.py)，使用 Python 3.9+ 直接运行 `python3 restore.py --ref 本次QA提交的40位SHA --out 全新私有目录`。固定 SHA 从指令的 GitHub 永久链接读取。也可在本目录所有文件齐备时使用 `--offline --out 全新私有目录`。恢复脚本会先核验文件。

| 内容 | 交付位置 |
|---|---|
| 开发合同、两专项、可执行核对工具、候选补丁、三轮台账、交接与诊断 | [Yujian_FLOW_R2_Kit.zip](Yujian_FLOW_R2_Kit.zip) |
| 原脱敏包、两段录像与54项校验记录 | [FLOW_R1_DEV5_evidence.zip](FLOW_R1_DEV5_evidence.zip) |
| 9份离线原型、21张设计帧、详情AC1、HG22、TL24、POND、V13.1、原始规格与分卷 | [Frozen](Frozen/) 下完整复用，保留原 SHA |
| 归档索引 | [SHA256SUMS](SHA256SUMS) |
| 打开还原目录 Review.html | 历史录像定位及原型入口 |

仅解压核心 ZIP 不含外置大媒体与完整原型。还原脚本自动补齐。外层的手册和表与核心 ZIP 同版。Frozen 及 history 下的旧任务说明、执行模式和测试状态仅作参考。

## 还原目录

- `history/` 11 件历史附件，`evidence/` 为脱敏证据展开目录，`frozen/` 为固定原件。
- `design/kit/reference/` 是视觉对照和关键帧，`design/masters/` 含 Prototypes、TL24、POND、V131、HG22。
- `spec/` 含继承关系、分工、原风险与执行表。`forms/` 均为空白录入表或原始问题种子。`tools/` 含候选还原与补丁交接、台账链校验、轨迹与保存断言检查。

资源校验、历史复盘及示例自测不能替代新候选实测。公开目录仅存已公开的历史材料、开发要求和工具，不存新用户数据。
