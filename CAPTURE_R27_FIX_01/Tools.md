# 运行手册

只在仓外私有目录解包和保存证据。Python 3 标准库即可运行本专项脚本。QA 提交号和 Android 提交号用途不同。先按 QA 启动链接固定本包，Android 开发则接续同步后的最新 main。保留前后版本，不复制私有素材到 Git。

## 1　取包、校验和源码差异

在已经认证的 Yujian_Visual_QA 本地仓运行。QA_SHA 取启动链接中的 40 位提交，ANDROID_REPO 指向现有产品仓的绝对路径。仅更新远端引用，不切换旧开发工作区。

~~~bash
set -euo pipefail
umask 077
: "${QA_SHA:?QA commit required}" "${ANDROID_REPO:?Android checkout required}"
[[ "$QA_SHA" =~ ^[0-9a-f]{40}$ ]]
git cat-file -e "$QA_SHA^{commit}" 2>/dev/null || git fetch origin main
git cat-file -e "$QA_SHA^{commit}"
RUN=$(mktemp -d)
git archive "$QA_SHA" CAPTURE_R27_FIX_01 | tar -x -C "$RUN"
PUB="$RUN/CAPTURE_R27_FIX_01"
(cd "$PUB" && sha256sum -c SHA256SUMS)
KIT="$RUN/kit"
python3 -m zipfile -e "$PUB/Yujian_CAPTURE_R27_FIX_01_Kit.zip" "$KIT"
(cd "$KIT" && sha256sum -c SHA256SUMS)
python3 -B "$KIT/tools/verify.py"
git -C "$ANDROID_REPO" status --short --branch
git -C "$ANDROID_REPO" fetch origin main
BASE=aa6846639b579649f6df993ec08ff2c23a6b8a53
git -C "$ANDROID_REPO" rev-parse HEAD origin/main
git -C "$ANDROID_REPO" diff --name-status "$BASE" origin/main > "$RUN/latest-changes.txt"
python3 -B "$KIT/tools/verify.py" --repo "$ANDROID_REPO" --ref origin/main
printf 'RUN=%s\nKIT=%s\n' "$RUN" "$KIT"
~~~

如为浅克隆，按仓库策略先补齐对应 Git 对象。基线缺失不允许把新版本重命名为旧基线。单独取得 ZIP 时也可独立运行 verify.py 及下节复算。可直接在线读同目录展开文件，外层 SHA256SUMS 含启动说明和 ZIP，内层只校验包内文件。

## 2　重算 R1 历史结果

下列命令用归档版本的 Git blob 字节，避免换行差异。输入版本、缺失值、样本集合和分布均有校验。只统计前后路线、拒绝、实录字段与投影差，不分析视频像素。

~~~bash
mkdir -p "$RUN/r1"
for n in measurements geometry cohort paired
do
  git -C "$ANDROID_REPO" show "$BASE:docs/reports/CAPTURE_R27_NATURAL_R1/$n.csv" > "$RUN/r1/$n.csv"
done
python3 -B "$KIT/tools/audit.py" "$RUN/r1" > "$RUN/joined.csv"
cmp "$KIT/evidence/r1.csv" "$RUN/joined.csv"
~~~

从归档固定 13 个 ID 连接，表中 plan_px 取归档 deltaPx，不能代替屏幕测量。max_corner_delta_px 为两次 LTRB 坐标最大绝对差。空字段表示无该记录。remaining 来自修补初审，exterior 是联合表达式结果，false 可能源于短路。

## 3　恢复冻结母版和前序测试

在 QA 仓取原资源，已有同哈希母版直接复用。完整资源在原目录分卷，本包不重复上传。旧版普通样本、预标、模型输入按原授权来源使用。复核前序门禁与原型，旧版允许后到再构图的规则由本单覆盖。

~~~bash
test "$(git rev-parse "$QA_SHA:CAPTURE_R27")" = 59b731ef10aea4f6db69889b73ca1e9bb97c8c1a
git archive "$QA_SHA" CAPTURE_R27 CAPTURE_R27_NATURAL_R1 | tar -x -C "$RUN"
OLD="$RUN/CAPTURE_R27_NATURAL_R1"
(cd "$OLD" && echo "3a09273db1b387a071dc87a3643e9529f351841f2b31e3b4a30cd4a84e3815b6  Yujian_R27_Natural_R1_Kit.zip" | sha256sum -c -)
python3 -m zipfile -e "$OLD/Yujian_R27_Natural_R1_Kit.zip" "$RUN/natural"
python3 "$RUN/natural/tools/verify.py"
(cd "$RUN/CAPTURE_R27" && echo "0fe1ba46427f0cdf063466cc57252c40500d6a7b7451057d07cefad06b3fdc42  restore.py" | sha256sum -c -)
python3 "$RUN/CAPTURE_R27/restore.py" --out "$RUN/r27"
python3 "$RUN/r27/kit/verify.py"
~~~

