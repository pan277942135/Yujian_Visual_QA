# HG22 ｜ 2026-12-28 主干差异核查

产品仓 pan277942135/Yujian_App_Aistudio 的 [main ac91117e](https://github.com/pan277942135/Yujian_App_Aistudio/commit/ac91117e513b84315ef089d64fd8b97e8c14b7db) 为检查点，产品源码 [eb8dde47](https://github.com/pan277942135/Yujian_App_Aistudio/commit/eb8dde473ce53a2532dbf3ab7c3632d8a4ba072b)。WORK_EXECUTION_STATE 仍标 POND_R2_BASIC_PUSH、VALIDATING，独立 QA 状态不由本单关闭。以下是该 SHA 的静态核查，未跑 Android。kit/spec/baseline.json 含 37 个文件的路径、Git blob 和 SHA-256。按符号找当前实现，行号只用于定位旧基线。

|位置|现状与风险|开发决策|
|---|---|---|
|YujianApp.kt 2164–2207，HomeScreen.kt 93、158–167，AquaGlassHomeScreen.kt 201、586、660|已有空页和有记录首页分流，真实记录序列进入 AquaGlassAlbumPager，卡片导航有共享照片会话|K1 保留。只改有记录首页。|
|AquaGlassHomeScreen.kt 680–719、831–842、876–944、969–1085|三条起有 201 个循环周期，实体页和业务 ID 不等价。手势 dispatchRawDelta 后自行 settle。侧卡点按居中，中央点按打开详情。已有 .902 缩放、5° 旋转和小屏下沉规则|K2 复用 Pager、点按判定、照片槽和圆点。不能用 currentPage 过半或手指抬起作为停稳。|
|FishFilmMotion.kt drag、tail，AquaGlassHomeScreen.kt 756–807、843–867、960–967|拖动 0.39 页前照出卡，随后照进卡。停稳后从 gain=1 开始 495 ms 余光。与先探出后流金直接冲突|G1–G3 在首页移除这两条光源，保留 settleDurationMs 和详情 flipFromLocalT。|
|AquaGlassHomeScreen.kt 696–748、774–806|photoSlots 含 photoVersions，但 verifications 的记忆键未含照片版本。停稳协程一次性读取异步结果，晚到可能漏播，动画结束才更新 lastSettledId，取消可能留下旧值|G1、G2 按代次绑定，分开记录停稳和播放，异步结果只能满足原请求。|
|AquaGlassCarouselMotion.kt 21–29、88–127、166 起|旧 220 ms glintGain、SingleShotGlintGate 的全局 A→B 配对集合会吞掉以后合法的 A→B。此处不是当前 Pager 的 495 ms 渲染入口|保留手势逻辑。只改旧工具常量不能解决问题。单次切换内去重。|
|AquaGlassHeroCard.kt 211–240、308–309、355–391、440–519、570–655|已有真实照片计划、C0、回执、飞行和原片隐藏。鱼体层只在 gain 大于 .002 时绘制 drawFallbackFilm，没有独立深度通道|G3–G6 让探出不依赖光强，静态底片和共享转场依旧使用原图。|
|AquaGlassRenderPlanExecutor.kt 103–176，AquaGlassPhotoMapping.kt 77–90|最终绘制使用采样裁剪和取整矩形，非满幅走等比偏移。旧光效可退到居中 cover，不能保证与最终照片相同|G4 复用最终变换，缺失则不演出，不给补边上光。|
|CatchVisualGeometryStore.kt 42–90、244–297、449–490，FishVisualGeometrySnapshot.kt 153，BodyProfile.kt 7–22|已有真实轮廓、owner、版本和文件校验。无本地文件时 expectedPhotoSha 可为空。isVerticalFish 仅按跨度区分横竖。BodyProfile 是模块内部截面数据|G2、G4 验证照片身份与有向轴，不能把横竖当头尾。HOME_ONLY 允许首页，不强索 B 面。|
|FishFilmShader.kt 50–115、153 起，FishFilmShader33.kt，FishRecordHeroCard.kt|有路径和旧水膜渲染，详情共用。未在首页调用链见 R2.2 的纹理响应、深度投影和随体星芒组合|G5、G6 复用路径，增加首页专用效果，保持 API 隔离。|
|HomeR3Motion.kt、HomeR3Optics.kt、LandingFeedback.kt、SavedPhotoFlight.kt、CatchDetailTransition.kt|玻璃、气泡、接图、转场另有时钟和资源租约|K3 原样保留，不把卡边高光当作鱼鳞光。|
|AquaGlassCaptureCta.kt 27–52、R3ShutterPulse.kt、R3ShutterLens.kt、CaptureNavigationTransition.kt|快门有独立锚点、双波所有权和导航|K4 不新增脉冲。G7 接入退出互斥。|
|FishFilmV22Test.kt 302–357、AquaGlassCarouselMotionTest.kt 116–184、P3ShutterCurveTest.kt|旧曲线断言和快门测试都在，数学成立仍可能接错入口|G8 保留仍有效的几何、双波、详情及拒绝测试，新增真实接线断言。|

对新基线按 G1–G8 逐项列 ALREADY / PARTIAL / DELTA / BLOCKED，附路径、符号和测试。发现其他任务已做同项时只接缺口。核对未跟踪的新文件和新调用点，清单比对不证明功能完整。
