# 渔见｜HOME_REALM_R21 增量开发合同 · FINAL

2026-12-31 冻结。执行仓 pan277942135/Yujian_App_Aistudio，目标 main。本合同只交付 Android 有数据首页 R2「鱼影接续」与识别结果新建保存回首页 R2.1「新鱼入境」。完成的定义是普通用户入口可达、真实数据可用、实绘和交接有证据。开发指令从 START.txt 进入。

## 01 · 决策与动态基线

- 归档原件 reference/Yujian_Home_R2_Frozen.html 管首页布局、交互、翻页、B 面水玻璃与巡游。reference/Yujian_Home_R2_1_Continuous.html 管保存起势、跃水、落水、接入巡游。以此冻结 R2.1，原 HTML 中的评审状态文字原样留档。禁用旧 Leap、R2 内的早期保存演出及旧卡片探出作为替代。Motion.md 是实现索引，Acceptance.md 和 Cases.tsv 是验收约定。
- 签发核读 B0 = 0e187f9825df438dc5013e772156ac55cba623a4，状态提交所指源码 1d39baab9d0548f6b8c9e1f5295554e059bdd019。该时点详情 DETAIL_IMMERSIVE_FIX_05 有在途状态，不能推定 05.1 已合入。启动和推前均取最新 origin/main。B0 仅供差异定位，严禁回退覆盖。每轮写明实际起点 B、源码提交 M、最终 HEAD H。
- 按当前 AGENTS.md、CONTROL_PLANE_REGISTRY.yaml 和登记的权威状态文件核准任务及范围，遵守当前主仓的控制面、并发与硬约束。核读 PROJECT_MASTER_STATE.yaml、WORK_EXECUTION_STATE.json、harness/FAST_DEVELOPMENT.md 和 tools/visual_dev 下 START、README、ADAPTERS。先跑 python3 scripts/validate_control_plane_admission.py。处理已有任务须保留其状态与工作，不得代签闭环、复位目录、篡改门禁。
- 先 git status --short --branch，git fetch origin main，干净且可快进的 main 执行 git merge --ff-only origin/main。解包目录记为 KIT，执行 python3 "$KIT/tools/audit.py" --repo "$PWD"。按 Source.tsv 的 blob 实比，BIND 定位生产接入点，BRIDGE_ONLY 只开放必要的窄接口，READ 先读复用。它是定位表，不能当改动白名单。REVIEW 和缺失项按符号、调用端、现存测试重定位，记下沿用、补齐、替换、禁止回归四栏。若最新代码已满足某项，保留并验证。清理仅限本次证明无引用的旧分支。

## 02 · 首页接入

1. 以 HomeScreen.kt 的 NORMAL 分流到 AquaGlassHomeContent 为入口。保留 R212DawnEmptyHome、数据解析中、星月同汇、相机和相册路径。AquaGlassHomeScreen.kt 约 135、207–221、628–1110 行里保留 homeAnchor、buildHomeCardSelection、focusRecordId、真实列表、统计及回调，替换普通态中间的卡片展示与其翻页绘制。不要在现有 HeroCard 上叠另一整屏。旧材质图若只供旧卡，不允许阻塞新鱼境首帧。共享快门依赖仍要就绪。
2. 新建小型 HomeRealmState、HomeRealmScene、RealmPhotoPlane、RealmMotion 等等价职责，状态由上层持有。唯一身份采用当前账号或游客域、稳定 recordId、本次照片内容版本及场景版本。Pager 的物理页只作手势输入。初入优先匹配待落地新记录，再匹配返回锚点，最后才按原列表规则。提交后列表延迟用已核验的 createdRecord 短暂衔接，同 ID 合并，不人工加一。统计只读 catchesState.statistics。列表重排保留 ID，删除落最近有效项，空了回空态。切换用户清空会话和缓存引用。
3. 接回 YujianApp.kt 约 2223 行现有入口。头像、鱼种、鱼获、天数对应设置、鱼鉴、我的鱼获、鱼获日历。我的鱼境打开同风格底部选择层，仅定位真实可游记录，不重写场景。全部鱼获保留真实 my_catches 和详情通路。快门及相册延续原入口和双波。禁止移植 Demo 调速、假计数、样片选择、假状态栏或上传试验按钮。
4. A 面轻触鱼或缩略信息翻至 B，B 面点照片或看鱼境回 A，放大键独占查看原图，支持双指平移缩放和退出。旧 OPEN_DETAIL 不可抢占鱼体点击，详情从全部鱼获进入，保留既有显式详情动作与无障碍动作。详情共享源只可使用当前同条实绘 PhotoEndpoint，不把 A 面的游鱼外框当照片。B 返回及详情返回复原 ID、面、位置，沿用 CatchDetailTransitionController 的 beginOpen、onHomeTargetMeasured、receivedHome 和原离场保护。
5. 维护用户偏好面与可呈现面两个值。用户主动翻 B 后横滑继续 B，主动选鱼境回 A。无分离记录临时强制 B，绝不污染下一条的偏好。无图时走既有缺图与重试，不借邻图。手势状态 Idle、Drag、Settle、Flip、Viewer、Sheet、Entry 互斥。手指取消只回滚本次拖动，点按不能穿透。侧滑返回先关查看器或选择层，正常首页返回交原导航。

