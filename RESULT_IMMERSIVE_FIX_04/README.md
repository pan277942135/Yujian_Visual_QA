# 渔见 AI · RESULT_IMMERSIVE_FIX_04

[开发合同](Contract.md)　[验收方法](Acceptance.md)　[20 个场景](Cases.tsv)　[执行与推送](Delivery.md)　[启动指令](START.txt)

本包给 Android 开发 Codex。先读上面全部文件，再在 pan277942135/Yujian_App_Aistudio 最新 main 上实际修改代码。仅改确认后的原照 A 面与结果接管。记录自测、针对性修复、回归；不论通过与否直接 Push main，跟踪准确的 Android CI。禁止以合同发布或空状态模板宣称产品通过。

## 取包

在应用仓外获取固定 QA 提交。若已检出 QA 仓，QA_SHA 使用启动链接给出的完整提交。在含该提交的 QA 仓中执行以下命令，或在空目录直接解压仓根 RESULT_IMMERSIVE_FIX_04.zip。

~~~bash
OUT=$(mktemp -d)
git archive "$QA_SHA" RESULT_IMMERSIVE_FIX_04 | tar -x -C "$OUT"
export KIT="$OUT/RESULT_IMMERSIVE_FIX_04"
python3 "$KIT/tools.py" verify
python3 "$KIT/preview.py" "$OUT/compare.html"
~~~

Python 3.9+，只有测量子命令需要 Pillow，主仓 checker 使用主仓既有 PyYAML。浏览器打开本地 compare.html 可切换两张原片、空态和辅助线。左图为独立目标，右图运行原型中心冻结的构图、水面与布局函数，人工保护框仅用于演示。此页无模型、无联网，也没有执行 Android。参考执行优先级见 Contract.md。

## 资源分工

|文件|用途|
|---|---|
|reference/Result04.png、Result04.site.avif、version.json|新独立稿、站点实际版本与来源摘要，仅视觉对照|
|reference/solver.js、optics.js、layout.js、drawing.js、ink.css、waterPic.png|原型中心 R28-B.1 对应的构图、薄水缘折射、光斑气泡、玻璃按钮、绘制基础与预览素材。JS 片段由 preview.py 组装，保持设计参数，不移植模型或 HTML|
|assets/water_submerged.png|独立水下纹理。唯一新增应用位图，复制到 recognition-ui/src/main/assets/result_immersive_04/water_submerged.png，完整保留字节|
|assets/optics.json|水缘、折射、气泡、焦散和控件参数。用于 Kotlin 常量及实绘校准，无需打包配置或另加解析器|
|samples/|复用 02、03 同一对授权原片。草鱼 941×1672、鳜鱼 1440×1920。仅测试，不得装入 APK|
|Source.tsv、V10.tsv、backgrounds.tsv|最新审查的源码范围与原有 10+3 资产指纹。backgrounds 中的 file 是历史 03 包内相对路径，核查应用使用 path|
|ledger.empty.json、report.tsv、CI.receipt.json|分别用于主仓检查、20×2 逐案填报和准确 CI 终态回执，初始为空|
|tools.py、SHA256SUMS|校验资源、范围、APK、报告、交接比例和工作流回执。校验通过不代表视觉通过|

~~~bash
python3 "$KIT/tools.py" measure before.png after.png 0,630,434,735
python3 "$KIT/tools.py" protect "$APP" "$B"
python3 "$KIT/tools.py" assets "$APK"
python3 "$KIT/tools.py" report "$RUN/report.tsv"
python3 "$KIT/tools.py" ci "$H" "$RUN/android-push.json"
~~~

实测时按真实画幅选择 ROI，示例坐标只适合原 434×960 历史帧。模板、原型、截图和样片保留在应用仓外。只将结果专用纹理、业务改动、必要测试、脱敏报告和最小状态记录纳入应用。
