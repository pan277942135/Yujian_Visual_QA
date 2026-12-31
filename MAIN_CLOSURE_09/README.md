# 渔见 AI｜MAIN_CLOSURE_09

**一个连续执行的多轮任务**　每轮自主选取可验证的关键问题，实际修改、定向验证、直接推 Main、记录成败，CI 后台按 SHA 回收。无需每轮等待确认。

**[Codex 从 START.md 启动](START.md)**

|文件|使用场景|
|---|---|
|[Tasks.tsv](Tasks.tsv) · [Acceptance.md](Acceptance.md)|15 项工作、先后依赖、改动边界、可量化判据和同包联验|
|[History.tsv](History.tsv)|11 份专项、266 条末轮原判、27 条失败逐条关联|
|[Cases08_1.tsv](Cases08_1.tsv)|三页游动 19 项独立验收矩阵，原资源取自 08.1|
|[Sources.tsv](Sources.tsv) · [Code.tsv](Code.tsv)|18 组固定合同和证据入口、源码及测试路径。只作定位，生产开发使用动态 Main|
|[Receipts.md](Receipts.md) · [track.py](track.py) · [test_track.py](test_track.py)|可选的逐轮脱敏回执、提交核对、CI 归档及本地工具测试|
|[SHA256SUMS](SHA256SUMS)|本目录完整性核验。在目录中运行 `sha256sum -c SHA256SUMS`|

签发基于 2026 年 12 月 31 日项目审视。签发或读取这些文件不代表已经运行生产任务。真实验收状态以最新主干与证据为准。
