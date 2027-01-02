# 双录屏、源码和反证

签发读点 [67577f97](https://github.com/pan277942135/Yujian_App_Aistudio/commit/67577f97e77780eac82b50385b32d9c827d9b1ae)。路径、行号、基线文本摘要见 matrix/Source.tsv。以下区分已见事实、代码必然行为及待采证的运行原因。手机两片无包摘要、用户 ID 和调试日志，不推断二者同包、同一进程或曾重启。

## 两个不同出口

|录像|可复查事实|不能推出|
|---|---|---|
|M 鳜鱼|31.66s 结果鱼境有鱼，约 32s 保存，34.21s 切回原照矩形，34.37–38.69s 顶部芦苇拉成长条。39.34s 首页 1/1/1，仅有详情。G 开头同样的鳜鱼照片仍无看鱼境|永久丢档、必定识别不到头、必为 600ms 或 5s 超时|
|G 草鱼|34.30s 保存，35.33s 表单退场，36.57–38.16s 跃起落水，39.31s 首页 2/2/1 及正确草鱼卡，39.97s 成功提示。首页只看到单鱼选中|共游点不动、退出重进成功、约 5s 全是空等|

## 01　业务与视觉跨了三次不同的判定

1. YujianApp.kt 3351–3414 将尝试资产准备、stage、真实保存、resolve 绑定分开。已有业务记录可以伴随 R14_ARCHIVE_PENDING_AFTER_COMMIT；boundRealm 还要求当前 identity。记录成功且结果能显示鱼体不保证可重读。核查同一 client 对应恰一条真实记录，stage→commit→resolve→attach 各自回执、附件代次、图像版本与同一 owner。若冷开获得相同 proof 且所有附件齐，排除掉档，查显示层。
2. YujianApp.kt 3612–3659 对非首页才设置 memoryMaster，首页走 entry.bound。600ms 内等 sourceReady、RealmPage.load、必要时抓 hero 和 departure，入场资料不全、减动或 busy 均可能令 entry 置空。HomeRealmState.kt 92–111 若两条内存路径都空，再从档案恢复。不要把动画票据作为资产的唯一强引用。实际要区分是绑定为空、准备未赶上、可游体未生成，还是读回失败。
3. HomeRealmBody.kt 15–101 的 restore 在归档、场景、摘要、解码或 rig 失败时均可能返回 null。rig 用 proof.line 投影后的长宽和质量分布，含 w<1.16h、像素数及尾部/偏置分支。不能从竖拍推导必拒绝。HomeRealmState.kt 46 用 body、lake、sky、water、image 共同决定 playable。HomeRealmScene.kt 221、255、714–719 以此强制原照、锁 forced 和隐藏入口。这是确定的结构性耦合；具体哪一项失败要取 reason。
4. 重点查**不刷新**。HomeRealmScene.kt 117–132 持有 page，effect 虽重启，重新加载还依赖 page 为空、revision 不同或到达位图不同。227–251 在游客空闲可见卡调用 restoreVisibleGuest，返回值不直接提交，靠代次发布。RealmArchive.kt 259–265 有候选文件不保证 resolve 能通过；LocalRealmRecovery.kt 44、91–114 有候选会绕过重建，恢复成功但代次未变也可能没有新页。对比 restore 成功时间、订阅代次、页面实例和真实按钮。若同代次成功未消费，修接收端，禁止强刷全档。若归档无效，禁止凭文件存在绕过校验。
5. RealmShoal.kt 17–127 按可确认鱼种、有效附件及已加载页面选同伴，已有不可游页会跳过。HomeRealmScene.kt 679–695 以 companions 非空和 enabled 决定共游可点。可能是第二个可游资格缺失，也可能只在加载或禁触期间。须用两尾不同种已证可游鱼作阳性对照，另用一条仅可展示的鱼作阴性对照。

## 02　拉丝和停留时长必须分开处理

- HomeRealmScene.kt 422–431、564–568 的 legacy 依赖同一位图实例、记录、版本和 entry 缺省，measured 与 drawn 是两个信号。YujianApp.kt 1853–1882 先等 targetReady 再 land，各有 5000ms 上限。正常入口另走 RealmEntry.play，HomeRealmState.kt 151–154 的首帧与落定还有不同限时。不要把这些数字与录像耗时相近当作命中。
- SavedPhotoFlight.kt 451–530 在鱼境来源且 q<1 时走 resultTurn，另一分支走 drawSharedSource。140–158 若 image 未盖住 box，会把 gaps 交给 drawPlannedPhoto 的 extend；AquaGlassRenderPlanExecutor.kt 179–246 有边缘采样延展。另查 resultTurn 内部及目标 B 原照独立合成。逐帧记录所有者、q、box、image、目标 clip、extend、拉丝首帧，若 overlay 未走 extend，立即转查源合成、归位和目标底板。禁止全局取消共用采样。
- 再查停留。照片常规 320ms、游客首条回首页 490ms，FlightClock.step 仅在已提交时推进，单步最多 48ms；progress 到 1 仍需 targetDrawn。分别记 PHOTO_GEOMETRY_READY/FIRST_FLIGHT_DRAW/CLOCK_START/TRAJECTORY_END/FIRST_TARGET_DRAW/HANDOFF、afterTarget/afterLand 与实际呈现。把总耗时拆为组合准备、推进、目标回执和清层，排除冻结层残留。若 handoff 已完成而坏画面仍在，查目标绘制，不改时钟。
- 终态矩形有可算线索。无 body 的 RealmPhotoPlane.kt 42–65 取 min(393,.458×h×r) 并居中。以 868×1920、r=.75、h≈869 估算，宽约 299/393≈76%，与 M/G 开头占宽接近。87–109 先模糊底再画清晰矩形。读真实图尺寸与保护区验证，避免直接用 centerCrop 裁掉鱼头鱼尾。

## 03　结果页短暂直线及网格

- G 21.25–21.52s 多帧水光弧线缺失，到 21.80s 恢复。ResultSurface.kt 327–329 按 showingRealm 对 master 与 realm 换键，890–898 单独绘水层；ResultOptics04.kt 63–111 用含 realm 和 mask generation 的 SheetKey 异步生成，未就绪时用绘在矩形上的纵向渐变。记录 key 哈希、fallback/precise、板面是否就绪、绘制顺序、alpha、窗口和裁剪。若首坏帧是 precise，转查翻面覆盖、formY 和图层开关。G 32.53s 是全屏收起的另一条路径，单独抓展开进度，不能套用同一根因。
- PondShaders.kt 141–149 存在规则三角函数叠加的水下光项。先冻结同景同时间的原底图、仅背景、仅光项、合成四份局部证据，确认是否实际运行此着色器，再决定修哪层。水面 UV、V10 五套原件与鱼体着色程序保持不变。
- G 44.5–45.3s 转身折片、腹部缺口和 M 方向错误转两算法专项。仍测合成是否新增裁断、反向、整层拉伸、复位或抖动。G 29.59–33.71s 鱼名因用户全屏操作淡出又恢复，不报“鱼名丢失”。
