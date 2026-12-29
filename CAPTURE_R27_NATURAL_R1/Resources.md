# 资源与验证手册

包根目录称为 KIT。所有工具使用 Python 3.9+ 标准库，基线检查另用 Git。先按 [README](README.md) 还原，输出置于临时目录。工具仅作资源校验、数值复算和记录一致性检查，不能代跑模型、抓取设备或签署产品验收。

## 一、交付内容

|文件或目录|用途|
|---|---|
|Plan.md、Audit.md、Contract.md、START.md|方案、62 条处理建议及源码链接、增量开发合同与启动顺序。|
|tables/sources.csv、r27_files.csv|154 份源码与状态文件的路径、长度、Git blob 和 SHA-256。后表只含已合入的 27 个 Kotlin 文件。两表有重叠。|
|references/receipt.json|固定提交内相关字段的摘录，包含第三轮原账摘要及历史本地包摘要。重验用原账，不能用摘录重建。|
|tables/decisions.csv|逐项记录表。先填写现状和首个拒绝，再填写责任人和候选证据。优先级表示本次调查顺序。|
|tables/ordinary.csv|三种真实入口 × 八路，加 H 另一画幅各一次，共 27 个观察目标。AUTO 保留算法选择。实际可用样本可扩行，已报通过的组同样要复验。|
|tables/scene_matrix.csv|受控对照 45 行。water 为序号，asset 为 trace 中的 water 字符串。prior 列只有历史路线级回执，不能分配到具体鱼境判过。|
|tables/decoupling.csv|25 种资格组合。独立、原照局部、无轮廓、待定及锁后事件。只用于有效高置信成功，真实异常另测。|
|tables/cover.csv、edges.csv|12 个矩形裁切算例和四边 40 个边界样例。几何算例在 420×704 展示窗口，left/top/right/bottom 为保护范围，qualityOK 为样例已知条件，真实窗口另测。EXAMINE 表示复核。|
|tables/repair.csv、turn.csv|36 组未知区与供体区去重预算，以及 7 组缓动角度换算。预算通过仍须看原图与鱼体结构。|
|tables/stops.json、clock.csv|7800 主轨 46 个停靠点，624 行时钟对照。按实际版本更新新表，保留这份历史输入。|
|tables/cohort.csv、observations.csv|配对实测空表。固定人工标签后，分别复制一份观察表记录两个包。|
|references/routes.csv、base20.json、vectors.json、geometry.csv、sample.csv|冻结路线、关键相位、光源向量、旧 13 组画幅和历史样本说明。引用名不代表附有用户原片、候选录像或私有日志。|
|references/ClockRecoveryTest.kt.txt|供 recognition-ui 同包 JVM 测试移植的回归草案。含无回调和未提交。应先在真实工程复现，未在本包内编译。|
|tools/、SHA256SUMS|5 个独立小工具、全包文件摘要。校验后在工作副本填表。|

