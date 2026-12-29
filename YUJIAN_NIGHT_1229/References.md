# 来源与版本

执行入口必须固定本目录的提交 SHA。产品基线则在运行时重新 fetch，以下为编制时观察，不能用来硬重置 main。旧资料只继承产品判据、素材和历史，不叠加旧轮次、超时、停测或 BASIC_PUSH 的执行指令。

## Android 与历史候选

|项目|核对点|
|---|---|
|Android main|[f23ebd31be219744083580c99a0ccb0006402b66](https://github.com/pan277942135/Yujian_App_Aistudio/commit/f23ebd31be219744083580c99a0ccb0006402b66)|
|远端识鱼|[4a7b017dfa321fa0b3ae64466c917004dfb9a9cf](https://github.com/pan277942135/Yujian_App_Aistudio/commit/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf)，编制时 main 比其多 6 个提交。实际进程需取两边最新对象|
|R1 测试候选|本地 `8582f29bef9337e25e190ac7ff92d06f292923ba`。据历史交接分支领先当时远端两个提交。编制时未能从 GitHub 核验此对象，务必到原 GCP 本地查证|
|历史 R1 APK|SHA-256 `2a086d704cc86a497e1ad053dc4098022c70310e91dcf36bcb72e7ab1a20b983`，不可误当新包|
|结果基础开发|[bdafe75b](https://github.com/pan277942135/Yujian_App_Aistudio/commit/bdafe75b9bff3322e94fdcb9e71bb3e5629bcbbc)，本次恢复设备回归|
|UIUX 基础开发|[05d7e0db](https://github.com/pan277942135/Yujian_App_Aistudio/commit/05d7e0dbfab7b3918b5fd9712b0af9de59651ea9)，检查最新差异与实际入口|
|识鱼集成|参考 [Main 识鱼权责](https://github.com/pan277942135/Yujian_App_Aistudio/blob/f23ebd31be219744083580c99a0ccb0006402b66/harness/task_contracts/YUJIAN_FISH_RECOGNITION_FLOW.md) 与 [快速开发](https://github.com/pan277942135/Yujian_App_Aistudio/blob/f23ebd31be219744083580c99a0ccb0006402b66/harness/FAST_DEVELOPMENT.md)，运行时读最新同名文件|

## 固定资料包

按同仓链接 SHA 下载对应文件、核摘要、检查解压路径并在仓外核对包内清单。不得把 QA 资源打入 APK。优先复用已校验的原 VM 本地副本，校验不符重新取固定版本；确实缺失仅阻塞依赖项。原图与账户资料始终留在授权环境。

|资料|用途与绑定|
|---|---|
|[R1 联合诊断](https://github.com/pan277942135/Yujian_Visual_QA/tree/22c043efd318575e4a3d77cd7782e8a2d758eff8/CAPTURE_R27_AVD_5R_DIAG_R1)|REPORT.md、motion.csv、timings.csv、cases320.csv、round-summary.json 与 SHA256SUMS。历史计划哈希见 Plan.json。保留 1/5、113 通过、27 失败、125 阻塞、55 未执行，不能将旧数据预填本次|
|[R27 AVD](https://github.com/pan277942135/Yujian_Visual_QA/tree/4877c73dd12ecbc4f138aa6d23456d76d875ecba/CAPTURE_R27_AVD_5R)|Yujian_R27_AVD_5R_Kit.zip · `c8997f524a495ddd323028900bfad527f26668957076de0236fb6ac24cfd48b1`。只读场景、证据、样本关系与实际工具适用性|
|[R27 运动](https://github.com/pan277942135/Yujian_Visual_QA/tree/3b5b145fb086424d483bb45856532cec77609523/CAPTURE_R27_MOTION_R1)|Contract.md、Verification.md、Cases53.csv。运动分流与增强依赖按本次 Motion.md 更新。无需另验 62 项原文|
|[QA_FULL_1228_R2](https://github.com/pan277942135/Yujian_Visual_QA/tree/dc2015374fce314cab75414b9145bae5bdd7c496/QA_FULL_1228_R2)|QA_FULL_1228_R2_Kit.zip · `7031ce123b985aa1556ab4ea6365b3d8924918384a8e4fefefda7a6e079003f8`。仅取 spec/save16.csv 与 plan/cases.csv 注册段，首次体验更新为 UIUX_1229|
|[HOME_DETAIL_FIX_02](https://github.com/pan277942135/Yujian_Visual_QA/tree/22c043efd318575e4a3d77cd7782e8a2d758eff8/HOME_DETAIL_FIX_02)|Yujian_HOME_DETAIL_FIX_02_Kit.zip · `afb0a87db7109fa11e346b59c707ad8227079ad2483f7aceca42bb6dc089e933`。Matrix.csv、Frames.md、H_motion.csv、D_motion.csv 和 References.json 指向的 HOME_FIX_01 与 DETAIL_FIX_01 原始包|
|[RESULT_FIX_01](https://github.com/pan277942135/Yujian_Visual_QA/tree/22c043efd318575e4a3d77cd7782e8a2d758eff8/RESULT_FIX_01)|Yujian_RESULT_FIX_01_Kit.zip · `bf08b274eab6a9b022a48f7dbfb062ef90dd5c9246ab35e085b00211c3cfd5f4`。用 reference/result-1.webp、Contract.md 的产品条款和 cases.csv|
|[UIUX_1229](https://github.com/pan277942135/Yujian_Visual_QA/tree/8a0d487f0c491bb1fbb34c33632c00278850dd6c/UIUX_1229)|Yujian_UIUX_1229_Kit.zip · `cbb4a9a5fb25c9b824fb798ac327e20f9f191a0ba828200278c02e23eaf2ea64`。用原包工具只读核资源，按 UIUX.md 执行验收|

原型中心 [首页 R3](https://yujian-prototype-lab.pan277942135.chatgpt.site/#/review/home/R3?view=pair&s=0%2C1) · [结果 R26.2-R3](https://yujian-prototype-lab.pan277942135.chatgpt.site/#/review/result/R26.2-R3?view=single&s=0) · [详情 R26.2-AC1](https://yujian-prototype-lab.pan277942135.chatgpt.site/#/review/detail/R26.2-AC1?view=pair&s=0%2C1)。如站点后来变化，先比版本与基准图，保留合同指定版本。
