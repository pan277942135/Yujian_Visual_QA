# TIME_R2 · Android Main 接入图

核对提交 `0ee2b19a2d894fb381f5e1f8da4093f3f991dd90`，状态引用源码 `f3b47e8726ae0ccf9738adde11ab38a7b9f7a794`。仅定位。实际动工和推送前均以远端最新 main 为准。

| 核对文件 | 锚点 | 开发动作 |
|---|---|---|
| [RecognitionResultScreen.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/0ee2b19a2d894fb381f5e1f8da4093f3f991dd90/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L346) | 346, 511–535, 552–553 | owned、fromGallery、originalTime、caughtAt、editedTime。当前 owned.captureTime 优先，其次非相册 image.captureTimestampEpochMs，再回退当前时刻。必须回溯 owned 来源。用同身份的可信时间，撤掉 pickTime 内两次系统弹窗，保留非宽松校验、结果页修改到分钟后秒清零及 yyyy-MM-dd’T’HH:mm:ssXXX 既有格式。 |
| [RecognitionResultScreen.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/0ee2b19a2d894fb381f5e1f8da4093f3f991dd90/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L665) | 665–723, 773–775, 792, 827, 842, 1080, 1196–1210 | currentTime→capturedAt、时间错误重试、editedTime 退出判定、BackHandler、saveBusy、mayTurn、captureDisplayTime、::pickTime。打开期间屏蔽冲突交互，保留可见底图和 geometry。只清时间相关错误。不要让钟表重组污染 hero。 |
| [ResultSurface.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/0ee2b19a2d894fb381f5e1f8da4093f3f991dd90/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/ResultSurface.kt#L540) | 540–569 | result-time、编辑钓获时间、actions.date、fields.time 和 resultTimeLabel。当前时间与地点是并列单元，按最新布局在既有时间槽做回填高亮与点击，检查跨年不截断。若宿主已换行则服从新布局，禁止硬贴截图底层。 |
| [FishRecordEditSheet.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/0ee2b19a2d894fb381f5e1f8da4093f3f991dd90/app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordEditSheet.kt#L139) | 139–150, 194–200, 230–282, 300–333, 400+ | 编辑态 capturedAt、session.live、openTimePicker、CatchEditTarget.TIME、initialTarget、外层全屏 Dialog。优先在同一编辑宿主上层展示，保证 Back 先处理时间。保留 session.begin、owner、新旧值比对和 Save 回执，仅确认更新编辑态。移除不用的时间 Dialog 引用前查全调用。 |
| [FishRecordEditTime.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/0ee2b19a2d894fb381f5e1f8da4093f3f991dd90/app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordEditTime.kt#L13) | 13–84 | 复用 presentation、calendar、withDateAndTime 及 isValid。原始末尾 Z、±HH:mm 和小数精度保留。当前 MaxFutureSkewMillis 用于持久化校验。时区信息沿用详情展示，不能拼到「确定年月」。 |
| [FishRecordEditTimeTest.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/0ee2b19a2d894fb381f5e1f8da4093f3f991dd90/app/src/test/java/com/yujian/ai/ui/recorddetail/FishRecordEditTimeTest.kt#L1) | 1+ | 保留 timestampUsesItsStoredOffsetForHumanReadableDisplay、editingRetainsStoredOffsetAndFractionalSeconds、editingRetainsZuluTimezone。扩展本包日期向量和取消不改值。 |
| [GuestCatchRepository.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/0ee2b19a2d894fb381f5e1f8da4093f3f991dd90/application-core/src/main/java/com/yujian/ai/catches/GuestCatchRepository.kt#L108) | 108–118, 155, 226, 411, 441, 463 | 只回归 draft.capturedAt、captured_at、sameTimestamp、序列化和列表排序。核查游客转登录与旧数据，禁止改协议。 |
| [YujianApp.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/0ee2b19a2d894fb381f5e1f8da4093f3f991dd90/app/src/main/java/com/yujian/ai/YujianApp.kt#L3333) | 3333, 3735 | 检查 resolveTimestamp、resolveCatchTimestamp 及按天筛选。保存成功跨日后主列表、详情和日期筛选使用一致口径。 |

## 建议拆分

- recognition-result-components 的 ui/screens 放共享面板与日期状态。优先用已有主题、图标、组件、依赖和动效策略。可拆纯逻辑、轮列、月历及容器。将一次会话与 UI 动画对象分离，无每帧 ViewModel 回写。
- recognition-result-ui 只持有结果页会话与输出适配。app/ui/recorddetail 只持有详情会话与偏移适配。已核对 app → recognition-result-ui → api(recognition-result-components) → recognition-ui 的依赖方向。result-ui 可在 ResultSurface 外组合选择器。禁止 recognition-ui 反向引用 components。
- 既有权限与保存能力照常运行。地点和时间修改若同时落到同文件，逐 hunk 复核。其他页面的统计筛选日历、生日和纪念日不迁移。
