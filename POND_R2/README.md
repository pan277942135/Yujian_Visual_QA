# 渔见 AI｜放鱼入境 R2

**Main 开发 Codex · AG_R1 之后 · BASIC_PUSH**

[执行入口](CODEX_START.txt) · [开发合同](Contract.md) · [Android 逐项审计](Audit.md) · [山溪晴昼](https://yujian-prototype-lab.pan277942135.chatgpt.site/#/review/capture/R26.2?run=pond2) · [月照石潭](https://yujian-prototype-lab.pan277942135.chatgpt.site/#/review/capture/R26.2?run=pond2moon)

## 接续方式

1. 从任务指定的同一 Git 提交获取整个 POND_R2 到产品仓外的可写临时目录，包含 parts 下 .001 至 .004 的原始二进制。可用 Git 稀疏检出或 GitHub Contents API 原始内容。不要下载网页预览或拼接不同版本。产品仓仅提交必要的生产增量和测试。
2. 在该目录运行 `python3 restore.py`。只用 Python 标准库，核对外层文件、分卷、整包、CRC、内层清单及原型，创建 POND_R2.zip 和 kit，自动从原版 HTML 导出 11 张无二次编码的 WebP 至 kit/assets。若已存在且不同，请使用新目录。
3. 完整阅读合同、审计和 kit/spec，执行 `python3 kit/tools/check.py --repo /path/to/android`。18 个文件的源码指纹只提示相对 e42b92cc 的变化，现场需继续追踪真实调用点。AG_R1 排队期间上游变化正常，禁止回退。按合同完成增量和基础测试。
4. 将同一 APK 构建对应的产品 SHA、最终 SHA、CI 链接交给独立 QA。只有 Q01–Q06 进入后续设备验证。开发阶段不等待 CI。

## 资源索引

| 路径 | 用法 |
|---|---|
| kit/reference/Yujian_Pond_R2.html | 已审原版，可在支持 WebGL 的浏览器离线播放。使用手机区对照，审查面板不进产品 |
| kit/reference/pond.js、pond.vert、pond.frag、bridge.txt | 便读算法、顶点与片元着色器、主时钟与宿主摘录。JS 中资源已替换为相对路径，依赖母版上下文 |
| kit/spec/assets.json、legacy-assets.json | 11 张原始 WebP 的映射、尺寸、摘要，以及 Main 已有 10 张 PNG 的位置与 blob。按合同去重 |
| kit/spec/main.json、matrix.csv、tests.csv | 代码基线、4 项保留和 12 项增量、14 组基础用例及 6 组独立 QA 用例。NOT_RUN 为下发初始状态 |
| kit/spec/poses.json、kit/tools/sample.cjs | 直接由 R2 运算得到的 5 组 × 24 时点，共 120 个姿态和 840 个投影采样点。可用 Node 执行 sample.cjs 输出 JSON 复核 |
| kit/tools/check.py | 可选 `--trace /path/to/candidate.json` 输入同结构的 Android 算法实测输出，按合同建议阈值比较位置、长度、旋转、投影。严禁把参考文件当候选输出 |

样本固定宽 420，鱼心 (210,233)，初始长 300，使用相同的初态、分步积分和唤鱼输入。样本用于算法回归。真实鱼照片的锚点和掩膜取自生产数据。检查工具不能代替 Kotlin 测试、场景可达性复核或视觉验收。

整包 27,281,283 字节，SHA-256 `a9c9877d2251de90ba682a78d34436fd46418900605442cb662d70b8b5e76d0b`。每卷摘要见 [SHA256SUMS](SHA256SUMS)。
