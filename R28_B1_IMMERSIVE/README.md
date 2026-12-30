# 渔见 · R28_B1_IMMERSIVE

Android Main 专项开发包。先读 Contract.md，再读 SourceMap.md、Screens.md、Acceptance.md 与 Cases.tsv。START.txt 为接续指令。执行环境为已配置 Android Main 的原云机，外部参考仓只读。

| 路径 | 用途 |
|---|---|
| refs/Result-Detail-R28B1.webp | 结果 A 与详情 A 的冻结双屏预览 |
| refs/Detail281-A.webp、Detail281-B.webp | V65 同字节图片 |
| refs/Yujian_Detail_R28B1.html | 原型中心同字节双面交互，可离线打开，轻点切换、双击放大。仅演示两面。 |
| refs/authority.json | 站点源码、预览、算法和私有完整 Demo 指纹 |
| spec/reference.cjs、solve.js | 393×872 无依赖求解与布局参照、原始函数节选 |
| spec/visual-reference.js | 原 Demo 视觉绘制原文节选，供阅读参数与层序，需原环境，不是独立网页 |
| tools/check.cjs | 冻结文件核验，或读独立 Kotlin 输出做逐字段对比 |
| tools/drift.py、spec/source-paths.json | Android 最新 Main 只读定位，移动或未知需重新确认 |
| tools/prepare-refs.sh | 冻结素材解码为 V1.1 要求的 PNG，写仓外指定新目录 |
| qa/ | 24 组数值向量、空白轮次账、三个视觉校准模板及定位区域 |

公开包只使用生成的示意图片，不外传实拍集、完整模型和私人数据。真实上传与 BBox 体验保留在[原型中心](https://yujian-prototype-lab.pan277942135.chatgpt.site/r28-b-1.html#detail)，Android 复用生产检测结果。不能用参考图代替真实入口。脚本均供人工审阅后离线运行，不自动推送或改生产仓。

快速检查在解压根目录执行 `sha256sum -c SHA256SUMS` 和 `node tools/check.cjs`。核对成功只说明资料一致，产品尚待开发验收。
