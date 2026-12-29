# 渔见 AI｜HOME_FIX_01 首页交互修复与液态玻璃高保真还原

**2026-12-29　开发任务包 1.0**　仅由原 Android Main Codex 在 DETAIL_FIX_01 收尾后接续。当前开发基准为含 `2a843f1` 的 `aa68466` 及之后最新主线，接手时再确认。首轮计入，最多三轮。达标与未达标均推送 Android main，同步未达标原因并跟进对应 CI 的普通 Debug APK。保留横照裁切。

[启动文件](START.txt) · [完整配套资源包](Yujian_HOME_FIX_01_Kit.zip) · [SHA-256 校验表](SHA256SUMS)

将 START.txt 的固定提交 Raw 链接交给原 Main Codex。资源包为 4,936,360 字节，内含 63 项校验条目和校验表。

## 阅读与执行顺序

1. [开发合同](Contract.md) 约束交互、材质、鱼体动效及受保护页面。
2. [版本审计与故障定位](Audit.md) 提供原始证据时间戳、源码路径、第一处异常的排查办法和详情交付差异。代码线索不能直接写作已证实根因。
3. [逐帧验收](Verification.md)、[38 组用例](cases.csv)、[关键时刻](motion.csv) 定义交付分母。C03–C06 四项单独判定。
4. [执行与交付](Delivery.md) 约定准入、断点、每轮检查、早停、未达标交付和 CI 产包。先完整读完再开始。
5. ZIP 根目录内 `tools/README.md`、`forms/`、`fixtures.json` 和 `source_blobs.json` 提供工具、初始台账、采样表、私有素材定位和 92 个文件的路径及对象摘要。GitHub 目录外层展示主要文档，完整相对路径以 ZIP 内为准。

## 参照与可追溯性

| 包内目录 | 依据与用途 |
|---|---|
| frozen/r3 | [原型中心 R3](https://yujian-prototype-lab.pan277942135.chatgpt.site/#/review/home/R3?run=play) 的冻结静止及左倾 PNG、几何、光学样例、原始检查表、曲线与背景/快门核对工具。两张图 844×1864，原图摘要见 01_Frozen/freeze.json |
| frozen/R3-06.3.md | R3 原合同玻璃材质段。[原始套件](https://github.com/pan277942135/Yujian_Visual_QA/blob/a91eff021f4b97ac96af8881f212b16a85c81202/Yujian_Home_R3_Shutter_R1_FINAL_Kit.zip) SHA-256 `2aa038a9de35ccce27c25e6fe7454ee97ae2095a3b84872cc15e859d7fcddc9a`。按本单范围摘取，未复制无关背景资源 |
| frozen/hg22 | [鱼鳞流金 R2.2](https://github.com/pan277942135/Yujian_Visual_QA/tree/a91eff021f4b97ac96af8881f212b16a85c81202/HG22) 的原套件，包含 Review.html、gold.js、按毫秒导出的参考曲线、两种参考鱼及 18+8 项检查。原 ZIP Git blob `72b2f2e302ffe8dc70b7665aa5e1bd0a5b1103e5`。同级 HG22-Contract.md 是冻结说明。仅继承视觉与必要行为 |
| history | [公开脱敏报告与索引](https://github.com/pan277942135/Yujian_QA_Evidence/tree/9b5458f590af739133c1c5732f030359d66a3ea2/QA_HOME_DATA_01/HOME-D1-20261229T041608Z-b868) 及上次 30 组计划。thumbs/A–D 为公开 REPORT.pdf（Git blob `6e090293689d9c6fd4799aff0a55c9b159e25d8b`）已嵌入的首页 JPEG，取自前两页。仅用于历史校准。旧 348 MB 原速包由 INDEX.json 指向 |
| tools | 新增玻璃静态剖面、局部高光轨迹、PTS 逐帧、证据缺项检查和按对象取样。pace.py 继承 [QA_HOME_DATA_01](https://github.com/pan277942135/Yujian_Visual_QA/tree/a91eff021f4b97ac96af8881f212b16a85c81202/QA_HOME_DATA_01) 既有同窗口帧统计 |

ZIP 解压根运行 `sha256sum -c SHA256SUMS`。冻结件和历史记录内旧任务命令一概不接续。软件工具随合同以源码交付，尚待原 Main Codex 校准和实跑。禁止把材料完整性当成 App 已开发或模拟器通过。
