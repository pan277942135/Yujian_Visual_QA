# 渔见 AI｜鱼体游动 R2《回身见光》

**REALM_SWIM_FIX_08.1 · 视觉冻结与增量开发方案**

先读 [开发方案](PLAN.md)。[下载交互路线图](Yujian_Swim_R2_DevPlan.html) 后可离线拖动正面与俯视视角。开发只在 `pan277942135/Yujian_App_Aistudio` 当时最新 main 上按用户下发的指令进行。本目录为设计与验收资源，没有应用变更。

## 交接内容

| 文件 | 用法 |
|---|---|
| [PLAN.md](PLAN.md) | 08 四个失败项的首错、修复顺序、三页动作、生产适配、验收与交付边界 |
| [Routes.json](Routes.json) | 冻结原件的名称、长度和 SHA-256，43 个路线结点、19 个展开高度、两套鱼体节奏、光效与响应时间 |
| [reference.py](reference.py) | 生成和比对未适配屏幕的标量轨迹。仅标准库，无网络访问，不写入应用 |
| [Main.tsv](Main.tsv) | 40 份 Android 审阅快照索引。只改列出的职责和必要新增项，不能整文件替换 |
| [Carryover.tsv](Carryover.tsv) | 原 08 两轮 36 个编号与新方案的对应关系，原判定不覆盖 |
| [Cases.tsv](Cases.tsv) | 19 个专题验证项，真实路径、受控故障及相邻保护分栏 |
| [Frames.empty.tsv](Frames.empty.tsv) 和 [Results.empty.tsv](Results.empty.tsv) | 拷贝到本次证据目录再填写。输入模板不改动，禁止把设计参数填成设备结果 |
| [START.txt](START.txt) | 用户下发后使用的一句话指令 |
| [SHA256SUMS](SHA256SUMS) | 本目录签收校验，不包含自身 |

## 快速校验

在本目录运行 `sha256sum -c SHA256SUMS` 和 `python3 reference.py`。需要向量时运行 `python3 reference.py --csv /tmp/yujian-r2-reference.csv`，目标必须是新文件。读取 Android 正式采样器导出的标准画幅数据时使用 `python3 reference.py --compare /tmp/yujian-android-projection.csv`。数值参考只负责未裁切的躯干轨迹，不证明头向识别、鱼体分离、Android 画面或性能通过。

- [08 原版测试输入](https://github.com/pan277942135/Yujian_Visual_QA/tree/8e0420f3259b73a7e83f7e3ddb5cb8ae229e4a10/REALM_SWIM_FIX_08/samples)和 [08 运动校验工具](https://github.com/pan277942135/Yujian_Visual_QA/tree/8e0420f3259b73a7e83f7e3ddb5cb8ae229e4a10/REALM_SWIM_FIX_08/tools)继续使用，保留样本来源区别。
- 含实拍人物的冻结原件保存在用户的 `Yujian_Swim_R2_Frozen.zip`，其中 `frozen/` 是 HTML、视频及原始说明，`reference/` 是 30 Hz 表格。随包执行 `python3 reference.py --check-media ../frozen` 可校验原件。仅从公共资料启动时可以完成数值与源码工作，不能把路线图签成原片视觉复验。
- 以原始交互稿判断发力、转身、鳞光、尾流和触水的观感，详见方案第 01 节。验收不用演示层替代 APK。CI 失败说明是审阅时的历史快照，不是对未来构建的结论。
