# 渔见 AI｜AISTUDIO_MAIN_CLOSURE_10

**双次真机缺陷复现、保存正确落卡、鱼境跨页恢复与鳜鱼正向巡游多轮开发合同**  
2027-01-01　·　AI Studio 执行版　·　Android 主线　·　承接 MAIN_CLOSURE_09 / R035

[先读执行合同](Contract.md) · [逐例验收](Cases.tsv) · [两次真机联合审核](evidence/DualReview.md) · [交付与续跑](Delivery.md) · [配套 ZIP](../AISTUDIO_MAIN_CLOSURE_10.zip)

## 收到任务立即执行

在 **pan277942135/Yujian_App_Aistudio 的最新 main** 中实际修改 Android 代码和对应测试。合同仓只读。先在主仓履行准入、核归属、复现，首个目标是连续第二次保存后正确显示新鱼获，整个接管无空底。再做鱼境全链与竖鳜鱼横漂。有独立工作就继续，无需逐轮提请确认。

- [Contract.md](Contract.md) 决定范围、优先级、修复原则与关闭条件。[Delivery.md](Delivery.md) 规定每轮自测、修复、同包全链路、Push Main 和 CI 终态。两份都是合同正文。
- [Cases.tsv](Cases.tsv) 按 CORE、EXT、FINAL 指定每轮必经、受影响扩展及最终复验。不同包不拼票。新问题即时追加，不得把已有失败删除或改名清零。
- [Evidence.md](Evidence.md) 标明四个输入、七组关键帧及既有门禁。原片不上公共仓。[参考入口](reference/Sources09.tsv) 对应各专项冻结合同。历史资料只作证据，旧启动指令不覆盖本次授权。
- [源码索引](reference/Source.tsv) 对照 20 个生产文件的 31 段实现，含 Git blob 与行号。线上变更后先按符号重定位。历史基线 [R035](reference/Baseline.json) 的 CI 只证明旧提交的构建状态。
- [验收工具](Tools.md) 含离线预检、矩阵初始化、混包与缺证检查、按 SHA 查询 Actions、测试及记录模板。无工具时沿用同口径手工记录，不能卡住独立工作。

## 获取

从 GitHub 合同目录记录实际提交号；用该提交固定读取。解压同级 ZIP 后进入 AISTUDIO_MAIN_CLOSURE_10，或直接使用本目录。若 AI Studio 只支持导入项目，上传 ZIP 作为参考材料并绑定 Android 主仓，**不要把合同目录当成 Android 工程**。对话中截断的文档先读全。外部连接、Git/ADB、真机或密钥缺失时执行 Delivery.md 的受限环境分支。

合同签发只交付开发任务与资源。生产代码、真机验收和发布各自独立记账。
