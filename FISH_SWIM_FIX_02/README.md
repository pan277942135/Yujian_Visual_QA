# FISH_SWIM_FIX_02 · 冻结交付包

[开发合同](Contract.md) · [最新源码与冻结原型](SourceMap.md) · [原片与录屏](Samples.md) · [双轮验收](Acceptance.md) · [提交及 CI](Receipt.md) · [启动指令](START.txt)

只向 pan277942135/Yujian_App_Aistudio 最新 main 提交实际代码。用户下发本包即授权本任务内开发、一轮正式自测、最多一批针对修复和一轮回归。QA 包本身不含已执行的 APK 测试结果。

## 取件

用下发消息中 QA 链接的完整提交号作为 QA_SHA。在已有 Yujian_Visual_QA 克隆里取件，避免污染产品仓。也可直接下载同目录旁的 FISH_SWIM_FIX_02.zip 并解压。ZIP 和目录使用相同内部校验清单。

~~~bash
umask 077
git fetch origin main
RUN=$(mktemp -d)
git archive "$QA_SHA" FISH_SWIM_FIX_02 | tar -x -C "$RUN"
KIT="$RUN/FISH_SWIM_FIX_02"
(cd "$KIT" && sha256sum -c SHA256SUMS && python3 tools.py verify)
cp "$KIT/ledger.empty.json" "$RUN/ledger.json"
cp "$KIT/report.tsv" "$RUN/report.tsv"
~~~

工具需要 Python 3.9+ 标准库。切换至 Android 产品仓根目录进行保护检查。先核实实际 B 并保存保护基线，提交前重复同一检查。若主线已有后续变更，protect 报差异需对照 B，禁止回退。

~~~bash
python3 "$KIT/tools.py" protect "$PWD"
python3 "$KIT/tools.py" assets "$PWD"
python3 scripts/check_functional_rounds.py "$RUN/ledger.json"
~~~

构建后 assets 可带 --apk 路径，对照 APK 内十张图。实屏轨迹按 track.csv 填写，示例调用 python3 "$KIT/tools.py" motion "$RUN/mandarin.csv" --width "$W" --epsilon "$EPS"。W 和 EPS 是实际校准值。CI 终态复核见 Receipt.md。

## 资源索引

- [鳜鱼原图](samples/mandarin.webp) 与 [草鱼原图](samples/grass.webp) 原字节，文件名统一。仅用户授权的两图随包，视频不公开。
- [五套背景十图索引](V10.tsv) 使用产品仓已存在的 PNG，按尺寸、锚点、SHA-256 和 Git 对象验收，无需另导入图片。[七个 01 保护文件](Protect01.tsv) 绑定编制基线。
- [14 项用例](Cases.tsv) · [C 档空计划](ledger.empty.json) · [两阶段 28 行回执](report.tsv) · [轨迹表头](track.csv) · [核验工具](tools.py) · [整包摘要](SHA256SUMS)。
- 不执行旧合同，不上传原始证据或改变原型中心。若部分资源无法访问，记录受限环节，推进其余授权工作。
