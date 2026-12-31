# 06 真机现象与最新 Main 的排查顺序

## 1　证据等级

用户标明的测试版本 [6c82676 · 06](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52926670483/artifacts/18314458190)。素材 SVID_20261231_172117_1.mp4，私有原录屏 SHA-256 `57c238e3345218a72d481b693dea3f10844e1587f01225184bc1fffd2a75fd0e`。原视频流 868×1920，1402 帧，约 24.10 s。该关联基于用户说明，录像不自证 APK 哈希。公开包只取与缺陷有关的静音脱敏片段 [06-review.mp4](evidence/06-review.mp4)，从原片约 12.20 s 开始，432×956，24 fps，205 帧。顶部及账号区遮挡为脱敏处理。使用原录屏时间，切片时间约为原时间减 12.20 s。后续查看原图的一帧仅保留水槽区域。

|原片时段|肉眼或近似量测|需要实测，不能由录像推出|
|---|---|---|
|12.20–13.95 s|两条竖放鳜鱼，靠近的腹部有重叠风险，目标沿左鱼描边|是原分割先截断，还是后处理先排除像素|
|14.00–14.75 s|左鱼脱离原图，右腹出现长直边。保留星点、水面和原有快门|哪一个屏障删掉哪些像素，是否已拿到可信 proof|
|14.50→16.00 s|鱼体纵向可见跨度约 778→365 px，有收身动作|此时与结果 B 面的几何、方向和入口不能混算|
|16.00→18.25 s|可见区域近似中心 (306,813)→(444,810)，向右约 138 px 即 15.9% 屏宽。头仍向上偏右，首末相对竖直约 8°|横移不证明沿头向前游。要区分没判出头、无背腹、路径失败、实际渲染覆盖|
|约 18.9–20.7 s|回到结果原照，出现省略号，画面未见鱼境切换。水光衔接变化另列观察|没有日志不能确认按钮消失的具体门禁，不能据此给长巡游判定|
|约 21.35 s 至结束|原图查看可见两鱼，返回结果。提取 [pair-screen.jpg](samples/pair-screen.jpg) 供复现|不含本次从 B 面保存、详情冷开。该帧经过录屏和转码，不是原始相机文件|

[tracks.tsv](evidence/tracks.tsv) 是原视频 20 Hz 抽样后按 0.25 s 列出的诊断量。裁区左上 (64,320)，大小 600×944，屏蔽左侧 80 px、上方水面及星点干扰，以 R>B+10、G>B+3、24<R<242 取近似前景。x/y low/high 为 0.5% 与 99.5% 分位，cx/cy 为该颜色区域均值，倾角取上下约 13% 区域的中位横坐标差。该表只作定位，不作真实 M0、解剖真值、轨迹通过证据或 B 面样本。此前用户另报结果 B 面过大、原地动，必须在普通入口独立录满 15 s。

## 2　逐点核源码后再归因

