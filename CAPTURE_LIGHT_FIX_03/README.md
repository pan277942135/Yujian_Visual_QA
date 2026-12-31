# 渔见 AI · CAPTURE_LIGHT_FIX_03

[开发合同](Contract.md) · [实测规则](Acceptance.md) · [17 项矩阵](Cases.tsv) · [执行与 CI](Delivery.md) · [启动指令](START.txt)

本目录为完整离线包。先在 Android 仓外取固定 QA 提交中的 CAPTURE_LIGHT_FIX_03 目录，或直接解压同名 ZIP，勿把整个包复制进 app。QA_SHA 用启动链接中的完整 QA 提交。可在已有 QA 克隆中执行以下步骤。

~~~bash
set -eu
OUT=$(mktemp -d)
git archive "$QA_SHA" CAPTURE_LIGHT_FIX_03 | tar -x -C "$OUT"
KIT="$OUT/CAPTURE_LIGHT_FIX_03"
python3 "$KIT/tools.py" verify
python3 "$KIT/tools.py" preview "$OUT/preview.html"
~~~

使用 Python 3.9+ 标准库。打开 preview.html 对照纯背景、水波、鳜鱼和草鱼。还原的 HTML 与用户选择时的静态页面逐字节一致。A、B、C 是背景键，与 R27 的场景编号互相独立。正式代码只取 backgrounds/ 三张 PNG，目标见 backgrounds.tsv。samples/ 为与 02 相同的两张授权测试原片，reference/ 为还原对比页的 R27 原版下层和快门等材料。不得把模板、强选或预合成画面装入应用。

~~~bash
python3 "$KIT/tools.py" protect "$APP" "$B"
python3 "$KIT/tools.py" assets "$APP" --apk "$APK"
python3 "$KIT/tools.py" report "$RUN/report.tsv"
~~~

APP 为应用仓根目录，B 为本轮开始的实际 origin/main 完整提交。protect 对照实际 B 检查受保护文件，并区分审查后上游变化。Source.tsv 仅用来定位。assets 在资源接入后查源文件和 APK 内三张底图及 10 张 V10 文件。report 核对两轮填报完整性。以上命令不会给 Android 视觉自动签收。CI 查询见 Delivery.md。历史完整 R27 在同仓 CAPTURE_R27 目录，按该目录 README 还原，普通执行无需另行下载模型。

先阅读所有合同条款，交付实际生产修改与实测。合同发布不等同产品完成。
