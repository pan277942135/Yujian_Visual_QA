# 两项 P0 的证据与根因

核查点为 [Android main aa684663](https://github.com/pan277942135/Yujian_App_Aistudio/commit/aa6846639b579649f6df993ec08ff2c23a6b8a53)，2026-12-29。与 [9dd0169 对比](https://github.com/pan277942135/Yujian_App_Aistudio/compare/9dd0169969f6e241b91d06e1b032386e5bb7339e...aa6846639b579649f6df993ec08ff2c23a6b8a53) 的两笔为详情及登记。识鱼代码未变。引用行号属于该快照，按 [源码索引](evidence/source-index.csv) 的路径和 Git blob 复核。大部分符号位于 [recognition-ui/v3](https://github.com/pan277942135/Yujian_App_Aistudio/tree/aa6846639b579649f6df993ec08ff2c23a6b8a53/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3)。

## 1　先看屏幕发生了什么

一次连续真机录屏，约 56.23 秒，868 × 1920，三个相册选图流程。原照片头尾完整、无遮挡为现场说明。下列均是视频内秒数，代表帧和估计边界精度约 0.1 秒。公开包仅存[脱敏时间表](evidence/device.csv)，不含个人原片、录屏和账户数据。

|编号|首图|整张照片放大|估计扫描开始 S0|真实轮廓 / 闪点|聚光位置|快门双鱼 / 鱼名可读|接管开始 / 结果可见|
|---|---:|---|---:|---|---|---|---|
|P01 持鱼|7.1|8.7–9.0|10.0|11.5 / 13.0|15.0 中部附近|16.5 / 17.0|17.4 / 17.9|
|P02 金色鱼|25.1|27.2–27.6|28.0|29.5 / 31.0|33.0 中部附近|34.5 / 35.0|35.5 / 35.9|
|P03 草地鱼竿|44.1|45.6–46.0|47.0|48.6 / 50.0|52.0 尾端附近|53.5 / 54.0|54.4 / 54.9|

- **主鱼游动 0/3，二次构图 3/3，结果可见 3/3。** 重点回看约 13.86–17.28、31.86–35.28、50.86–54.28 秒。原照主体未退，主鱼未独立缩身、转正和前行。第三条尾鳍有描边，鱼和鱼竿的相对位置仍未拉开。第二条约 29.5 秒的局部轮廓收折值得核对 M0 和原照纹理，不据此判定用户原图缺尾。
- 同一画面内可以同时有真实描边、光点、引光、快门双色小鱼和静止主鱼。外观最符合保留原照的 PHOTO。前两次疑似 F_LOCAL，第三次疑似 D。尾端聚光不保证可分离。仅从画面不能排除停帧、遮盖、降级等其他路径。
- 从相册退场至首图约 0.2 / 0.2 / 0.3 秒，首图到 S0 约 2.9 / 2.9 / 2.9 秒，S0 到接管约 7.4 / 7.5 / 7.4 秒，接管至结果约 0.5 / 0.4 / 0.5 秒，合计约 11.0 / 11.0 / 11.1 秒。录屏没有模型起止或结果帧回执，勿当作推理耗时。逻辑相位与视频实时时间分别报告。
- 未建立实装 APK 与 SHA、三张正向原片、对应 M0、运行日志和绘制回执的一一关联。**已确认现象、源码因果链和历史拒绝分布。三条真机逐张首个失败条件待同包取证。** 禁止按鱼种或相似背景把 P03 对号成 rod。

## 2　历史数据能证明什么

复算 [Android 归档](https://github.com/pan277942135/Yujian_App_Aistudio/tree/aa6846639b579649f6df993ec08ff2c23a6b8a53/docs/reports/CAPTURE_R27_NATURAL_R1) 四张原表，原候选产品提交 [8c7f890](https://github.com/pan277942135/Yujian_App_Aistudio/commit/8c7f8905c484b0029f13d5c702f8bfda66330c13)。按 fixedCohort=1 取 13 条，排除额外的 home / camera。edge 进入低置信确认。其余 12 条有接管回执。详见 [逐样本连接表](evidence/r1.csv) 和 [可复算脚本](tools/audit.py)。

|首个已记录的决定|样本|后续表现|核查优先级|
|---|---|---|---|
|分离且规划 SWIM，2|gui / yellow|A / E，各 84 次网格采样，记录位移 39.60 / 52.29 px|回归基准，不能以计数宣称肉眼通过|
|进入准备后 BODY_UNSAFE，5|held / wide / rod / flat / tall|前四 D，末条 F_LOCAL，均 0 网格|优先拆开修补、结构安全、姿态三类证据|
|准备前 BODY_PARTIAL，2|palm / spot|D，网格字段空|核原片、M0 和边缘分类|
|准备前 BODY_CLIPPED，2|low / front|D，网格字段空|核原片真实截断和缩放误判|
|CONTACT_REMAINS，1|tight|F_LOCAL，残留记录 4402，网格 0|保留硬反例，定位接触判据|

12/12 的前后路线及拒绝条件相同，routeCheck 全 PASS，actionCheck 全 BLOCKED。预标仅 gui、yellow 为 FULL，9 张高置信预标 PHOTO、1 张 UNKNOWN。**2/12 是这组样本内日志走 SWIM 的比例，不能外推故障率或把 10 张一律改判。** 旧回归会奖励复现降级，未能发现新场景漏游。旧 FILL 从 1/12 到 5/12 也不衡量构图是否稳定。9 份可对齐 before / after 矩形全部改变，其中 5 个目标 FILL、4 个目标 FRAME。另 3 份缺投影记录。仅查 FRAME / FILL 枚举会漏掉同类内放大。

## 3　P0-01 的生产链路与可证伪定位

|顺序|已核实代码|影响与定位动作|
|---|---|---|
|业务与原始轮廓|FishScanRevealScene.kt 556–592、640–682，FishScanRenderAssets.kt 88–141|成功且有本次真实 M0 才有主体演出。低置信、无鱼另行处理。检查普通入口实际构建开关、owner、ROI 和完整性。R1 有两个正例，不支持全局无游动能力的解释。|
|分离资格|FishScanRevealScene.kt 640–682、821–825、1369–1396，RealmMaster.kt 813–837|重叠、不可独立、edgeCut，以及未符合例外的非 FULL 等在 makeWave 前被拦。即使 PREPARING，仍可能因身份、工作图、资源或构建异常没有 master。真实轮廓仍能建立 optics。记录第一条失败及后续未执行项。|
|独立展示图层|RealmMaster.kt 364–407，UnderwaterFinish.kt 75–195|先生成合格鱼体，才到 prepareSwim。鱼体图层失败，调大游速、尾摆或延长演出都不起作用。对照 finish 拒绝、返回空和异常路径。|
|采用与锁定|RealmMaster.kt 38–56、98、140–155，V131.kt 40–56|候选暂存和窗口正式采用是两件事。现代路径到锁定要看 token、consumed、window.start 和 finish.complete。PREPARING 只表示开始，不能当最终理由。|
|动作与绘制|ScanWave.kt 35–43，FlowR2MainLight.kt 27–32，FishScanRevealOverlay.kt 287–306、354–367、438–446，FishScanRevealScene.kt 904–912、1116–1156|localOnly 或 master 未通过，onPhoto 为真。原照与局部光效继续，鱼境退景、独立主鱼及回弹受限，仍可取真实尾端或轮廓中心。独立层获准而路径空时才检查 STILL，随后检查 DRIFT / SWIM、实际网格可见与结果接管。|
|真实运动|RealmMaster.kt 203–227、268–310、334–350，Swim.kt 97 附近、215–257|安全网格回退可复用 lastSafePose。累计 draw / mesh 次数不排除同姿态重复绘制。规划距离限于 5.5%–22% 视宽乘候选系数，最小可至 1.375%。即便路径获准也可能不易察觉。|

### 关键缺陷一　不适合修改的区域会阻断完整原鱼展示

1. BodyProfile.kt 79–121 的 Gap.safe 约束局部修补几何。BodyRepair.kt 46–51、87–100、243–252 会把不宜补的区域标成 PROTECT 或 UNCERTAIN。它们也可能来自天然鳍间凹口。
2. RepairReview.kt 10、30–36、67–68、128–142 将未获接受的块、实际断裂及修后新缺口累计到 remaining，safe 要求清零。RealmMaster.kt 917 还要求 rawGaps 全 safe。UnderwaterFinish.kt 122–144、190 附近依据 natural 或 safeToInspect 决定 complete。缺少对保持原样且完整的 M0 单独复核的通用路径。
3. 天然凹口特例较窄。FinEvidence.kt 65–71 等要求特定鳍口组合。TrunkEvidence.inspect 156–210 依赖眼、躯干及背腹证据。natural 215–250 逐列查至裁剪边界，外缘邻点 RGB 距离大于 40 或射线路径存在 skin 色值等即可失败。远处草地纹理、肤色色块和真实连手必须分开举证。现有 natural 路径还会整体清 remaining，不能扩大成无条件豁免。
4. **held、wide 是查因切口。** 二者 trunk=true，方向 IRIS_TRUNK_PEDUNCLE，转角约 −0.01634 和 −0.00548 rad，unknown=0、residual=0。held 有 3 个 UNCERTAIN，wide 有 1 个 UNCERTAIN 加 1 个 PROTECT。remaining 为 3 / 2，exterior=false、natural=false，两条均 BODY_UNSAFE。此处已经能确定拦截点在批准独立层之前。哪一列外缘失败、真实解剖是否安全仍须复核。gui、yellow 的 remaining=4 也能游，因其分别获得天然证据，日志中的 remaining 是复核前数值。
5. rod 的 BODY_NARROW_OR_BROKEN、flat 的 BODY_DISCONTINUOUS、tall 的 TAIL_AMBIGUOUS 分别重算。SwimEvidence.kt 127–171 的主轴分桶和连续五桶质量检验与日志中的横纵切片跨度定义不同。rod 的 span=105、thickness=226 不能直接推导通过。记录主轴分桶、连通路径、自然尾柄和实际断口。不能笼统撤销保护。

### 关键缺陷二　暂未采用与已拒绝存在混用路径

FishScanRevealScene.kt 291–327 在视口重建时将 wave?.onPhoto==true 传给 makeWave 的本地展示参数。候选已暂存、窗口尚未锁定时，finish 可以尚未生效。此时把临时 onPhoto 当成永久禁用，重建结果可失去 master，后续重投影无法采用原候选。这是静态可达性风险，须在真实调度顺序下验证该窗口是否可达，不归因给本次三条未见明显转屏的样本。对照同图不重建、重建前后及不同锁时序，回传事件顺序。

## 4　P0-02 的直接原因

LiveCrystal.kt 341–392、ScanProjection.flow 79–100 等负责首张照片。常规初始有框宽度上限在标准比例下约为 584 / 694。FishScanRevealScene.kt 781–815 在主体到达后重新合并 M0 框与置信度 ≥0.35 的检测框，按准备状态传入 protectMotion，再调 NaturalFraming.select，准备下一张底板，插值 360 ms 后替换 original、timeline.retain 和 timeline.projection。这是 R1 明确允许的后到构图策略，现由用户新要求覆盖。录屏三次放大约 0.3–0.4 秒，与源码一致。减动只会跳过插值，底板仍能换，删除动画时长不足以消除跳变。必须从首个实际可见图像统一矩阵、裁切、圆角和所有消费者，同时保护有意的结果回位。

## 5　修复顺序

先在原包或可重建基线上插桩，逐图确定首败。若首败是构建开关、时序、对象身份或实绘遮盖，先修该处，保留其余安全审查。对稳定出现 BODY_UNSAFE 的图做原样复核和反例成对试验。对 PARTIAL / CLIPPED 追至原片和网格。再合并首帧投影，重算路径包络，两项交叉复验。无实证不要预设某个阈值必改。详见 [开发合同](Contract.md) 和 [验收](Verification.md)。
