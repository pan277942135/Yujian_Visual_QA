# 渔见 AI｜LOCATION_FIX_07

[开发合同](Contract.md) · [地图版 CI](Build.md) · [验收](Acceptance.md) · [交付与回执](Delivery.md) · [28 项用例](Cases.tsv) · [历史 14 项](History.tsv) · [启动](START.txt)

取本目录全量或[仓根 ZIP](../LOCATION_FIX_07.zip)，在应用仓外核验。四张图和 Demo 为冻结原件，校验绑到 reference/design/origin.json；APK 必须用真实 SDK、相机和系统授权。只读参考，不可直接覆盖 Android 项目。

| [01-A 默认](reference/ref/location31-A.webp) | [01-B 精准](reference/ref/location31-B.webp) | [01-D 搜索](reference/ref/location31-D.webp) | [03 已回填](reference/ref/location31-03.webp) |
|---|---|---|---|
| ![A](reference/ref/location31-A.webp) | ![B](reference/ref/location31-B.webp) | ![D](reference/ref/location31-D.webp) | ![03](reference/ref/location31-03.webp) |

[交互原版](reference/ref/Yujian_Location_R3.1.html) 下载后打开。[测区与动作](reference/design) · [原生视觉资源](reference/android/res) · [原型中心](https://yujian-prototype-lab.pan277942135.chatgpt.site/#/review/location/R3.1?view=single&s=0)

- 先读四份文档。KIT 指向含 Contract.md 的绝对目录，执行 python3 "$KIT/tools.py" verify。reference/tools/scene.py 只用于现有常驻 Android 视觉工具生成三栏取样配置。
- Source.tsv、V10.tsv、backgrounds.tsv 分别核验源码边界、五套鱼境与识别三背景。OriginalCases.tsv 保留历史原操作，Cases.tsv 为当次执行。ledger.empty.json、report.tsv、CI.receipt.json 复制到私有 RUN 后填写。
- tools.py 提供校验、保护、资产、结果和 CI 查询结果筛选。apk_probe.py 与 evidence.py 分别核安装包静态子集及同包回执字段。所有脚本都不授予发布权限；没有真机证据不得宣布地图定位可用。
