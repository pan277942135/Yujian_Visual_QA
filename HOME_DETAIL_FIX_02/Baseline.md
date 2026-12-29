# 交接基线与末轮裁决

## 证据来源

- Android 主仓 pan277942135/Yujian_App_Aistudio。详情产品 2a843f108c90af071d5a657e3d2d656c1a87dbc6，状态 [aa684663](https://github.com/pan277942135/Yujian_App_Aistudio/tree/aa6846639b579649f6df993ec08ff2c23a6b8a53/docs/reports/DETAIL_FIX_01) 只证明详情交付。取该目录 REPORT、CASES、ISSUES、RUNS。D1–D3 为实测工作树，D3 已到上限，保留原停止。
- 首页从 aa6846639b579649f6df993ec08ff2c23a6b8a53 接续，期间 c82e335、4a7b017 为并行授权和状态。产品与报告 f41f4f6f12134ccbdb9b75824f74bfbbb26e4e58，检查点 [a5d12b60](https://github.com/pan277942135/Yujian_App_Aistudio/tree/a5d12b601ab0423c16f8074b7b7136d7572d5608/docs/reports/HOME_FIX_01) 全号 a5d12b601ab0423c16f8074b7b7136d7572d5608，仅项目状态与执行状态两文件变更。以 REPORT.md、GROUPS.csv、CASES.csv、ISSUES.csv、RUNS.json、decision.json 为裁决，结合 VISUAL、MEASURE、MOTION、FLIGHTS、PERF、WORST 定位。H1/H2 为实测树，H2 补丁及 APK 见 Versions.csv。报告记录交付前受测应用与工具一致，不能把提交号、工作树和安装包摘要混用。
- 对比 aa684663 至 a5d12b60，生产变化集中于 YujianApp、AquaGlassHomeScreen、AquaGlassHeroCard、AquaGlassUnifiedMaterial、HomeR3Glass、HomeInteraction 及 CatchDetailTransition。共享转场改为使用首页浏览锚点。详情静态图层、编辑布局和 IME 核心未见对应改动。首页通过的锚点回归不证明详情退出过程连续。R03 不可覆盖 D3。下发后再对最新 main 复核增量。
- References.json 列两份 QA 固定提交的完整 raw 地址和 SHA-256，本次已核外包和 63、28 个清单条目。原包只读引用，私有材料仅保留证据别名和脱敏测量。版本映射用 H 表示首页实测轮，用 D 表示详情实测轮，与设计版本 R3 分开。

## 首页最终分母

|历史轮|通过|失败|阻塞|未执行|开放 ID|
|---|---:|---:|---:|---:|---:|
|H1|6|12|20|0|6|
|H2|10|5|23|0|5|

每轮 38 组展开 72 个设备项。H2 有 28 个非通过组，开放 ID 为 4 个 P0 和 1 个 P1，其中 3 个有当前失败，2 个因证据不完整保留。H2 新增 0、复发 0、关闭 COLD。两轮同负载 STALL 未见实证进展，第 2 轮按规则提前停止，JOINT_DIAGNOSIS、human_required、NOT_READY。旧首页第三轮不得补跑。History.csv 列全部状态演进，Issues.csv 列原归因可信度，PARTIAL 指根因尚未完全隔离，不能抹掉确证的症状。

|末态|组与遗留判定|
|---|---|
|确证失败 5 组|EDGE C03/C08，PANE C04，STALL P01/P02。|
|阻塞保留原 ID 3 组|SHADOW C05 尚缺同相位分层，FLIGHT I16 缺极端样本、R03 缺低版同鱼境完整链。|
|其余阻塞 20 组|I01/I05/I06 时序，I09/I10 生命周期与受限操作，I12/I14 轨迹，C06 光心，G01–G06 采样与资格，P03 驱逐，R01/R02 快门和中断，R04 删除至空，R06 适配，R08 极端方向。缺样、不可达、漏采和未覆盖子项按各自真实原因记，不能转成新确证缺陷。|
|通过 10 组|I02/I03/I04/I07/I08/I11/I13/I15/R05/R07 仅回归。无整组 NOT_RUN。|

### 值得复查的节点

- FLIGHT 的 H1 主机 saveG #610–612、低版 saveD #367–370 在 174/144 ms 中断。H2 对应 #666–671、#376–383 已接住，预备构图变更导致的中止在原样本消除。保留 I02/I03 通过，不把历史跳旧卡重开。COLD 重启 H2 两机 #65/#28 回到 I/D。横照历史裁切为冻结保持。
- EDGE 右上暖峰、冷折射及水线硬边未闭环。PANE 的 D 文字改善，暗 A 邻域最差 4.465，距 4.5 差 0.035，局部暖纹仍在。SHADOW 左/下近远差参考 62.40/80.54，主机 H1 35.09/46.82 → H2 60.71/75.66，低版 H2 61.21/76.19。组合值接近仍缺独立贡献。C06 左倾 u 为 0.832/0.803/0.739，对照 0.831/0.801/0.737，浅角与反向不全。
- STALL 主机 lavapipe 60 Hz，关/开/开/关各 30 次。H1 关录 HWUI P95 515/521 ms，H2 四组 561/570/564/566 ms，呈现间隔 P95 195/286/282/192 ms。von2 相对 59.983 s 最差约 665 ms。低版 swangle H2 292/128 ms。单次耗时不能冒充帧率，录屏开销无法单独解释关录长帧。H2 的 3,554 个采样目标中 3,550 个带风险标记；绘制日志和曲线函数不能证明最终呈现完整。

## 详情最终分母

D3 共 28 组，20 通过，6 失败归入 4 个 P1，2 阻塞补证，0 未测。MOTION-01 同时关联两个 ID，只算一个用例。历史通过项全部列入回归。此前 DF-ANCHOR 关闭的是最终回位，DF-MOTION 仍查退出过程。

|原 ID|最小取证锚点与局限|
|---|---|
|DF-BG|D3 竖照 S4 #21 在 2248.067 ms 两侧条状，#24 换为低频背景，S4B 静帧仍见边界，S1 主体比 AC1 小。静态首坏未精确定位。|
|DF-MOTION|D2 ac #1 1668.200 ms。D3 ac #1 1568.456 ms 已显示编辑而顶栏仍浏览，#2 1702.267 ms 才有保存，相差 133.811 ms。分开校验事件、布局和显示。|
|DF-LAND|large 6873.1 ms 为布局映射，D3 #55 7206.1 ms 可见横屏输入区丢失。1480×720 视窗内时地行 y590 高177，已越底。精确显示首坏待测。|
|DF-RETRY|D3 late #31 3497.656 ms 为末个占位帧，约 6676 ms 补图后为静态截图。重进可恢复，同页无重试。不能将占位帧当文件就绪时刻。|
|GAP-NOTE-01/02|码点边界、启动取消有部分证据，五十行末行、拒绝和真实语音结果仍缺。|

## 联合执行计划

Matrix.csv 固定 38+28+8=74 组。在仓规脚本的规范化算法下，forms/ledger.initial.json 的 plan SHA-256 为 0f55a43ca6212e1fded67c86f765636037079c4176826347d9bff5179312e405。旧问题是否真正关闭按末轮对应断言判断，脚本由 FAIL 统计的开放数与因阻塞保留的历史数分列。旧证据无明确首坏时刻的保留未知。新证据追加，不覆写旧记录。

## 前单 CI 与 APK 回执核验 · 2026-12-29

- 详情的 [Android CI 52473620595](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52473620595) 对应 aa684663，已成功。首页的 [Android CI 52494864446](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52494864446) 为 main push，attempt 1，head a5d12b601ab0423c16f8074b7b7136d7572d5608，终态 completed / success。该检查点相对首页产品仅变更状态文件。
- [构建作业 162401895515](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52494864446/job/162401895515) 的普通 Debug APK 回执为 source_sha=a5d12b601ab0423c16f8074b7b7136d7572d5608 apk_sha256=2b5619fc667884b27aa72f305e8f92110c02d1921f5acd15c48cd6f85696e069 bytes=284537086。流水线上传成功与制品 API 的 run、分支、head、名称和外包大小一致。
- [原普通制品 18135242166](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52494864446/artifacts/18135242166) 为 YuJian-debug-a5d12b601ab0423c16f8074b7b7136d7572d5608-MODEL_CROP_M1_v0.2，外包 275550216 字节，sha256:d2e1d4156909d8933d41375d8153cd6e372aaf510d9ad446482343c86b745824。需仓库登录，受保留期限制。此处核验日志和制品回执，未另装或重测 CI 包，内部 APK 摘要来自构建回执。CI 成功与 H2 未达标并存。
- 本次主线核对截止 a5d12b60。只在用户手动启动后复核最新 main。若上游出现独立识鱼或 R27 变更，保护其改动，按相同有效输入复验首页接续，首页 R2.2 判据不用于重定义识鱼资格或水境游动。