## 03 · 鱼体、场景和照片来源

- 在 recognition-ui 内复用 RealmMaster.restore(context, account, id, client, image) 以及已验证的本次 master。核对归档版本、所属者、来源、scene、maskSha、cardHash 等真实检查结果。通过模块内受限工厂提供只读的裁剪信息、头尾锚点、透明材质及可释放的绘制句柄。PondBody、PondSession、Swim 等 internal 保持封装，避免 app 直接引用或复制推理栈。首页时钟不得驱动正在运行的识别会话。
- 五景按 RealmPairs.kt 的稳定 ID 与 data/baseline.json 对照。保留 brook 等历史版本读取能力，场景按归档解析，未知版本走已有安全兼容或原照。先比对主仓原图与裁区，复用相同内容。缺图才按 media.tsv 绑定相应天空、水下图。不得按数组位置重写老鱼获，保存和落地共用同一景及水线相位。
- 有可靠分离、透明像素、几何、纹理且同源才可游动。只有检测框、空遮罩、几何失效、跨账号、只手动记录，均展示本条原照，隐藏回鱼境动作。可等待的旧档用现有机制异步恢复，不在首页重复推理。已展示原照后迟到资源只更新可用状态，不自动翻面或补演。禁止拿同种标准鱼代替用户实际钓到的鱼。
- EXIF 定向后统一原图、遮罩裁区、结果页绘制矩阵、窗口坐标，头尾随同一个变换。B 优先使用 ResultPhotoCompositionStore 对应版本已验证的构图，并按新视口重算显示框。新照片不得读旧内容缓存。预取当前和左右邻项的低成本资源，按预算释放，原图大图按需解码。禁用每帧全图读回、反复创建位图、主线程 IO、隐藏页面持续跑帧。

## 04 · 从保存动作到唯一接管

