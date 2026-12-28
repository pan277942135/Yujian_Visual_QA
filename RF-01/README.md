# 渔见 AI · RF-01

2026-12-28 用户已确认冻结未发现鱼 R1、照片不清晰 R1、全局提示与确认 R1（11 组、162 个场景、20 种提示类型）。

本目录供原 Main 开发 Codex 在排队轮到本单时使用。提交资料不触发 Android 开发。

- [启动指令](CODEX_START.txt) 与 [开发合同](Yujian_Result_Feedback_Contract.md)
- [原始 ZIP 的四个无损分卷](parts/) 和 [逐卷校验值](PARTS.sha256)
- [整包校验值](SHA256SUMS) 与 [还原脚本](restore.py)

保留目录结构，在仓外使用 Python 3 运行 `python3 RF-01/restore.py ./rf01-work`。脚本校验四个分卷、ZIP、204 个条目及合同一致性，写出原始的 `Yujian_RF01_Kit.zip`，不会覆盖内容不同的同名文件。解压后打开 `INDEX.html` 浏览。原型冻结范围和后续 Android 基线以合同约定为准。
