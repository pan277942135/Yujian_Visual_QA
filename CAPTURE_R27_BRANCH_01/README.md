# 渔见 · 识鱼专线与 UI 并行开发

**任务**　YUJIAN_FISH_RECOGNITION_FLOW　　**分支**　[codex/fish-recognition-flow](https://github.com/pan277942135/Yujian_App_Aistudio/tree/codex/fish-recognition-flow)　　**本次阶段**　CAPTURE_R27_FIX_01

[识鱼专线启动](START.txt) · [给原 Main 的同步提示](MAIN.txt) · [隔离与交接操作](Runbook.md) · [原开发及验收合同](https://github.com/pan277942135/Yujian_Visual_QA/tree/aab7e3c4b0fa45de4a41539f47272777e25dd73c/CAPTURE_R27_FIX_01)

## 已核验的分支与门限

|事项|事实或处理|
|---|---|
|旧分支|9dc8d2e167833908acf26164f40c3b192e85de11 是 aa68466 的祖先，落后 33、独有 0。以非强制快进保留历史|
|首次对齐|[aa68466](https://github.com/pan277942135/Yujian_App_Aistudio/commit/aa6846639b579649f6df993ec08ff2c23a6b8a53)，[分支准入](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52479354551) 通过。旧阶段授权止于 V10 R26.2|
|R27 登记|[c82e335](https://github.com/pan277942135/Yujian_App_Aistudio/commit/c82e335a66538d2c7d17bfc7bcfe4a104c062de5) 只更新阶段合同、验收描述、授权摘要及回归，不扩大允许修改的路径、发布权或失败预算|
|状态检查点|[4a7b017](https://github.com/pan277942135/Yujian_App_Aistudio/commit/4a7b017dfa321fa0b3ae64466c917004dfb9a9cf) 只更新两份状态文件。原 UI 的阶段、首败与历史证据保留。分支同步时 Main 与分支同一提交，尚未产生产品改动|
|实测准入|[Main 52480281094](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52480281094) 和 [识鱼 52480475030](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52480475030) 均已通过。相同 SHA 的两次工作流按分支核对。启动时必须重新查最新引用|
|职责|Main 保留首页、详情、公共宿主和最终集成。识鱼使用现有专线，默认只写识鱼模块及其测试。用户原片、工作片段、日志和完整证据均保留在私有目录|

## 开发顺序和达标条件

|顺序|行动|验收重点|
|---|---|---|
|01|固定入口、真实主鱼、样本预标、APK 和同一尝试的蒙版。重放 13 张原归档，分别列出原机、独立真图、历史与受控组|R1 高置信 12 张的 2 SWIM、10 PHOTO 是档案基线。三次真机逐图拒绝码待证，不能把相似背景视为同一张|
|02|按入口、真实轮廓、独立图层、修补、方向、窗口采用、路径、网格和屏幕定位首败。先查 held / wide，再对照 gui / yellow 和接触、截断、歧义反例|修补资格与原样展示资格解耦，真实断裂和污染保持拦截。运动证据必须是主鱼沿头向移动及非刚体尾摆。快门双鱼、光点、原照平移和重复姿态不能计功|
|03|在最早可见原照确定一次安全矩阵。检测和 M0 后到不再重算底图，转正空间只调整独立鱼层|能安全铺满则直接铺满，否则最大安全等比展示。相同视口直到退场 / 正式交接前构图变化 0 次，累计偏差 ≤1 物理像素。禁止等模型后才出图|
|04|按拍照、两相册入口、真实识别、扫描、起波、主鱼、聚光、凝字、结果、翻面、编辑保存、详情、回首页和重启复验|单次唯一接管、数据和图片身份一致、不重复识别或保存。分段记录选图到首图、推理、分割、准备、实绘、结果 ACK 与总耗时。空档、缺测和硬件限制如实列出|
|05|同步最新 Main 及共享文件变化，按实际权限做受影响全测、集成和独立审查|软件、设备、CI、正式视觉与发布分列。不得改写旧轮数或自动合并|

适用判据以 [Main 登记合同](https://github.com/pan277942135/Yujian_App_Aistudio/blob/c82e335a66538d2c7d17bfc7bcfe4a104c062de5/harness/task_contracts/YUJIAN_FISH_RECOGNITION_FLOW.md) 和前述 P0 合同为准。53 组基础用例按适用条件展开。保留 R27 八种路径与五境。全游最低可辨性筛查沿用 P0 合同的净行程与累计前移均 ≥5% 视宽、后段摆动峰峰值 ≥max(3 px,1.5% 体长)，至少一次完整换向周期。真实安全、屏幕取证与原速观感还要分别通过。

## 范围划分

- **优先独立写入** recognition-ui/src 下的 v3 主体、投影、时钟、图层、网格、对应测试和必要的同模块非共享调用。原生识别、模型运行时、结果组件只在有直接首败证据且通过现行授权时定向修改。不得换模型、调低业务门限或放宽残缺与污染保护。
- **只读联查** Home、Detail、IdentifyScreen、YujianApp、CameraBindingSlot、RecognitionImageStore、公共快门、首页与详情转场、全局资源、构建配置、横照裁切、共享业务数据。确需联改先把调用契约、原因、最小差异和验证方法交原所有者。原授权允许部分文件也不能并行抢写。
- **Main 独占** 可信控制文件、任务注册、工作流、项目状态、完整接管、最终集成。识鱼诊断报告默认留在仓外，禁止为上传报告绕过允许路径。
- **停测记录** FLOW_R2 旧账仍为 JOINT_DIAGNOSIS，原 3/5 可启动为 0。DETAIL_FIX_01 的 3/3、HOME_FIX_01 自己的上限均独立。旧失败不得借分支重新计数。软件与定向诊断按现行规则进行。新范围按正式状态机核定，不预支设备轮次。
