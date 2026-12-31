# 渔见 AI｜DETAIL_IMMERSIVE_FIX_05.1 鱼获详情进退场性能、水光连续接管与高保真增量收口专项

[开发合同](Contract.md) · [28 项用例](Cases.tsv) · [历史逐项结论](History.tsv) · [验收](Acceptance.md) · [计轮](Scope.md) · [交付与 CI](Delivery.md) · [短指令](START.txt)

完整包交付给 Android Codex。下载本目录同提交的[根目录 ZIP](../DETAIL_IMMERSIVE_FIX_05.1.zip) 或复制完整目录至应用仓外。解压后 KIT 指向含 Contract.md 的目录，切到应用仓，先按 Scope 和 Delivery 做准入及基线登记。只运行本次专项，不将本包提交到应用仓。

~~~bash
python3 "$KIT/tools.py" verify
python3 "$KIT/preview.py" "$RUN/reference.html"
# 在 RUN 复制 timing.tsv 和 frames.tsv，填入真实 B/R1/R2 后执行
python3 "$KIT/audit.py" timing "$RUN/timing.tsv"
python3 "$KIT/audit.py" frames "$RUN/frames.tsv"
python3 "$KIT/tools.py" report "$RUN/report.tsv"
~~~

- reference 与 samples 提供 R28-B.1 双面、结果稿、原型脚本、构图向量及两份此前已授权公开原片。assets 是 04 同源参考，不新增生产资源。Preview 为离线原型对照。不得把输入原片或普通真机录像放入 APK 或公开报告。
- Source.tsv 含 69 个源码/资产核对点，62 个 LOCK、4 个 DETAIL、3 个 BIND。工具对照启动基线，人工检查其余新增及共享改动。V10.tsv、backgrounds.tsv 和同字节水纹用于 APK 保护。
- 计时、逐帧与 56 行报告模板无预填通过项。audit 返回 0 仅表明指定数值检查无报警，1 为待审查，2 为输入错误。历史恢复目标、像素、视频、真机、准入与发布需分别判断。
- 仅此任务的启动指令授权应用仓执行。此次 QA 包提交本身没有执行应用修改或触发 Android 构建。
