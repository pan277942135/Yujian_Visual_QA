# 渔见 AI · 拍照识鱼 R27 已冻结

[启动指令](START.md) · [开发合同](Contract.md) · [逐项审查](Audit.md) · [八路矩阵](Routes.csv) · [主仓源码基线](Main63.csv) · [运行原型](https://yujian-prototype-lab.pan277942135.chatgpt.site/#/review/capture/R27)

冻结版本 2026.12.29-04，含 H 补充规则。全量资源在本目录 resources 下，自包含。无需模型下载和外部资源包即可重建 HTML。9 份 Kit 和 23 份 R27 为按字节切分的 ZIP，各分卷不独立解压。合计约 93 MB。标准库 Python 3.9+。使用所给链接中的 QA 仓提交，切勿取 Android 仓 SHA 作为 QA 提交。

## 方式一 · 仅取本目录

在已有 QA 仓本地克隆中，把 QA_SHA 设置为启动链接中的完整 40 位提交，在产品工作树外运行。适用于私有仓库和已有认证。先确认能读该对象，必要时 git fetch origin main。

```bash
set -euo pipefail
umask 077
d=$(mktemp -d)
git archive "$QA_SHA" CAPTURE_R27 | tar -x -C "$d"
python3 "$d/CAPTURE_R27/restore.py" --out "$d/review"
cd "$d/review"
python3 kit/verify.py
```

## 方式二 · 按固定提交取件

在能访问 raw.githubusercontent.com 的环境将同一 SHA 的 CAPTURE_R27/restore.py 放到空目录，检查脚本，运行以下命令。网络失败优先走方式一。再次执行可复用校验通过的文件。

```bash
python3 restore.py --ref "$QA_SHA" --out ./review
python3 review/kit/verify.py
```

打开 review/Yujian_Capture_R27_Frozen.html。H 选竖 3∶4，按 H 再从头播放，切换 9∶16 全屏对照。E/F 点聚心再逐帧看引光。完整 HTML 与轻量网页版共用时间线，鱼名手填仅用于演示。

kit/frames 含 80 张参考图、344 条主轨采样与 H 额外 20 条，H.json 每四行按全屏、横、竖 3∶4、方、小图排序，i=7 表示 H。kit/masters 包含五境与游动内核。kit/spec 为画幅、锚点和 Android 实测模板。kit/audit 保留旧表映射。SHA256SUMS 覆盖每个输入，artifacts.json 核验合并后 ZIP 和两份 HTML。参考自检不计入产品测试。

本次只变更原型与 QA 仓。产品仓以及正式轮次由 Main 按现行授权管理。
