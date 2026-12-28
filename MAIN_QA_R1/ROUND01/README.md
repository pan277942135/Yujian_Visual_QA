# Main QA R1 · ROUND01

**联合诊断，暂不放行。** [完整自测](REPORT.md) · [P0 复现与修复评审](P0.md) · [15 项审计](AUDIT.md) · [源码保全](CHANGES.md)

[handoff.json](handoff.json) 仅描述本地候选。正式制品字段为空。[functional-rounds.json](functional-rounds.json) 使用脱敏设备描述和替代证据引用，冻结计划、成绩、失败编号、轮次和停止原因不变。

[下载公开证据 ZIP](R1-public-evidence.zip) 后在独立目录解压。外层 [SHA256SUMS](SHA256SUMS) 覆盖公开目录中的材料及 ZIP，内层 SHA256SUMS 覆盖解压后的材料。二者各自在对应目录执行 `sha256sum -c SHA256SUMS`。ZIP 不包含自身和外层清单。

|材料|读法|
|---|---|
|[26 项逐条结果](cases.csv) 与 [6 项历史复验](historical.csv)|原始证据代号供获授权者匹配私有原件。阻塞、未执行与失败分开|
|[32 项源码差异清单](changes.csv)|相对本地检查点的文件、增加及删除行数、候选文件 SHA-256。added 表示未跟踪新增|
|[候选摘要](evidence/manifest.json) 与 [停止决定](evidence/decision.json)|候选来源、复现设备、恢复观察及冻结预算|
|[阶段记录](evidence/stages.csv) 与 [照片核验](evidence/photos.csv)|boot 区分三次开机，uptime 为读回开始时的设备秒。path 是实际持久化路径摘要前缀。inode、修改秒值用于同一设备内比对|
|[写入顺序](evidence/events.csv) 与 [连带文件](evidence/collateral.csv)|文件关闭与同一偏好文件的更名、备份清理事件。rename_m 和 rename_y 保留监视器原始字母。首条时间留空说明见 P0|
|[连续调用](evidence/calls.csv) 与 [路径复用](evidence/path-reuse.csv)|独立诊断夹具。rapid 请求 A 到 E，replay 和 sameSize 仅请求 A。每阶段回读全五条，stat 为 inode 和 mtime，after_boot_sha 为异常恢复后只读复查|
|[原始采集索引](evidence/captures.csv) 与 [节点几何](evidence/nodes.csv)|索引散列对应私有原件。节点只保留目标包、几何、控件类别和白名单标签。原始截图、全屏录屏、完整 XML 均不公开|
|[识别](evidence/gallery-controls.mp4) · [保存](evidence/save-controls.mp4) · [编辑](evidence/edit-controls.mp4)|仅保留控制区，原始纵坐标分别为 1100–1530、1172–1530 和 980–1510。识别前 16 秒及保存序号 188 之后遮黑。黑色区域属于隐私遮罩。原速时间表见各 .pts|
|[软件](evidence/software.csv) · [单测](evidence/jvm.csv) · [设备](evidence/device.csv)|首轮结果抽取。设备 passed 仅记录整组通过时的通过数。详情组 2/3，失败信息见报告|

时间、摘要和模拟样本数值仅用于本批取证。禁止将公开证据包作产品安装包、补丁或上线许可。
