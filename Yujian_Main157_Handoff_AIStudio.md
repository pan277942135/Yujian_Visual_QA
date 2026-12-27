# 渔见 AI V2.4｜Main 157 停工交接与 AI Studio 定点开发

2026-12-27 · 交接基线 · 应用仓 [Yujian_App_Aistudio](https://github.com/pan277942135/Yujian_App_Aistudio) · 分支 `main`

**决定**　结束云端 Main 157 长任务。Main 原执行者只封存成果、核对推送条件并交接。AI Studio 在最新主干逐项接手。云侧 Codex 后续开发只保留独立识鱼 V10.1。暂停整轮调度，保留历史失败、准入与发布条件。

**状态**　本文已经区分 GitHub 可见成果和云机报告。云机增量仍待核对。未授予整体验收、合并识鱼分支、安装推荐或发布许可。本文是交接记录，不会改写应用仓的执行状态。

## 1. 可以直接继承的代码与证据

| 范围 | 已确认的内容 | 接手方式 |
| --- | --- | --- |
| 远端主干 | [f28920f](https://github.com/pan277942135/Yujian_App_Aistudio/commit/f28920fe11731cf1093887dd7793fd1f5c328b6f) 为核对时的状态提交。该提交记录 Android 行为基线 [7e4e4c1](https://github.com/pan277942135/Yujian_App_Aistudio/commit/7e4e4c1c0438f022fcaf4cd8b0dc5d01878d15c7) | 从交接后的最新 `origin/main` 读取，禁止回退到本表 SHA |
| 现有实现 | [首页 R3 材质、弹层边距、同意与相机权限恢复](https://github.com/pan277942135/Yujian_App_Aistudio/commit/23eec90e3db9b3f7a7a2d989a7f5f338283dbc80)、[等待水光连续性、首张照片填充、详情双面及账号和媒体控件测试](https://github.com/pan277942135/Yujian_App_Aistudio/commit/7e4e4c1c0438f022fcaf4cd8b0dc5d01878d15c7) 已有提交 | 复用已有实现和测试。保留手账 R4、既有识鱼流程与默认开关，禁止整页重写或重复合流 |
| 软件验证 | 原主干记录 1,288 项 JVM 测试通过。[Android CI](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52034756582) 和 [控制面 CI](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52034756734) 成功 | 仅证明对应提交和已执行检查。不能覆盖未提交差量、设备行为或华为验收 |
| 华为与低版本 | [旧华为 NORMAL 构建](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52034756474) 成功。[API 28 独立检查](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52034842066) 中 7 个必跑运行时作业失败 | 旧包不能标作 Main 157 新包。逐组辨别原因，禁止把七个失败都归给同一崩溃 |
| 原验收清单 | [原 157 专项合同及历史数据](https://github.com/pan277942135/Yujian_Visual_QA/blob/7dc452f8ba16c54bc177bb48d2256c52fde2344d/Codex_Yujian_Main_Stability_157_FINAL.md) 记载上期第三轮 54 通过、15 失败、88 阻塞、0 未执行 | 原用例 ID、首败、断言、前置条件与累计预算保留。上期三轮已结束，历史分母 157 不变。后续只把有同源证据的关联项更新到增量表 |

## 2. 云机已经保留、尚未证明进入主干的成果

依据停机保存和重启核对回执。核对时 GitHub 无法按对象 ID 读取云机 HEAD `43c90b4`。断点另有 43 个未跟踪文件，需逐个分类。这一数字不能当作改动源码数量。

| 成果 | 可以复用 | 仍需核对 |
| --- | --- | --- |
| 同账号草稿恢复 | 云机报告已接入账号、识别编号、照片与结果快照校验。测试增加等待可编辑文本就绪后再断言 | 找到具体提交、文件与测试，确认换号隔离和晚到回调。禁止只延长等待或降低断言 |
| 构建与测试 | 云机报告最近增量编译及 15 项定向单测通过，19 组开发验证 APK 和 24 个模块测试包已核对摘要 | 最近报告安装的是 preflight19。preflight20 主包及测试包已构建，未见同包设备通过记录。退出码 130 记录为中断，保留已产生的失败 |
| 私有证据 | 原 157 项台账、补充 P0 断言、首败、调度工具、日志、截图和录屏已在原环境留存 | 原件留在私有存储。按源码、构建配置、APK 摘要、测试环境关联。旧证据仅供复现和对比 |

**上传边界**　公开仓只接收授权的可公开代码、测试与脱敏状态摘要。原始照片、日志、录屏、设备信息、会话标识、凭据、私有台账、含本地环境信息的补丁与调试包留在原私有环境。查不到原件的项目留作待核。

## 3. 未完成项和接手顺序

以下为建议排期。每次只启动一行。不同症状分别留编号，复现后再决定能否合并根因。

| 顺序 | 任务 | 具体工作和退出条件 |
| --- | --- | --- |
| 01 | 登录态保存报错 | 从识别结果点击「保存鱼获」或「保存并补充」。先确定查询、上传、提交、回读或 UI 接管中首个失败点。覆盖有会话、过期、弱网、双击、已写入但回包中断、重试、重启。成功只生成一条本人记录，失败保留可重试草稿，重读原图、手记和鱼境一致 |
| 02 | P0-A 游客迁移及账号隔离 | 验证游客转 A、A 转 B、退出再登录、迁移中断和恢复。首页、详情、手账、缓存与草稿不串号。未证实归属不得显示、迁移或删除。先以隔离数据复现，禁止线上真实迁移。发现隔离风险立即停止有风险操作，优先处置 |
| 03 | P0-B API 28 有记录首页崩溃 | 核对旧系统运行时类型解析，验证 API 28 冷启、滑卡、详情往返、后台恢复和重启，以及 API 36 渲染、软件回退。其余 API 28 作业沿用原首败逐个判断 |
| 04 | 结果与详情 R26.2 差异 | 按冻结图逐点对照原照构图、鱼境翻面遮罩、导航和菜单、全屏查看、信息区与滚动衔接。持续保证翻面不露矩形图片。编辑原型未冻结前不替换页面。避开独立识鱼渲染写集 |
| 后续 | 原失败及受阻用例 | 依能解除的前置阻塞数量排序。逐单关联历史 ID 和邻近回归。只解除前置不算下游已通过。缺实机、图像或服务证据时明确标记 |

本次停止前没有证据证明 Main 157 两项 P0 均已关闭，亦未取得新候选的 157 条同包全量结果、最终华为包和真机签收。保持待验。

### 代码定位

- [YujianApp.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/f28920fe11731cf1093887dd7793fd1f5c328b6f/app/src/main/java/com/yujian/ai/YujianApp.kt) 中游客走 `guestCatchRepository.saveCatch`，已登录走 `catchRepository.savePhoto`。该版本对识别出的 401 单独提示重新登录。通用报错本身无法确定根因。
- [CatchRepository.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/f28920fe11731cf1093887dd7793fd1f5c328b6f/application-core/src/main/java/com/yujian/ai/catches/CatchRepository.kt) 已提供按 `clientRecordId` 查询和回读校验。重试沿用同次记录标识。不得跳过后端确认、切为游客保存或吞掉异常。后端问题只交脱敏复现和契约差异。
- [GuestCatchRepository.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/f28920fe11731cf1093887dd7793fd1f5c328b6f/application-core/src/main/java/com/yujian/ai/catches/GuestCatchRepository.kt) 与 [CatchArchiveState.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/f28920fe11731cf1093887dd7793fd1f5c328b6f/app/src/main/java/com/yujian/ai/ui/home/CatchArchiveState.kt) 用于追踪迁移和首页归属。登录态报错与历史游客归属问题是否同因仍待证实。
- [AquaGlassUnifiedMaterial.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/f28920fe11731cf1093887dd7793fd1f5c328b6f/app/src/main/java/com/yujian/ai/ui/home/aquaglass/AquaGlassUnifiedMaterial.kt) 为 API 28 排查入口，检查公共路径中 `RuntimeShader` 等新系统类型的可达性，保留新系统材质效果。

## 4. 云端 Main 最后一次操作

1. 仅接续 Main 原工作区。先停本任务新调度，保护在写文件。验断点并检查之后的合法改动，保留原历史。不得再跑整轮、录屏、构建新包或开始修复。
2. 在仓外私有位置留存本地提交、暂存及未暂存差量、必要新增源码和测试、配置摘要与证据索引。核对可恢复性。将每个改动归到已在主干、可提交、仅本地、排除或待核，明确依赖和未提交路径。
3. 按应用仓 [AGENTS.md](https://github.com/pan277942135/Yujian_App_Aistudio/blob/f28920fe11731cf1093887dd7793fd1f5c328b6f/AGENTS.md)、[快速开发规则](https://github.com/pan277942135/Yujian_App_Aistudio/blob/f28920fe11731cf1093887dd7793fd1f5c328b6f/harness/FAST_DEVELOPMENT.md) 和当前控制面复核准入、已有证据、累计预算以及识鱼分支文件交集。不得更改准入规则。只有确认所有待推提交均可公开、可快进、通过必要门槛且不会破坏 V10.1 准入时，才向应用仓 main 普通推送。源码与必要状态检查点分开。不得强推、覆盖或把未验代码放入资源仓。
4. 推送后回读远端 SHA 和 CI。无法安全推送时保全差量，列具体原因、影响文件、可复用途径。不要为等待准入反复跑测试。仅释放本任务拥有的资源，不影响共享服务。
5. 在本资源仓另存一份带日期和唯一后缀的脱敏回执，记录应用仓最终 SHA、代码已推或待推、完成与未完成项、可继承文件和禁止重写路径、证据对应版本、下一单及 Main 停工状态。源代码未同步时明确写出。禁止将本文当作代码推送凭证。

## 5. AI Studio 接手规则

以交接回执和最新应用仓 main 为准。原任务停止写入后，仅处理不与未推差量及 V10.1 冲突的主干文件。冲突路径先做只读诊断，严禁在旧版本上重写已有修复。按应用仓现行授权，优先处理 UI 和交互，涉及账号、数据层或后端的越界问题明确移交。

每单只改一个可复现问题。先列文件、复现和预期，一次集中修改，验证该单全部功能和相邻回归，按仓规保留重试预算。无 Git、SDK、模拟器或账号环境时，注明缺失条件、未测项和复跑方式。每单返回改动文件、源 SHA 或差量、已测与未测、剩余风险。禁止重新开动旧 157 长任务，禁止把局部通过登记成全量通过。

云侧 Codex 只在 `codex/fish-recognition-flow` 推进 V10.1。Main 不碰鱼体补偿、判向、网格游动、全效面板、专属设备及识鱼 CI。双方写集按完整路径核对，遇到共享入口先协调。禁止自动合并。
