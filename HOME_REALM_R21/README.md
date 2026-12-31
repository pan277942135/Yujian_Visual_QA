# 渔见 · 我的鱼境 R2 + 新鱼入境 R2.1

2026-12-31 已冻结视觉和 Demo 操作。Android 增量任务 HOME_REALM_R21。

[启动](START.txt) · [开发合同](Contract.md) · [动作参数](Motion.md) · [验证与推送](Acceptance.md) · [20 个场景](Cases.tsv) · [主干定位](Source.tsv)

**直接使用**　取本提交的 HOME_REALM_R21 目录即为完整资源包，无需另外下载分卷。在目录内执行 python3 tools/audit.py。

**离线归档**　同一提交根目录的 [001](../HOME_REALM_R21.zip.001)、[002](../HOME_REALM_R21.zip.002)、[003](../HOME_REALM_R21.zip.003)、[004](../HOME_REALM_R21.zip.004) 和 [校验文件](../HOME_REALM_R21.zip.sha256) 可在主仓外空目录还原同一套资源。

```sh
cat HOME_REALM_R21.zip.00[1-4] > HOME_REALM_R21.zip
sha256sum -c HOME_REALM_R21.zip.sha256
unzip -q HOME_REALM_R21.zip
cd HOME_REALM_R21
python3 tools/audit.py
```

浏览器本地打开 Compare.html 或 reference 下两份 HTML。对照页读取 frames 中 62 张受控渲染帧，可导入同名本地实拍图。原始 Demo 保留历史评审标签。R2 首页和 R2.1 连续转场分别按文件摘要冻结，实际开发以最新 Android main 为准。

| 内容 | 用途 |
|---|---|
| reference | 两份含内嵌照片和脚本的原版 HTML |
| data/baseline.json、frames.tsv、trace.json | 签发版本、五景、帧索引、60 Hz 参考姿态与六组水线交点 |
| assets/media | 26 份 WebP、1 份 WOFF、rig.json 与 media.tsv。SCENE 比对复用，LOOKUP 查主仓对应资源，REFERENCE_ONLY 仅供比对 |
| tools | audit.py 校验资源和主仓漂移，trace_check.py 比姿态，extract.py 提取原件素材，reference.cjs 重采样 |
| ledger.empty.json | 私有执行台账起点，尚无任何 Android 测试结论 |

复现提取可在解包副本中运行 python3 tools/extract.py /tmp/yujian_media_new，目标须不存在。重采样需 Node、Playwright 与 Chromium，执行 CHROME=/path/to/chromium node tools/reference.cjs，仅在副本运行，会重写帧和轨迹。字体及浏览器版本可能影响像素。保留签发原包。

