# 渔见 AI｜拍照识鱼 R27 自然呈现专项 R1

**Android Main 增量包**　以已合入的 [3cbb10d](https://github.com/pan277942135/Yujian_App_Aistudio/commit/3cbb10dc59a0ffe5fa3dc393818d930b986076b5) 与 [f177361](https://github.com/pan277942135/Yujian_App_Aistudio/commit/f177361236e1d5aef5ee0c42e2dcb2b6483ba168) 为审查快照。执行时接续远端最新 main。原八路和五境不变，新增七项原则、普通入口复验与卡顿恢复要求。

[启动](START.md) · [专项方案](Plan.md) · [62 项逐条分析](Audit.md) · [开发合同](Contract.md) · [资源手册](Resources.md) · [核查表](Decisions.csv) · [增量 ZIP](Yujian_R27_Natural_R1_Kit.zip) · [校验清单](SHA256SUMS)

## 使用顺序

1. 从启动链接取 QA 提交号。不要用 Android 代码提交号代替。保持正在开发的工作区不变，在已认证的 Yujian_Visual_QA 本地仓根目录执行下方命令。先设置 QA_SHA 为启动链接中的完整 40 位提交。生产仓绝对路径用 ANDROID_REPO 表示。
2. 本次提交同时引用同一仓库内原 CAPTURE_R27。其 Git 树固定为 59b731ef10aea4f6db69889b73ca1e9bb97c8c1a，与原冻结提交 17a691b1a630e352391d12d1c229639fe46eefe5 相同。无需下载整个历史或新装三方库。
3. 已有校验一致的原母版可复用。首次完整还原约需读取 93 MB 分卷，预留解压空间。以下脚本按干净环境执行，退出后输出仍在私有临时目录。需要交付的脱敏证据按项目现有方式归档。

~~~bash
set -euo pipefail
umask 077
[[ "$QA_SHA" =~ ^[0-9a-f]{40}$ ]]
git cat-file -e "$QA_SHA^{commit}" 2>/dev/null || git fetch origin main
git cat-file -e "$QA_SHA^{commit}"
test "$(git rev-parse "$QA_SHA:CAPTURE_R27")" = 59b731ef10aea4f6db69889b73ca1e9bb97c8c1a
d=$(mktemp -d)
git archive "$QA_SHA" CAPTURE_R27_NATURAL_R1 CAPTURE_R27 | tar -x -C "$d"
n="$d/CAPTURE_R27_NATURAL_R1"
(cd "$n" && sha256sum -c SHA256SUMS)
KIT="$d/kit-r1"
python3 -m zipfile -e "$n/Yujian_R27_Natural_R1_Kit.zip" "$KIT"
python3 "$KIT/tools/verify.py"
(cd "$d/CAPTURE_R27" && echo "0fe1ba46427f0cdf063466cc57252c40500d6a7b7451057d07cefad06b3fdc42  restore.py" | sha256sum -c -)
python3 "$d/CAPTURE_R27/restore.py" --out "$d/r27"
python3 "$d/r27/kit/verify.py"
printf 'WORK=%s\nKIT=%s\n' "$d" "$KIT"
~~~

按产品仓当前规则读取工作区与准入要求并更新远端引用，确认已取到正确 origin/main，再做只读对比。缺少 Git 对象须先修复浅克隆或取得相应对象。若控制面限制某一步，仅按现行授权继续其他工作。

~~~bash
python3 "$KIT/tools/baseline.py" "$ANDROID_REPO" > "$d/baseline.json"
cp "$KIT/tables/decisions.csv" "$d/decisions-work.csv"
cp "$KIT/tables/ordinary.csv" "$d/ordinary-work.csv"
cp "$KIT/tables/scene_matrix.csv" "$d/scene-work.csv"
~~~

如仅核对专项表格和脚本，可独立展开 ZIP 运行 tools/verify.py。完整视觉对照必须使用同仓原母版。ZIP 内同名文档和外层一致，仓库导航及下载链接以外层为准。见 [资源手册](Resources.md) 的字段说明及配对工具。

本次材料中的指标和候选阈值用于试行与测量。没有新增产品通过结论。第三轮 JOINT_DIAGNOSIS 与 NOT_READY 仍保持，产品源码合入与发布验收分别记账。
