# RC2 交接事实与验收补充

截至 2026-12-28 11:31（北京时间），开发未闭环。当前资料仅限此阶段。启动时以实时 Git 及运行记录为准。

## 精确版本

- [Main 8456b9f7](https://github.com/pan277942135/Yujian_App_Aistudio/commit/8456b9f78258fabe228071e7a4e880903a415f6b) 是补丁基线。其 [Android CI](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52206294290) 成功、[准入](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52206294277/job/161439464547) 失败。后者要求重新验证 WORK 状态的 source_sha 之后发生的产品变更。此前 [隔离预检](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52212310066) 对临时检查点通过，不能直接作为当前 Main 准入。
- [RC2 产品对象](https://github.com/pan277942135/Yujian_App_Aistudio/commit/863942e66fe51ab0f641ca835d144387925beeaa) 未进入 Main。补丁 SHA-256 f78dab24594be7251ce2467dec36e196baff931f24e4eea5b7d22c19e5eefb34。只接收产品与测试差异，不带 2f5202a1bca9095059999620c2ac80234a6c84ae 临时状态检查点。共 19 个生产文件、8 个 Android 测试文件和 1 个 JVM 测试文件。
- [RC2 Run 52214070872](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52214070872) 编排提交为 00a8ab2b6d555c730cb23c6f2cdc588559ac656d。独立打包作业成功，应用和测试 APK 已生成。[验证作业](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52214070872/job/161464469745) 失败，已落盘 1,350 项，1,349 通过、1 失败、0 跳过。Gradle 中止，Lint 未执行。禁止把数字当成全量结束。开发 26 项整轮没有在 RC2 执行，独立 QA 尚无本候选回归结论。
- [RC1 验证](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52213656103/job/161463129819) 在 ad0f7acdcb7e8b5bcd0bd013b157f155c3a01a11 出现同一断言错误。两次均未完成基础检查，保留连续失败事实和适用停止条件。更早两次预编译曾有详情页回调类型错误，RC2 已成功编译。不要将基线、候选和正式交付混用。
- RC2 历史制品仅用于定位。测试报告 ID 18017676697，APK 对 ID 18016863816。应用 SHA-256 238ad0552df7c93495ff16e6def4b9790f7b0705f7f535fb970aab99d66ff71e，测试 APK SHA-256 978c0c5d023a828c9b7d068b92cd1f47d73e7b56ea2efd98e05dc07edd5844a5。此处是构建文件摘要，不是安装读回值。制品可能到期，需按本轮新源码重建。

## 失败日志摘录

```text
R256IdentityAndShutterClosureTest > rc01_rc05_andOriginalViewerContractsStayIntact FAILED
    java.lang.AssertionError at R256IdentityAndShutterClosureTest.kt:74
507 tests completed, 1 failed
Execution failed for task ':app:testDebugUnitTest'.
JVM totals {'tests': 1350, 'failures': 1, 'errors': 0, 'skipped': 0}
FAILED-JVM com.yujian.ai.ui.home.aquaglass.R256IdentityAndShutterClosureTest java.lang.AssertionError: Detail viewer must prefer full archived resolvedSourceUrl
```

在 app/src/test/java/com/yujian/ai/ui/home/aquaglass/R256IdentityAndShutterClosureTest.kt 第 74 行，测试按源码字面量寻找以下表达式。

```kotlin
val hasArchivedOriginal = !resolvedSourceUrl.isNullOrBlank()
```

RC2 的 FishRecordDetailScreen.kt 用 viewerUrl 判断。当前条件为 showingBside 且 master 为空时选 bsideUrl，其余选 resolvedSourceUrl。文本不匹配已确定。测试尚不能证明 A 面显示错误或 B 面切换无误，也不能证明后续断言已执行。须检查真实调用、缓存、图片身份、B 面的 master 与 URL 优先级、不可访问时的降级、以及关闭全屏后的原界面状态。在当前信任源和原型间存在手势差异时，先查正式冻结版本与可达入口，单列冲突，不暗改要求。

| 测试组合 | 至少要证明 |
|---|---|
| A 面归档原照可用，同时有预览图或 B 面素材 | 全屏优先同一记录的归档原照，无缩略图替代、水境错用、误裁切或串图。 |
| A 面无可用 URL、位图有效或已回收、远端加载失败 | 合法降级或可恢复提示，禁止回收后绘制、试图展示他人图或卡死。 |
| B 面 master 可用，仅有 bsideUrl，或两者均缺失 | 按冻结协议显示当前有效面，缺失时安全降级到原照，保证失败路径和点击入口都可检验。 |
| 快速翻面、连续开关、换记录、编辑取消和重新进入 | 过期加载不覆盖当前记录。保持原面、来源、资料、页面滚动和选中状态。 |
| 同测试类中其余保护项 | 原照入口、边缘融合、静态水背景、结果和详情回归均继续有效。 |

## 旧问题复测

[原 Main 模拟器基线](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52212560139) 是采集记录，六项失败仍须逐项重跑。首页种子缺 sample_recent_catch.jpg，候选改为测试 APK 的 detector_case_b_night_flash.jpg，检查解码与测试意图。登录与注册先失败在副标题，资料和设置先失败在标题。核对账号 R3 冻结文案、主按钮语义、空输入验证、不调用服务和昵称校验，不只改文本。手账第 239 行先找不到 journal_Photo_7，尚未到达详情断言，需保留底部安全距离、返回位置及滚动边界。复测使用 reference/triage.csv。原始 f8c73099 截图与视频只作对照，另行 REG01 注册任务不计作 R1 复验。