完整 Yujian_Capture_R27_Frozen.html 的 SHA-256 为 2f38e651cedd246327642458519dd388dbab026a37ebc8c5b5aa77e4ce522513。若原目录有正式后续更新，先比对变化，再按 [17a691b](https://github.com/pan277942135/Yujian_Visual_QA/tree/17a691b1a630e352391d12d1c229639fe46eefe5/CAPTURE_R27) 和 [d14e141](https://github.com/pan277942135/Yujian_Visual_QA/tree/d14e1413cc4ea663150f5219ad90a2eb31843ab4/CAPTURE_R27_NATURAL_R1) 分别恢复历史对照。

## 4　Kotlin 诊断探针

[基线探针](tests/R27BaselineProbe.kt.txt) 对应 aa68466 的现有内部接口，待在 Android 工程编译运行。仅在获准的隔离基线副本执行。不要把证明旧缺陷的断言永久留作产品预期。候选另建生产调用链回归，按安全结果断言。

~~~bash
: "${BASE_COPY:?isolated baseline checkout required}"
test "$(git -C "$BASE_COPY" rev-parse HEAD)" = "$BASE"
T=recognition-ui/src/test/java/com/yujian/ai/ui/recognition/v3
test ! -e "$BASE_COPY/$T/R27BaselineProbe.kt"
mkdir -p "$BASE_COPY/$T"
cp "$KIT/tests/R27BaselineProbe.kt.txt" "$BASE_COPY/$T/R27BaselineProbe.kt"
(cd "$BASE_COPY" && ./gradlew :recognition-ui:testDebugUnitTest --tests 'com.yujian.ai.ui.recognition.v3.R27BaselineProbe')
~~~

|探针|应复查的旧行为|适用范围|
|---|---|---|
|远端单像素|320×100 合成图，保持 M0 与天然凹口不变，外缘灰度 30→43 时通道差和 39，30→44 为 42，跨越 40 的拒绝条件|只检查 TrunkEvidence.natural 的局部行为，不证明真机命中|
|安全与编辑|全长中心行连续，注入一块 UNCERTAIN，检查像素未变但初审不安全|隔离 RepairReview，不能视为完整鱼体认证|
|投影差值|同一 1152×1536 正向源、720×1600 视口和中部主体，比较初始与后选宽度|证明重算可改变矩形，实际可见需再测|
|候选窗口|stage 后 start 前未采用，start 至多一次|再以真实重建、锁前后变化验证生命周期|

## 5　屏幕证据检查器

~~~bash
python3 -B "$KIT/tests/test_check.py"
python3 -B "$KIT/tools/check.py" "$RUN"/attempts/*.json
~~~

每个 JSON 只放同一成功尝试、固定有效视口从首图到逻辑 7280 之前的已呈现帧。仪器化导出和独立屏幕跟踪由 Main 接入实际 Android 链路。归一化到同一 Android 画布，按单调时钟及 PTS 对齐，可见区遮挡与跟踪质量另附。超时失败、入口验证、真实转屏和受控注入按专表验，禁止丢帧后重编号。该工具不读取原始视频，也不核验采集真实性。必须回查输入文件摘要、逐帧原证据和预标清单。命令返回 CHECKED_SUBSET 只代表字段及部分量化条件一致。

|JSON 字段|定义|
|---|---|
|tree / apk / video / receipts / prelabel|实际源码树 Git SHA-1，实装包、原速录屏、独立绘制记录、测试前冻结的预标清单 SHA-256，均小写十六进制。未提交改动另附补丁和构建清单|
|owner / expected / actual|去标识尝试 ID，独立预标 FULL、DRIFT、STILL、PHOTO 或 H，实际运动枚举 SWIM、DRIFT、STILL 或 PHOTO。完整路由和光源单列，H 的 actual 归并为 PHOTO|
|screen / ack / duplicates / stale / presented|画布物理宽高数组、成功接管数、重复数、旧回调误生效数、来自独立呈现清单的本段帧数|
|frames|按时间有序的数组。每项均有 owner、从 0 起的 seq、单调递增 pts_ms、逻辑 s、布尔 photo 与 primary。等待期 s≤0。photo 表示原照仍可见，primary 仅表示屏幕中的独立主鱼|
|原照帧|layout 为 FRAME / FILL，quad 是正向原图四角按左上、右上、右下、左下投影所得的 8 个数，clip 为实际裁剪 LTRB，radius 为物理像素。记录水纹前的实际绘制矩阵|
|独立鱼帧|4720 起填 core、render_core 两个二维点，分别为屏幕测得躯干与相同坐标的实际网格投影。heading 为朝头单位向量，length 为屏幕体长，tail 是扣除刚体运动的后段有符号残差，body 为真实鱼体边界 LTRB。无轴静态样本可用稳定躯干局部参考轴，仅作测量，不产生产品朝向|

测试文件 fixture() 是字段样例，只能自测工具。检查器要求相应巡游窗口 ≥12 个采样、相邻逻辑间隔 ≤250 ms，首尾及五段均可复核。缺证据时先补采。脚本对反游设 2 px 屏幕噪声容差，生产几何仍须正向。静态、轻摆、光源、真实尾摆相位、安全包络、首图延迟、覆盖最优性、接管和业务分支均须按 [验收合同](Verification.md) 补查。
