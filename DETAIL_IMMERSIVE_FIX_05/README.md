# 渔见 AI · DETAIL_IMMERSIVE_FIX_05

[完整开发合同](Contract.md)　[验收判据](Acceptance.md)　[28 项范围](Cases.tsv)　[推送与 CI](Delivery.md)　[启动指令](START.txt)

本仓仅交付任务包。Android 执行仓为 pan277942135/Yujian_App_Aistudio，四份正文共同生效。在应用仓外解压仓根同名 ZIP 或取启动链接指定 QA 提交的完整目录，不按分散的单文件开工。不得启动历史专项或覆盖并行修改。

~~~bash
# 在含有该提交的 Yujian_Visual_QA 本地仓运行，QA_SHA 为启动链接中的提交
OUT=$(mktemp -d)
git archive "$QA_SHA" DETAIL_IMMERSIVE_FIX_05 | tar -x -C "$OUT"
export KIT="$OUT/DETAIL_IMMERSIVE_FIX_05"
python3 "$KIT/tools.py" verify
python3 "$KIT/preview.py" "$OUT/compare.html"
~~~

ZIP 与目录字节一致。独立解压时将 KIT 设为含 Contract.md 的目录。切回 Android 仓按 Delivery.md 执行。出单时最新 main 为 3e7c1cc，04 已有合同，生产落地以实际启动时为准。

- reference 文件含原型 A、B、指定水光 AVIF、离线演示脚本、两组检测输出与无框解。samples 为已获公开授权的两张原片。不要把录像、其他四条私人记录或调试信息提交到公共仓库。
- assets 仅提供水下纹理及调参参考，优先复用 04。AVIF、WebP、原型 JS、模板和测试原片均不打包进入应用。
- Source.tsv 提供 59 个核对点，非逐文件改造清单。V10.tsv 与 backgrounds.tsv 固定 13 个资产。ledger.empty.json、report.tsv、CI.receipt.json 是空白工作模板，复制到私有目录使用。初始状态没有任何生产通过结论。
