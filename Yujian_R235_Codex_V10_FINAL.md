# AI Studio / CodeX｜渔见 AI V2.4 R23.5 生动鱼境 Android 生产专项 V10 FINAL

**V9 完成交接后唯一执行合同｜三条游动路线 × 三种鱼体材质 × 三套高保真鱼境 × 真实头尾安全门 × 原照连续接管 × 端侧性能闭环。**

生产仓 pan277942135/Yujian_App_Aistudio；资源仓 pan277942135/Yujian_Visual_QA。用户显式下发且 V9 已交接、无竞争写入者以后才执行。上传资源不是启动授权。不提前接入 V9、不修改其他项目，不修改 R23.5 冻结原件。

## 00｜基线、目标、权威与回归
唯一目标：真实端侧识鱼、真实 Mask 与 V9 已认可的鱼体局部修复基础上，完整鱼体回弹后自然缩深并安全游向鱼名正上方，三材质、三水境真实原生渲染，结果/详情B面使用同一次合成配方；识别、原照片与鱼获业务完全不受显示效果影响。
- V9 [冻结包](https://github.com/pan277942135/Yujian_Visual_QA/blob/7fec4558c2de2d3a1da45bccc12475d17931b8fa/Yujian_R22_V9.zip)，SHA256 5ffbf33c9e9d557846c822a8ea385c37e836523d5ca44a4e3a15d3e41f9a525f。先完整校验 ZIP/CRC/内部SHA256SUMS，阅读 README、Yujian_R22_Codex_V9_FINAL.md、qa/Blind.md、验收台账；B补偿与B面不同，B修复与本轮材质B不同。V9真实Mask、保护区域、可信修复、拒绝、盲测、存档和性能门全部继承。禁止为了动画伪造或覆盖原始鱼体，不以游动掩盖缺损。
- R23.5 唯一视觉参考 [冻结 HTML](https://chatgpt.com/library?file_id=libfile_ab1204d3c048819184bcf26a78d8ca70&account_id=personal)，29,518,650 bytes，SHA256 b8b8ed17ae7cba12f14ad75c1365d3851ef54b22a61754685392e4418b90cde2；[冻结记录](https://chatgpt.com/library?file_id=libfile_ffc401dc5874819194a3e44d1d1e4746&account_id=personal)。已知头向草鱼样片仅为视觉参考、非通用姿态及真实Android性能证据。HTML含用户样片不复制公开仓。AI Studio 无Library读取能力时由用户下载后上传任务，继续其他独立开发；视觉对照BLOCKED，不冒充通过。禁止WebView/整屏截图充当产品。
- V7/V8、R20.5、R21.2、V9及R24/R24.1全部有效功能和冻结视觉保留。[R24.1合同](https://github.com/pan277942135/Yujian_Visual_QA/commit/1fbecbe57ff36bdc794bb3d5dc6baa2dc3b3d7af)的水体同源/seam、冷首帧、相机和Detail滚动/翻面、闪光灯、交权不可退化。R24地点/日期、鱼种选择、编辑和两个保存出口保持。首页80%主体安全填充仅作用原片卡、A/B 890ms、首页→详情420ms、返回320ms、保存320ms、确认540ms双波、6200ms正式识别及模型等待独立，全部沿用。本轮不重做水晶快门、凝字、水膜、字体、首页或识别模型。
- 审计可见最新 Main 7402dc6efb1b4106c7858ad8d80d3b2da9bef66f（WaterPlatesPreloader、详情Hero几何）；不是V9已合入的证据。执行时fetch真实最新主线，核对V9最终来源/CI/制品/交接/未结项，实际 AGENTS.md、CONTROL_PLANE_REGISTRY.yaml、WORK_EXECUTION_STATE.json、六层权威与控制面脚本，任何缺授权不得自授/降门。AI Studio无.git标LOCAL_UNVERIFIED，由用户真Git核对，不硬套历史SHA；V9未交接或竞争写入则只做资源检查与研究准备。

## 01｜当前代码事实、接线位置
以下基于 7402dc6 实际读取，执行前重新定位现有V9后的代码，不能回滚至快照。路径详见 source_index.csv。
| 实际代码 | 事实及专项修改位置 |
|---|---|
| recognition-ui/.../v3/FishScanRevealScene.kt 100–420 | scanKey/attemptKey/photoSha/Mask/owner/generation绑定已有；可信 subject/contour、低信/无Mask旁路、Default线程 FishScanRenderAssetFactory.prepare 已在生产调用。V10仅在可信资产、V9结果后独立可缺省准备；失败不变原识别状态、不触发错误的 RENDER_ASSETS_UNAVAILABLE；viewport变化重投影不再推理。 |
| FishScanRevealController.kt | FishScanTimeline/Frame单时钟明确6200ms：3860回弹归位/解体开始、4720揭晓、H=5680、O=6200。pose消费真实S，不新增状态机或逐帧timer。 |
| FishScanRevealOverlay.kt 215–337 | Main R14 master.backdrop/shadow/subject，K06前零新鱼境，K11 cleanReturn。只替换独立鱼层姿态和材质，影/外边框同一网格，保持水体与鱼体保护。 |
| RealmMaster.kt 63–89、112–196、200–296；RealmSpec.kt | raw/background/wet/shade、source/immersed/card/flip/cleanReturn、build/stage/restore，已有母版和两种投影，不另造水境流程。 |
| FishRealmRuntime.kt 19、137–220 | fish_realm/fish_realm.json、catalog/loader/lockForAttempt、加权选择、forced debug和locked.crop。扩展场景资产清单，复用缓存，不新造网络/第二挑选规则。 |
| FishScanBFaceComposer.kt 68–95 | RealmMaster.enabled时旧composer提前return，不能只改旧合成器。实际R14、关态、保存及冷恢复都测。 |
| FishScanResultHandoff.kt；RealmArchive.kt 37–101、109–147 | Frame/master按Attempt发布，旧raw PNG、RealmSpec.VERSION、owner/id/imageVersion、原子存档及迁移删除已有；V10扩展可丢弃配方，不改旧raw。 |
| FishRecordDetailScreen / FishRecordHeroCard / RecognitionResultHeroABFlip | 保留实际R24/24.1已合入的裁切、真实seam、滚动、水膜、分层翻面与原照交权；新材质和水境只进合法B面。 |
按上述真实生产符号复用，建议纯逻辑 FishPoseAnalysis、FishSwimPlan、FishMaterialRecipe、FishRealmPresentationV10，命名服从模块；禁止新建第二个页面/生产识别器。

## 02｜生产正式时钟与Demo时长（P0）
| S毫秒 | 规则 |
|---|---|
| 0–720、720–1720、1720–2220、2220–2420 | 保持真实扫描、慢描、快描、鳞光；不提前显示鱼境或新增材质。|
| 2300–3420 | 真轮廓距离场退景并渐入锁定鱼境，不矩形/椭圆消景。 |
| 3420–3860 | V9鱼体安全真实回弹 1→≤1.06→1。 |
| 3860–4720 | 若方向、路线、安全时间满足，回弹后缩深起游，同时凝字、快门解体不变。 |
| 4720–5680 | 双拨庆祝与安静阅读保留；鱼体到鱼名正上方，不遮字。 |
| 5680–6200 | 原照连续注册接管520ms，单一鱼名与照片落位，O时可正常编辑保存。 |
R23.5四档总时长6.20/7.00/7.80/8.60s，冻结默认7.80（H=7280/O=7800，提前游3860–7280计3420ms，late=4720–7280）。Demo 6.2s短时间本身会静态降级，**不能自动改Android现有6200ms为7.8s**。生产窗口只有1820ms，late仅960ms。安全缩短路线而不是加速度/反转鱼头仍须抵达同一个正确下方终点，若安全规划无法在1820ms完成则 STATIC_REALM，禁止半途裁剪或假装跑完。QA/debug可独立对照四档、三路、三材质、五场景，但用户生产界面不新增诊断滑杆和调试入口。若正式时长三路线均无法安全呈现，专项游动发布关保留，状态 SWIM_6200_BLOCKED，并单独向用户提交6.2/7.0/7.8/8.6原速真实比较，请用户决定是否允许更长正式时钟，不视本合同为该授权。其余材质和水境继续。模型等待W与S不混，准备并行，S锁定后不热替换姿态，迟到静态，绝不增加等待或延迟Result。

## 03｜真实鱼体方向可靠性门（宁愿静止、不能错误）
输入 upright原照、真实Detector ROI、同一Attempt真实MagicTouch M0/原轮廓C0、V9通过的M1/显示alpha。原照/Mask是方向证据，补偿纹理和材质不允许用来判断头。记录owner/session/attempt/photoSha/maskSha/runtimeGeneration/变换/ROI版本，跨线程逐项校验，换图/取消拒绝旧结果。
1. 真实Mask距离变换、PCA、骨架和中心线；剪短鳍支的计算骨架不改Mask，提取长轴、宽度沿程、曲率、真实端区。PCA只能给无向主轴，不标头尾。禁止规定左端、大端必是鱼头。
2. 头尾消歧先复用已有且经真实数据验证的鱼关键点能力；没有则轻量可审计轮廓端部/尾柄尾叉与原照眼、嘴、鳃线索联合，记录正反证。若不可靠静态。覆盖不足分别评估 ROI 128/160/192轻量MobileNetV3-small类 head/tail/eye/midbody/tailbase关键点；没有经过许可的可复用权重不能宣称存在现成模型，训练须另行数据、许可、预算和用户授权，不新做全图第二推理或云上传。模型不可用不阻塞静态水境和材质。
3. 头尾双假设比较，真实多个证据一致，端点落在可信Mask的实际端区；阈值由独立DEV标定并锁定（建议初始置信≥.9、差值≥.25仅实验参数，不是已测可靠性）。前视、正背、严重遮挡头尾、盘曲自交、多鱼/截断、错误变换、无法确定朝向、低置信、迟到等均 STATIC_REALM，记录明确拒绝码；未获可信Mask按原生产 ORIGINAL_PHOTO_ONLY 或既有合法旁路，不能用BBox造轮廓。
4. 真实前进方向 normalize(H−T)，沿连续中心线定局部坐标，任意左右/上下/斜角适配；以真实EXIF/前摄变换避免二次镜像，头不独立抖动，不交换头尾或镜像纹理来造转身。不可完成合法平滑转向则静态。
5. 方向错误/反游为否决项；全静态也不能通过。独立报接受游动的正确率、覆盖率、拒绝分布与失效复现条件，分别报告6200与7.8参考模式。

## 04｜真实连续鱼体网格、路径与接管
用V9可信原纹理和真实显示alpha，连续归一化UV网格（参考48×10格/539顶点/960三角，可按真实性能调整）。用Android Canvas.drawBitmapMesh/drawVertices 或现有可验证 GPU pipeline，禁止 WebView、条带切割和整张鱼横向平移当游动。由真实弯曲中心线和法向求位移，头前11%近刚性，尾部行波由头至尾逐步增幅：参考 w(u,t)=L*A*max(0,(u−.11)/.89)^2.05*sin(φ(t)−2π*1.04*u)，游动A≤.085、原位≤.043，频率与速度耦合；中心线弧长积分近似保持长度，法向随局部切向，保护鱼眼嘴鳃鳞鳍尾叉。不切片开缝、不压扁/拖丝/双鱼、头不独立摇摆。
缩深：在回弹完成后平滑至实际完整鱼占屏宽38–45%（参考42%，不硬写样片绝对尺寸），起游缓加速、巡游、滑行减速。每个鱼形按实际纹理和边框完整包络自适配，窄屏/极端画幅不裁鱼。
- 左岸大回弧：从真实头向起航，在一侧较大巡游弧，下潜向下方中央回合。
- 中央缓下潜：水平偏移小，主要向下方中央缓降。
- 右侧跨水湾：平滑跨向另一侧水域再沿不同弧线汇到中央。
共同终点由实际快门/单一鱼名字形保护区、可视窗口、安全区、鱼及材质网格包络求解，在鱼名正上方中轴线。三路都跟真实初始头向，允许对路线几何镜像而非镜像真实鱼纹理；不得硬定向左下。必要拒绝某路线选已通过的另一条，均不安全则静态。保持每路真实空间区别；R23.5草鱼420×935参考S5650三路中心 x约121/195/246，共同末端x≈210、y≈629–632。不是生产常数。独立可比样本归一中段至少一时刻两两横向差≥10%屏宽（目标≥50逻辑px），终点横向误差≤2%屏宽。
路线用C1连续三次曲线/等效、弧长采样和曲率减速。预检≥64姿态（含转角、网格极值、材质外缘、安静阅读阶段），航向dot(normalize(H−T),normalize(velocity))≥.82最低、目标≥.95；转速参考≤3.7rad/s；局部三角归一化雅可比>0且建议≥.17，防折叠；允许降低幅度/深度缩放、重新安全规划，不因性能用滑动贴片替代。边界包括完整鳍尾、透明外框和标题禁区。最终OS实时呈现逐帧验证，不用预估数学冒充抽样。
H起原照注册而非逆游，末帧pose连续回归原照同一鱼体，统一owner，参考 h440=440*(S−H)/520，V9补偿/湿纹/外边框与鱼同层权重1−ease(220,315,h)，不得重复乘；h≥315原照片独占且材质权重为0，O=6200真实可编辑。不能以倒游复位、双鱼/重影或水膜闪断换取转场；保留原子交接真实首绘。

## 05｜鱼体材质（与V9 B修补独立）
3材质保留同一个原照片、真实Mask、V9修补证据，独立 materialId 锁一次，并由Result B及详情B、保存重启共用。默认自然A；B/C及独立切换用于QA精确对照，产品默认策略单列由用户确认，不冒出未经确认的新增用户设置或随机材质。 
- A 自然水下摄影：保留真实鱼鳞、颜色、眼嘴鳃与鳍；五层：摄影背景、环境光、弱柔影6–12%、真实鱼、水折射4–8%；原图环境色融合3–7%、边缘内柔化0.5–1dp为起点，不以雾/过度提亮遮错。不重复水下滤镜。
- B 水晶玻璃外边框：冻结R23.4/R23.5仅真实鱼体外缘透明双光学面。根据真实显示alpha外距离场构建约鱼纹理宽度1.1%（参考source半径5–15px，可按密度缩放）窄内外表面、清透中间、方向性暖白/青白细反射，较亮上缘、青绿透明下缘。**鱼身内部必须完全保持A同样真实纹理，不整鱼玻璃化、不染青白，不加粗金环、厚白边、霓虹。** A→B实体像素RGB/alpha零差，透明外侧仅材质光学像素（冻结样片max alpha198/255）。参考[水下草鱼三联对比.png中图](https://chatgpt.com/library?file_id=libfile_7ce54195a3388191be50e7f621f2b372&account_id=personal)，SHA c2b182cff1fc4c84c4677c11a786fc16cc56a76186c500e0418a0e75898b9097。外边框不修改语义Mask、质量门或鱼体尺寸。
- C 珍藏鱼获贴纸：原真实鱼形，精细奶白/珍珠边，参考纹理宽度0.9%（3–11source px），轻量自然柔影，不能变成粗轮廓或矩形卡片、不能重画鱼身。内部与A一致。
- B/C边框与鱼用同一UV网格、阴影随动，不能脱离、抖动、裁边或复用假椭圆；起游、弯身、注册及B翻面同步。原图回接/A面完全撤去所有新增材质。三材质与三路线、五场景独立测试。

## 06｜三张高保真水境精确资产
| key建议 | 冻结名称 | 路径 | 尺寸 | SHA256 |
|---|---|---|---|---|
| emerald_creek_r235 | 翡翠清溪 | assets/emerald_creek.png |841×1870 |76e6c7476edb8f938494dc8553f0b3ea160f8a1e67b35b56ac487e202499c8b2 |
| deep_sunbeam_r235 | 深潭天光 | assets/deep_sunbeam.png |841×1870 |53037a53cf3b83d5ddac5f367e70d2b02e387d354cb5625c113f0c81062b0d53 |
| dawn_reeds_r235 | 晨曦芦湾 | assets/dawn_reeds.png |841×1870 |9251434ded2b1f5235985b964bab3ee45ec1350cee01a8ff961d1880b79207b3 |
确切原图不重新生图/变色/降低分辨率；旧浅滩和深水背景ID与历史配方保留；五个QA可比场景。扩展既有fish_realm/fish_realm.json实际schema、sceneKey/version/SHA/色域/真实尺寸/cropStrategy；沿用一次按Attempt锁定/加权兼容选择，优先新三景经验证后选定，不硬绑定鱼种，不在Result B/详情重抽；QA可固定sceneId。不可用合法降级至旧可用同源场景或原照，真实报原因。三张PNG总4,880,712 bytes，APK增量目标≤6MB并实测，严禁把资源ZIP、HTML、示例数据、录像放进生产APK。
一张母版两种可视窗口：全屏用真实viewport/SafeInsets和光学锚点，Result/详情B面用同一scene版本/UV/FishRealmSpec.card/immersed重投影；保护完整鱼体>填满背景，横竖、超长宽、贴边、刘海、滚动seam、翻面中间均验证；背景可安全裁切，不另建卡片背景或假镜像鱼、重复背景拼接。真实光照、鱼颜色、柔影、折射同一配方，水膜与信息区同源连续，不因B返回早于渲染。B面是同鱼收藏静态姿态，不无限重播游动、不把庆祝末端位置硬用作卡片构图。A面与首页仍原照片、真实主体裁切。

## 07｜持久化、性能、故障
保留RealmArchive原raw PNG、旧spec/version；新V10仅独立可丢弃配方：scene ID/version/hash/UV/crop、materialId/版本、原图Mask及V9修补身份、pose分析版本状态，owner/record/attempt；不写回原图和Mask，不影响鱼种识别、长度重量、记录、成就、日期排序、分享原照、首页裁切判定。原子写入附件、校验、读回、历史兼容、重复保存/失败回收、游客迁移、删除、切账号、低磁盘、强停重启；关闭V10不删除历史且不额外分析。配方损坏回V9可用鱼境或原照，不能把新纹理写旧raw。 
方向/距离场/静态配方/网格与资源解码后台有界并行，逐帧仅复用顶点矩阵和笔刷/GPU资源，不做主线程IO、全屏像素循环、重复解码或分配Bitmap；不延长V9截止时间；场景缓存只必要图，生命周期安全（不能回收正在绘制Bitmap），后台/旋转/取消/新照片拒旧。V10失败都能退静态，不触发原识鱼失败。无新声音、云推理、GPU宣称或训练授权。
性能目标（未测）：相对V9同设备同样本相同状态配对，方向几何P95≤20ms、可选获准关键点P95≤60ms、网格/材质准备P95≤30ms、V10 T0→可消费P95≤150ms且不延长S、峰值增量≤20MB（另报MiB/Java/native/graphics/PSS），绘制CPU P95≤4ms、60Hz目标frame P95≤16.7ms且不劣V9；GPU独立真实计时，CPU不能冒充GPU；新增Crash/ANR、recycledBitmap、严重掉帧、爆内存或泄漏立即失败。V9性能门仍保持。冷/热各30对ON/OFF、10次连续真实选图/拍照→识别→保存→翻面→返回，另报首显、全链路、超时/拒绝/温度/刷新率/录屏。没有硬件数据标PERF_UNVERIFIED。低性能用静态真鱼境，不用单平移、降鱼完整性或阻塞主流程替代。

## 08｜真实验收与证据分层
独立DEV与盲样，至少100个未见过真实拍摄事件，≥8鱼种、每类方向（左、右、上/下、斜、弯曲）覆盖，含≥20完整可靠侧向/≥20高风险拒绝（正面、多鱼、遮挡、截断、方向不明）；保留V9五类分层及40DEV要求，不能把同源照片/变体/A01/训练或合成样本算独立盲样。先锁代码/模型/权重/阈值/输入/制品，再预测再解封；真实方向判断被接受的错误头尾、反游=0，完整可靠层的方向覆盖目标≥80%，高风险正确拒绝100%；全静态不通过，正式6200ms可游完整路线与7.8sQA分别统计，时间不足降级单列。两位独立评审、分歧第三人仲裁；不能匆忙宣称已达成真实方向。
真实业务路径：相机/相册→真实Detector/Classify/MagicTouch同Attempt→真实Mask/轮廓→V9展示层→三项效果→Result A/B编辑（长度重量、地点日期/鱼种）→两种保存→首页/详情B→重启读回。真实用例覆盖场景锁、身份、边框/网格、路由方向、无Mask/低置信、旧记录、冷首帧、水膜与A/B转场、退出/取消、换图、账户/迁移/删除。视觉用所有5场景/3材质/3路/4时长，不能仅A01；G1真机比较针对当前真实输入，盲样高风险按真实静态或原照降级。
证据绑定同一次Attempt：原图Sha/MaskSha/坐标身份/V9补偿层版本、头尾关键点/置信/反证/拒绝码、路线长度/端点/速度向量/头向dot/角速/网格Jac/安全包络、材质内外差分、背景Key/version/hash/UV、S/R/G/H/O实际draw/present、保存记录ID与重启读回。原速完整录像/PTSr、关键帧3420/3860/游中/G/H−1/H/注册h315/O/Result B/Detail B（同时保存实际帧号与PTS），来自真实1×不截短，不截图冒充连续帧、CPU计时不冒充GPU或把模拟器当华为。所有私照/Mask/日志留在获授权的私有存储，公开资源仓只设计和匿名模板。
验收台账参考qa/v10.csv，继承V9和R24.1、V7/V8原行ID，按 IMPLEMENTED、SOFTWARE_PASS、CI_PASS、DEVICE_PASS、FAIL、NOT_RUN、BLOCKED、NOT_REACHED、INSUFFICIENT 分栏，不用编译/单测/CI代替真实视觉或设备。任何错误头尾、原图变更、MASK造假、丢鱼/遮字/重影、错误业务成就/串号/重复保存/Crash或隐私泄露均一票否决。无设备/独立盲样/性能证据时明确 DEVICE_PENDING/BLIND_BLOCKED/PERF_UNVERIFIED，未经达标不得建议默认开启游动；独立 motion/material/realm 开关OFF必须真回基线。

## 09｜实施节奏、一次APK交付与恢复
G0 V9真实交接、唯一写入、main/Admission、资源sha/CRC、已有回归与现场。如缺前置仅准备。G1 真实Mask和头尾仅观察/诊断、DEV置信校准。G2 三新景+三材质接Master/Archive、旧档与A面像素零写回。G3 网格/三路/安全时钟/原照接管；真实源测试9组合，QA四时长及独立开关全测。G4 软件门及R24/24.1/V9回归：直接受影响模块JVM、基础单测、Lint、Debug/Release Kotlin、AndroidTest编译（未运行必须写未运行）、资源/模型/模块/控制面检查，不删检查或固化PASS。G5真实设备/盲测/性能收口及交接。
AI Studio只改代码/基础测试，不本地反复assemble、不长循环模拟器、不自行Push；用户一次Push触发CI并下载唯一推荐华为包。云端CodeX即使有环境也必须按用户授权进行真实测试，避免重复打包，禁止把假的Mask/预览页当产品。若无.git标LOCAL_UNVERIFIED；用户实际Git产品提交A、经过合法门禁的状态提交B引用A祖先SHA，不能自引用/猜SHA/用历史CI替代。每15分钟及长测试前持久保存 RESUME.md、源码diff、未推清单、真实SHA、测试状态、下一条命令、证据摘要，避免额度/停机丢成果；不调整GCP计费。
交付V10_Handoff.md（实际基线、代码SHA、Admission、CI、唯一APK哈希/签名/ABI/下载、状态/回退与缺项）、Acceptance.csv、Direction_Blind.md、Visual_Perf.md、Evidence.zip（同Attempt原速/关键帧/回读/真实计时/源码和基线/哈希）。用户华为CMS-AL20一次实测/录屏后定位下一轮；未跑项不宣称通过。只有三项分别真实实现且最终同一候选全部生产/盲测/真机/性能门实证通过，才能建议发布；正式6200ms游动均静态时明确 SWIM_6200_BLOCKED，不以QA7.8s可游宣布正式产品成功。V10不会代替V9、R24.1已有任务。