下表以 [应用 B0](https://github.com/pan277942135/Yujian_App_Aistudio/tree/8a1a26e96ae0019969b74bff2fdde4fb1c57c573) 行号导航，完整路径与 Git blob 见 [Source.tsv](Source.tsv)。运行时先比 B0→B。以下是风险与验证点，不是对旧包运行日志的猜测性复原。

|顺序|B0 代码事实|必须取得的本次因果证据|
|---|---|---|
|1|RecognitionSubjectAttemptRunner 59–139 将图片、框和 attempt 绑定，MagicTouchPromptMapper 21–51 从框发正提示|框投影、主鱼 id、M0、两条鱼的各自种子与首次切边位置|
|2|VisibleSupport.kt 207–241 在 owner.blocked 时，置信度 ≥.35 的其他框与采样格相交就可能进入 unsafe，随后调用 MotionIsolation.select。另有源像素不符和边缘剔除|按原因拆开竞争框、边界、异源与隔离各自删掉的面积。对照邻鱼真实轮廓和被误删腹部。检查原片和网格两套坐标|
|3|VisibleSupport 267–298 在隔离后定支撑和方向。SwimEvidence 284–307 的嘴/鳃项可为 NOT_RUN，MotionHeading 19–31 与 69–110 对冲突、弯曲、眼部及尾柄有保守判断|同一输入输出原始、运动补判、Pose R1、原图复核和仲裁，分开“未跑、看不到、判断矛盾”|
|4|RealmMaster.prepareSwim 376–394 中，无头向和转弯、直游都失败均可能进 CURRENT。Swim 的无向平移可到约 16%W，原角度可不变|核 rawHeading、retry、dorsal、turnReject、forwardReject、currentCause 和最后送绘。15.9% 只提示可能，不能反推分支|
|5|RealmBase.seal 74–84 可保留无方向的真实鱼体，运动补判不会自动成为归档原判。RealmEligibility.display 按 verified；RealmMaster 184–204 的可用性须核真|记录 proof、verified、canArchive、完整性旧诊断与场景各项，禁止用方向结果写存档资格|
|6|FishScanRevealScene 1049、1375–1410，FishScanResultHandoff 113–135 存在 token、有限缓存、proof、可交付对象与场景条件。领取帧和拿到资产为两条路径|按同一 owner 顺序跟踪 register → offer → detached → publish → consume/asset → clearAttempt 的实际时间及引用释放。确认取消或新 attempt 不误清当前结果|
|7|RecognitionResultScreen 429–438、1408–1419、1768–1771 依赖 enabled、hasScene、actual==expected 及非空 attempt。ResultControls04 约 66 决定是否显示|标出第一个缺失条件和可见按钮边界，复核 A 可操作、B 首帧和还原。找不到可信对象不得强开|
|8|PondBody.heading 24–39 要求同时拿到轴和转角。PondSession 165–191、218–242、315 附近有 15 s 准备上限和 2 s 表面等待判断。RealmDrift 16–36 在传入原框绘制，位移受最小边距和 0.14 倍跨度限制，有向分支渐趋固定|记录进入 B 后究竟走 PondMotion 还是后备层、真实尺寸、GL 状态和生效时间。上限不等同实际等待。近边大框可令位移趋零|
|9|YujianApp 3227–3278 取交接对象并 resolve，失败有“请在详情重试”。RealmArchive 243–300 包含准备、恢复和归属处理|核 staged 对象是否在移交前被清空、磁盘绑定结果、同记录可解码、失败重开是否重写业务数据|
|10|FishRecordDetailScreen 377–412、679、1224、1426–1427 有旧菜单恢复与恢复态。LocalRealmRecovery 25–68 校验游客、原图、代际及摘要。HomeRealmBody 68–100 在无头向时可能看轮廓和质心|删除手动恢复交互及遗留提示，保留权限边界。复核重建冷读、详情恢复后的可见态及首页是否自行反判|

## 3　历史欠账与保护

[R2 遗留清单](History.tsv) 以应用仓实际报告为准。按 PASS / FAIL / BLOCKED / NOT_RUN 记录。01 与首页 R21 不虚构同口径数字。首页 R3 单列最近一次复合结果。重点处理 02 T03 变体、T06 视口、T09 景与旧档、T10 材质降级、T12 交接取消和 06 G02/G04 的缺证。08 有自己的新证据，不得把新结果回写成原专项已通过。

### 签发前追平 HOME_REALM_R3

B0 已含 [HOME_REALM_R3 实装报告](https://github.com/pan277942135/Yujian_App_Aistudio/blob/8a1a26e96ae0019969b74bff2fdde4fb1c57c573/harness/reports/HOME_REALM_R3/REPORT.md)，来源为 [首页 R3 合同](https://github.com/pan277942135/Yujian_Visual_QA/tree/95e7b648b8ea3212fc8bb9738e9dfe62aca5949b/HOME_REALM_R3)。从 07 主干 e6797bf 到 8a1a26e 的 16 条变化中，与本题直接相关的为 HomeRealmBody、RealmArchive、RealmMotion 和新增 RealmSchool 等。HomeRealmBody 20–44 按记录和摘要解档，67–101 的头向和垂向纹理装配仍须检查。按画面最终背部方向验证，不把中间坐标系的正负号直接当翻肚结论。RealmShoal 36–62 核附件修订、摘要和主伴鱼，RealmWorld 37–44 与 80 后负责世界时间和群游。共享纹理寿命及归档显示层版本不能破坏。

首页 R3 复合结论为 0 通过、7 失败、26 阻塞、5 未执行。17,495 行轨迹公式对照无超差，实际录屏仍有入水断帧、旧竖鱼与新横鱼同屏、软件图形不达标等问题。08 只对新增的身份与姿态接入负责，对照 B 判别“主鱼被误复制”和原有入水交接遗留，不能借此重做首页。

### 两版 CI 不能混写

1. 本次 B0 的 [Android CI 52946955723](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52946955723/job/163926815940) 首败于 Verify Android module boundaries。RealmWorld.kt 第 5 行和 RealmShoal.kt 第 8 行均有 v3 通配导入。检查器分别报告 water/time/target 与 scene/retained/ready 共 6 项。日志证明静态检查失败，不证明实际跨模块调用了六个内部 API。[控制面 52946955684](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52946955684) 成功。先在实际 B 运行 python3 scripts/ci/verify_android_module_boundaries.py 并核对首错；只在确实存在相同问题时收窄导入并复跑。
2. 前序 e6797bf 的 [Android CI 52939437043](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52939437043) 在 1,835 项单测零失败后，可信 main 地图 QA 身份校验失败，日志给出 BLOCKED_CONFIG，涉及地图 Key 和 QA 签名配置。[控制面 52939437152](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52939437152) 成功。新一版在更早步骤失败，无法据此断言地图配置已经恢复。不得关闭地图、用假 Key、降级签名或修改 CI 绕过 07。
3. 上述历史均不能替代 08 推送后同 H 核验。先标 B 已知问题，再将新增问题和缺证单列。
