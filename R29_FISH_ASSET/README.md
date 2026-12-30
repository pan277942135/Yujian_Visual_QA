# 渔见 AI｜R29 鱼体成果统一管理、鱼境全流程可用与可靠持久化专项

**冻结执行版 · Android Main · 2026-12-30**

[启动](START.txt) · [增量合同](Contract.md) · [源码与门限](SourceMap.md) · [存储与恢复](Persistence.md) · [验收](Acceptance.md) · [场景](Cases.tsv) · [判定向量](DecisionVectors.tsv) · [空台账](ledger.empty.json) · [自检](check.py)

本目录为 Main Codex 的开发指令和验收输入，未交付 Android 产品改动。唯一产品仓为 [Yujian_App_Aistudio](https://github.com/pan277942135/Yujian_App_Aistudio/tree/main)。基线 05763e8634108fb35d9258a8bc641c6ba7919816 仅供源码定位，执行时追随最新 main。本文档不授予发布、生产账号操作、生产数据迁移或恢复历史停测的权限。

| 用户可见结果 | 判定 |
|---|---|
| R29-01 同一条鱼能进入鱼境 | 可信独立鱼不因历史形态、头向、修补结果或演出时序失去入口 |
| R29-02 保存后仍是这条鱼 | 原照计划与安全基础层各自持久化，同记录重进、强停重开、失败恢复不丢不串 |
| R29-03 同一条鱼保留运动能力 | 能前游则前游，头向不明原地游，禁区不复现，资源异常明确降级 |

在仓外固定同版目录，运行 `sha256sum -c SHA256SUMS` 和 `python3 check.py`。自检只验合同一致性。正式计轮由实时 Main 的脚本负责。所有真实照片、账号标识、日志、录屏、APK、运行台账均留在获准私有环境。
