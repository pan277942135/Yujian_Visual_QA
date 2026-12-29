# RESULT_FIX_01 R2｜代码与基本测试

本次用户授权止于推送 Android main 并确认 Android CI 运行已创建。无需等 CI 结果或 APK。开发由原 Main Codex 手动接续。

- [Contract.md](Contract.md) 保留结果页修复范围和 R26.2-R3 设计约束。
- [Verification.md](Verification.md) 规定本地基本软件检查、触发确认与停止条件。
- [Audit.md](Audit.md) 记录历史问题及主线差异。[cases.csv](cases.csv) 的 40 组设备场景统一延期，不能作为本批必跑项或验收结果。

## ZIP 内资料

reference/result-1.webp 为冻结 s=0 原型图，reference/frozen.json 为原型摘要和来源，reference/main.json 为初审快照。evidence/ 保留脱敏历史观察。inputs.json 仅含脱敏测试输入。templates/RECEIPT.md 是原会话回复示例，不要求写入主仓。

原 R1 的设备轮次计划、录屏工具和逐帧模板均未纳入 R2。历史出处见 [R1 归档](https://github.com/pan277942135/Yujian_Visual_QA/tree/2102263431f83b9f65c35579864c5980d49dd02d/RESULT_FIX_01)。无需下载或执行旧包。

## 固定引用

以下归档用于核对标准和并行工作边界，只读，不执行其中历史启动指令。

- [R27 接管和分流](https://github.com/pan277942135/Yujian_Visual_QA/blob/08d6f8c6c0482e568397a70236f1845e587272d6/CAPTURE_R27/Contract.md)
- [RF-01 选种、重拍与反馈](https://github.com/pan277942135/Yujian_Visual_QA/blob/08d6f8c6c0482e568397a70236f1845e587272d6/RF-01/Yujian_Result_Feedback_Contract.md)
- [FLOW_R1 连续交接和保存](https://github.com/pan277942135/Yujian_Visual_QA/blob/08d6f8c6c0482e568397a70236f1845e587272d6/FLOW_R1/Contract.md)
- [FLOW_R2 主线接口](https://github.com/pan277942135/Yujian_Visual_QA/blob/08d6f8c6c0482e568397a70236f1845e587272d6/FLOW_R2/Contract.md)
- [识鱼与 Main 交接](https://github.com/pan277942135/Yujian_Visual_QA/blob/08d6f8c6c0482e568397a70236f1845e587272d6/CAPTURE_R27_BRANCH_01/MAIN.txt)
