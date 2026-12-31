# 渔见 AI｜01 识别结果数字输入与保存修复

Android · SAVE_INPUT_FIX_01 · 2026-12-31 · 单轮增量开发合同

[启动](START.txt)　[修改合同](Contract.md)　[源码定位与交叉影响](SourceMap.md)　[精准验收](Acceptance.md)　[用例](Cases.tsv)　[结果记录](Receipt.md)

本轮在 [Yujian_App_Aistudio](https://github.com/pan277942135/Yujian_App_Aistudio) 动态最新 main 修改产品代码。当前目录只交付任务与测试资源。执行者使用原 Android Main Codex，串行集成，同一时间只允许一个专项写同一组件。

| 顺序 | 负责范围 | 交接时必须保留 |
| --- | --- | --- |
| 01 本轮 | 长度、重量、校验、两个保存入口与其直接引起的键盘和提示位置 | 每次输入的文本和选区、纠错后只新增一条、普通保存与补充各自去向 |
| 02 后续单独下发 | 识别取景及真实鱼体前游 | 01 的结果字段生命周期、提交回调和鱼境归属 |
| 03 后续单独下发 | 结果照片、水面和表单衔接 | 01 的输入、按钮安全区、纠错，02 的最终鱼体与接管位置 |
| 待排查 | 地图、照片时间来源、其他新发现 | 只登记，不在本轮换 SDK、改时间策略或重构业务 |

下一项可以同步讨论。后续实际开发前先读上项产品提交和成功／失败记录，按最新 main 重定位差异。若先前成果未推到 main，避免在同一处并行写入。上轮失败保持原状态，不能用下轮成功覆盖。每项单独授权，不自动串行启动下一项。

## 资源

- [ResultMetricParityTest.kt](ResultMetricParityTest.kt) 是可放入 Android 工程的 JUnit 用例，直接调用生产校验器和解析器。只复制必要测试到产品测试源集。
- [ledger.empty.json](ledger.empty.json) 是一次性私有计划模板，与 [Cases.tsv](Cases.tsv) 同 ID。不要用模板覆盖已开始的台账。
- [check.py](check.py) 校验资源一致性与可选的 GitHub Actions 回执。仓外执行 `sha256sum -c SHA256SUMS && python3 check.py`。只验证资料，不代表 Android 测试通过。
- 无需设计切图或新增第三方库。使用本机已授权的普通鱼获照片和隔离测试数据。公开目录不放真机录屏、人物照片、定位、账号、模型输入、运行日志和 APK。