| 阶段 | 生产接线和不变量 |
|---|---|
| 按下 | RecognitionResultScreen → ResultSurface 的 result-save-home 对应 save(true)，result-save-more 对应 save(false)。沿用 canSubmitCatch、互斥、generation、stillCurrent、游客或正式仓库、uncertainRecord 核验。即时按压反馈。可并行预热本条材质，禁止先宣布成功。 |
| 核验 | YujianApp.kt 约 3181–3525 行。保留 guestCatchRepository.saveCatch 或 catchRepository.savePhoto 与 verify、StatChange.verified、archive.resolve、attachDisplay、ResultPhotoCompositionStore.save。成功且有匹配 createdRecord 后才签发单次交接。失败保留输入、大图和重试。结果不确定沿原协议核验，不能重建第二条。 |
| 定源 | 从 frameForAttempt.master 或匹配 ScanOwner 与 maskSha 的已交付对象取同一鱼体。采集 sourceAtDraw.bounds、startRect、resolvedPlan、planId、PhotoEndpoint.fromPlan 或 fit、faceState.turn 和当帧裁剪。冻结源要包含表单、状态栏策略、实际朝向。照片面用真实原图对应锚点，鱼境面沿用当前鱼姿和相位。源未画出时保留原界面，预备到期走安全交接。 |
| 分流 | 新增明确用途 NEW_RESULT_HOME、SAVE_MORE、DETAIL_RETURN 等等价标识。只有本次成功创建、目的 HOME、前台同一持有人且资源可用，才拥有 R2.1。保存并补充沿 MEMORY → savedDetailRoute。约 2346 行 direct.key.copy(home=true) 是详情回家，严禁凭 home 布尔值重播。编辑、同步、重启、补档、取消一律不播。 |
| 单次交接 | 会话绑定 token、owner、recordId、version、attempt、client、目的。由根节点在 NavHost 之上持有一个时钟和一套绘制对象。首次画出与源相同的覆盖帧后才释放源，设置 homeAnchor.save、pendingSavedAttemptId，按原栈策略 singleTop 回家。首页在遮挡下绑定同 ID，禁用重复离场层和系统切页。导航只一次，保留 interactiveHome、freezeDeparture、返回栈和原权限语义。 |
| 入境 | T0 是成功后第一张接管实绘帧，非按键或网络起点。按 Motion.md 连续绘制，首页 UI 与快门仅一份。命中新路径就不再调旧 SavedPhotoOverlay、旧落卡金光或第二套飞行动画。到 4800 ms 由同一渲染器继续巡游，保留余帧和水花余波。首页真正绘出相同身份和相位后，同帧交还显示权并恢复输入。 |
| 落地 | 将原本依赖 AquaGlassHeroCard 测量与首次绘制的握手移到新场景实际绘制点，分别报告 A 鱼境和 B 原照。匹配 key、中心记录、可见性和绘制代次。保留旧飞行对 B 的 measured、drawn、onFirstPhotoDrawn、HANDOFF。新路径不能用假照片矩形或提前完成 Deferred 来骗过旧流程。 |
| 首次保存 | 约 2144–2162 行原逻辑依赖 centeredPhoto 与 promptTarget 匹配、flight 和 landing 已清理。扩展为同一目标确已可见的回执，并且入境覆盖已撤、仍在前台首页，才按既有资格触发 homePhotoLanded 一次。禁止从新组件另弹注册或抢在水花前展示。 |

**计时隔离。** 旧路径约 1833–1868 行等 targetReady 和 land 各有 5000 ms 界限，源就绪约 600 ms。R2.1 演出必须独立于旧等待任务和 320/490 ms 飞行。准备、播放、目标接管分开计时，既不吞用原保存预算，也不全局加长超时。建议已提交后的准备沿用现有 600 ms 上限，接管在真实目标可见时立即完成，尾端无回执另限 600 ms 后卸载覆盖并显示匹配本条的可交互静态内容。记录原因，不能报成功接管。目标早到不截断动画。异步回调按身份比较后才允许写状态。

**中断与兜底。** 提交成功后即使绘制失败也不能撤销或重试保存。缺鱼直接衔接 B，缺可靠起点但有鱼可直接交静态目标，减动模式短淡入。返回、退后台、旋转、进程恢复不重复播放，先确保已提交记录可找到。所有终态幂等释放遮挡、帧回调、缓存租约、锁和旧接管任务，取消不能清掉较新的 token。账号变化先撤旧图。无网络、缺图或超时有可操作退路。

## 05 · 开发顺序与边界

依次交付同一主线上的可编译增量。先确定身份模型和可测试纯函数，再接 A/B 与导航，随后完成保存用途分流、单时钟和真实回执，最后按差异修正材质与性能。每步执行 Acceptance.md 对应用例。保持现存识别、详情、日期地点、首次注册、数据库、协议、模型及空首页行为。禁止 WebView 套 Demo、录屏贴图、把测试照片打进 APK、用远程地址运行时下载基准。对有冲突的主干增量先适配再测，不能清除他人修改。