[原 R27 资源](https://github.com/pan277942135/Yujian_Visual_QA/tree/17a691b1a630e352391d12d1c229639fe46eefe5/CAPTURE_R27) 保留在同仓相邻目录。还原后用 Yujian_Capture_R27_Frozen.html、kit/frames、kit/masters、kit/spec 和 kit/verify.py。含 80 张关键帧、344 个主轨采样、H 额外 20 个、五套鱼境和游动实现参考。原合同、旧画幅映射用于对照。增量包不复制母版，不包含 APK、模型、账号或真实个人照片。

## 二、工具边界

- **verify.py** 重算摘要、清单、矩形边界、预算、角度及 624 行结果，另跑 16 组格式正例、15 组故障反例和配对统计自检。正例是程序构造的格式测试。PACK_ONLY 不能转为测试 PASS。
- **baseline.py** 读取指定 Android 仓根目录，比较当前磁盘 Kotlin、HEAD、已获取 origin/main、3550a874 旧基线和 R27 受测树。pinned27Changes 非空须查真实差异，勿覆盖后续修改。MISSING 等可能源于浅克隆，先核对象和历史。资源、签名、开关、控制面和包出处需另查。
- **clock.py** 输出 CSV。10/15/30/60/90/120Hz × 640/1291ms 转向 × 26 种输入 × 两种策略。含正常、6 个位置各两种卡顿长度和模式、25 秒后台。MAIN 按固定代码数值计算，TRIAL 限制长期积压。NO_SUBMIT 是把该段未提交的累计间隔合并计算。正常整数毫秒采样有约一帧量化误差。未模拟 GPU、模型、渲染丢帧及设备调度。
- **trace_check.py** 每次一份标准路线 JSON。发现矛盾或明显压缩则退出非零。CONSISTENT_ONLY 仅表示所填字段自洽。工具不读取实际录像、核对文件内容、评估美感或证明真实有效。混合路线、减动、异常和取消单独验证，不强行改填。
- **paired.py** 使用固定母样本，只有相同编号、相同入口与测试配置的普通实录逐对比较。单边缺失和新增危险结果另列。即使有配对改善，也不能把未测样本算通过。结果为描述性统计，数字需对原始证据复查。

~~~bash
python3 "$KIT/tools/clock.py" > "$d/clock-local.csv"
cmp "$d/clock-local.csv" "$KIT/tables/clock.csv"
python3 "$KIT/tools/trace_check.py" "$d/trace.json"
python3 "$KIT/tools/paired.py" "$d/cohort.csv" "$d/before.csv" "$d/after.csv" > "$d/paired.json"
~~~

后两条命令需真实数据，仅在采集后运行。按固定样本报告比例时同时列注册数、匹配数、缺失数、分子分母和退化个案。不能在包内原表填写后继续拿旧摘要校验。

## 三、实测数据格式

**基础身份**　JSON 一次只记录一条普通成功目标或标准受控轨。source 用实测包的 40 位 Git commit，apk 与 capture 分别为实际包和录像 SHA-256，小写十六进制。entry 可用 CAMERA、CAMERA_ALBUM、HOME_ALBUM。layout 取 FRAME 或 FILL。route 取实际 A–H，water 取五个资源键之一。evidenceClass 取 ORDINARY、CONTROLLED 或 INJECTED，injected 为布尔。真实普通入口必须为 false。sameAttempt、business、motionReduced 分别为同一次尝试、高置信 HIGH、系统减动状态。其他诊断记录与原始证据一起保留。

**路线**　bearer 取 DETACHED 或 PHOTO。motion 取 SWIM、STILL、DRIFT、PHOTO。light 取 TAIL、BBOX、NONE。标准 G 记录锁前 TAIL 与 lostAfterLock=true。terminalMask 取 VALID 或 NO_TRUSTED_CONTOUR。locks、launches、handoffs 为计数。edgeInsideLeak、outerEdge、resultConfirmed 为布尔。baselineJumpDp、waterJumpDp、photoJumpDp、bodyJumpPx、textOverlapPx 为相邻端点差或交叠量。frameMs 为实际采样帧周期，resultPtsMs 与动作采用同一时间原点。

**光路**　非 H 填写 gatherEnd、lockPoint、beamOrigin、beamEnd、shutterUpper 五个 [x,y] 物理像素坐标，以及 lockS 和 arrivalS。E/F 另给 lockOutline 的投影点对数组。H 不得传虚构坐标。相邻坐标跨视口时先变换到同一坐标系。

**动作**　actions 为按动作名索引的对象。每项含 visiblePtsMs 三个递增毫秒、frameRefs 三个真实不同帧引用、pathVisible 与 midMeasured 布尔值、activeMs 有效时长。每次保留更多原始帧，在摘要中取首中末。动作名按下表求并集，禁止用额外动作遮掩缺项。

|适用条件|动作键|
|---|---|
|所有标准成功目标|charge、shatter、cyan、gold、ink、glint、handoff|
|A–G|scan、outline1、outline2、scaleGlint、wave、peak、gather、beam|
|A/B/C/E/F/G 标准独立鱼|rebound|
|A/C/E/G|tailBend|
|A/E/G|travel|
|FRAME|edge，非 H 另有 inflow|

**配对数据**　cohort.csv 每个 case 只出现一次。case 为匿名的样本和重复序号组合，entry 同上，setting 指代固定设备、输入方向、系统、构建类型、显示及采集条件。人工预标 fillEligible 取 Y、N、UNKNOWN，movementEligible 取 FULL、LIGHT、STILL、PHOTO、UNKNOWN。先锁定同一组预期可正常成功的普通输入，失败仍计入，负例另外列安全账。

observations.csv 分成 before.csv 和 after.csv。每份只对应一个构建。source、apk 同上，evidence 填脱敏证据位置，observedRoute 写真实路线或失败节点。status 为 OBSERVED、BLOCKED 或 NOT_RUN。OBSERVED 表示有实际观察，可包含失败。safeFill、fullSwim、lightDrift、complete、handoff、unsafe 用 0 或 1，unsafe 越低越好，complete 要求全程适用动作安全可见且接管确认。失败保留实际可见项。resultMs 仅填有效结果出现的正毫秒数，未到达留空。未观察不填指标。pairedDeltaPp 为配对数据的百分点差，耗时分位采用最近秩法，匹配量一起报告。
