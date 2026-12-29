# RESULT_FIX_01 R2｜基本测试与停止条件

仅执行主机侧软件检查。设备端实测、视觉与动效签收延期。不得自动安排后续验证。

## 本次基本检查

1. 核对主仓准入和当前变更。按实际模块选择受影响的本地 JVM 测试，优先复用已有用例。只补与本次改动直接相关的断言，不另建测试框架。
2. 在当前仓的 JDK 21 和 Gradle Wrapper 环境执行仓规要求的本地软件门禁。当前清单为 ./gradlew --version、./gradlew projects、./gradlew test、./gradlew :app:lintDebug、./gradlew :app:assembleDebug、./gradlew :app:assembleDebugAndroidTest。可合并兼容任务以复用构建，已被 test 覆盖的用例无需重复跑。AndroidTest 仅做仓规要求的编译，禁止安装或执行。无额外实机、模拟器或全流程任务。实际仓规有明确精简路径时采用其适用的最小集。
3. git diff --check 和暂存差异核对。只报告实际完成的检查，区分失败、跳过和未运行。若硬门禁未通过，保留准确原因，不降级门禁或伪造结果。

|代码范围|基本断言示例|
|---|---|
|地址、IME、手记|空值与长地址下的布局预算，键盘高度仅扣一次，长度切重量不累计位移，收起保留主动滚动锚点，手记 300 码点边界。用纯数据输入核对计算。|
|鱼名与表单|两字与长名缩放，整行显隐共用同一进度，交接开始、末段和结束不重复缩放或二次触发。保留高、中低置信分流。|
|保存与共享层|重复提交只写一次，目标未接管时版本入口不可见、不可点且不在无障碍树，失败取消释放，首存与后续两条时序不变。|
|主图、翻面与提示|保持原图身份与合规裁切，真实资格缺失安全降级，迟到回调不串记录，保存提示避开分页。|

可从现有 FishScanHandoffTrackTest、P2ResultMotionTest、RecognitionResultRuntimeTest、RecognitionResultContractsTest、SavedPhotoFlightTest、PhotoDisplayFlightParityTest 中按实际影响选取。函数或状态断言不能证明屏幕观感。R01–R40 仅是延期的设备验收参考，不要求逐条编写 JVM 测试。

## 只确认触发

正常推送后，以实际 push 的目标 SHA 核对远端。使用已登录的 GitHub 只读接口，或用以下示例，PUSH_SHA 指本次推送的 40 位提交。查询返回匹配项即停止。若没有匹配项，可每 5 秒重查，总计不超过 60 秒，权限错误直接说明。

~~~bash
gh run list --repo pan277942135/Yujian_App_Aistudio --workflow android.yml --branch main --event push --commit "$PUSH_SHA" --limit 3 --json databaseId,headSha,event,status,url
~~~

匹配的是该次 push 创建的 Android CI 运行。queued、waiting、pending、in_progress 或首次已见 completed 都能证明已触发。禁止使用 gh run watch、轮询构建终态、重跑、补触发或下载制品。已推送但无法确认触发时按实际结果结束。

## 延期范围

默认设备执行为 NOT_RUN，原因为用户明确延期。既有历史记录不变。本次不要求生成 40 组设备台账、视频、截图、逐帧对照、性能报告、华为回执或 APK。详尽的 [原逐帧口径](https://github.com/pan277942135/Yujian_Visual_QA/blob/2102263431f83b9f65c35579864c5980d49dd02d/RESULT_FIX_01/Verification.md) 只供追溯，不执行其步骤。
