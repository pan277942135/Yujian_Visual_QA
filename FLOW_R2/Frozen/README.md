# 渔见 AI｜FLOW_R1

[开发合同](Contract.md)　[反馈与复审对应表](Coverage.csv)　[启动指令](CODEX_START.txt)　[原型中心补充页](https://yujian-prototype-lab.pan277942135.chatgpt.site/flow-r1.html)

使用此版本的整个 FLOW_R1 目录。GitHub 单个核心 ZIP 不包含另外 9 份原型、尾光、游鱼及放鱼入境的配套分卷。将完整目录放到产品仓外，保留层级，使用 Python 3.9 或更新版本执行 python3 restore.py。首次还原至 restored，指定其他空路径用 --out。无需安装依赖或运行任何旧任务。

| 位置 | 内容 |
|---|---|
| Contract.md | 含识鱼、游动、交接与界面、账号隐私四章，覆盖 01–24 和 T01–16 |
| Coverage.csv | 每条关联的生产检查与独立复验，05 为 04 的参照 |
| Yujian_FLOW_R1_Kit.zip | 主合同、离线补充页、详情 A+C、21 张设计对照图、抽取算法、时序、画幅、分支、保存与校验工具 |
| prototypes | 9 份可离线打开的设计演示，分成 14 卷，版本对应中心 2026.12.28-19 |
| upstream | 直接复用 Yujian_Visual_QA 的 18 个版本化原件，包括 HG22、TL24、POND、V13.1 算法与第 04 节约束 |
| restored/kit | 核心包展开位置，详见 README.md |
| restored/masters | Prototypes、TL24、POND、V131、HG22 五个参考目录 |

9 个原型版本的原始摘要与随包摘要写在还原后的 masters/Prototypes/versions.json，4 份含地点的样例已泛化。设计预览中的个人信息均为既有演示数据。旧布局、演示时长或测试开关与主合同冲突时采用主合同。原型补充 R1 待评审，原冻结状态不变。包内无个人真机截屏、录屏或生产日志。校验器仅核资料一致性和轨迹结构。未进行 Android 开发、构建、运行或真机验收。
