# 源码定位与改动隔离

分析快照 [f95897510a8b6acb623cbaf04007feed3fc6c0f3](https://github.com/pan277942135/Yujian_App_Aistudio/commit/f95897510a8b6acb623cbaf04007feed3fc6c0f3)。行号只用于快速定位。始终先读取最新 origin/main 的同名符号和调用方。若已部分修复，只补剩余缺口和回归用例，保留并行成果。

## 调用链和首败假设

| 定位 | 已核实的行为 | 实施边界 |
| --- | --- | --- |
| RecognitionResultScreen.kt 345–393、1243–1284 | 父级以 draftKey、prediction 保存两个原文，正式结果 immersive = !pendingState，两个 setter 均清空整条 metadataValidationError | 先排查完整草稿身份与字段错误清理。改成只处理本字段 |
| ResultSurface.kt 133–164、299–312、349–360 | ResultFields.immersive 默认 false。真实结果生成 window 后进入 ImmersiveFacts | 扩展字段时用尾部可选默认值或局部状态，检查位置参数构造、只读与交接入口 |
| ImmersiveFields.kt 62–117 | 可编辑路径是 String 版 BasicTextField，首字前后字号与宽度变化，错误聚焦依赖中文标题匹配 | 优先查此处。String 本身不足以证明光标根因。保留长度、重量及 Next/Done 标签 |
| ResultSurface.kt 200–215、489–565 | 手记与旧数值表单已有独立编辑状态 | 借鉴父级回显原则，无须改手记。禁止只修旧 metricCell |
| RecognitionResultGeometry.kt 121–137 和 CatchSaveMetadata.kt 25–38 | 16. 可过浮点范围与小数位检查，后者要求点后至少一位。1e2、+1 也能暴露两层差异 | 在结果层收紧完整数字语法。共享解析器只读。其他合法核心输入不得反向修改页面精度 |
| RecognitionResultScreen.kt 714–782、838–856、1694–1700 | 拒绝后 rfTitle(8) 提前 return，offer 在其后。保存错误、登录、重试、地点有自己的动作 | 使用同一快照。保留原有非数值错误动作和队列。对比 offer 接收、onSave 次数、记录增量 |
| ResultSurface.kt 252–258、286–294、331、385–400、870–887 | 共享滚动与抬升，RfBar 先占高度，后方仍有动态间距，按钮点击会先清焦点 | 跟踪真实布局和最后字符，先证实重复位移再改。ResultGeometry.kt 的通用公式默认只读 |
| FishRecordDetailScreen.kt 997–1002 | 同一 ImmersiveFacts 由 editMetric 回调打开详情编辑 | 独立保留，点进后取消，读回原数值。不得令详情变成系统直接输入 |
| ResultSurfaceR253RuntimeTest.kt 42–152 | 已有选区用例没有设置 immersive，走默认旧路径。还使用整段 performTextInput | 保留旧例，增设 immersive=true 的独立场景，按键分步含 selection-only，外加系统 IME 实测 |

## 写入清单

生产优先只改 ImmersiveFields.kt、RecognitionResultScreen.kt、RecognitionResultGeometry.kt、ResultSurface.kt 中上述职责。可增加一个局部纯函数文件和必要的字段错误字符串资源，遵循现有反馈资源约定。必要测试限制在对应模块测试与 app 的结果表单测试。逐一核对 git diff，每个改动必须指向 I01、S01 或 L01 及反例。状态记录独立提交。禁止顺手格式化无关文件。

保持不动的范围包括通用 CatchSaveMetadataParser、数据库和同步、保存队列协议、发布配置、CI、识别模型、前游和鱼境、照片取景、R28-B.1 光影、首页、详情业务、地图、时间策略、语音和非数值手记逻辑。发现外部缺陷则写入遗留，标明证据，不扩修。若 Main 重命名，按语义映射记录新路径。

## 源码链接

- [recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/f95897510a8b6acb623cbaf04007feed3fc6c0f3/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt)
- [recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/ResultSurface.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/f95897510a8b6acb623cbaf04007feed3fc6c0f3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/ResultSurface.kt)
- [recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/ImmersiveFields.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/f95897510a8b6acb623cbaf04007feed3fc6c0f3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/ImmersiveFields.kt)
- [recognition-ui/src/main/java/com/yujian/ai/ui/recognition/result/RecognitionResultGeometry.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/f95897510a8b6acb623cbaf04007feed3fc6c0f3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/result/RecognitionResultGeometry.kt)
- [application-core/src/main/java/com/yujian/ai/catches/CatchSaveMetadata.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/f95897510a8b6acb623cbaf04007feed3fc6c0f3/application-core/src/main/java/com/yujian/ai/catches/CatchSaveMetadata.kt)
- [recognition-ui/src/main/res/values/rf_feedback.xml](https://github.com/pan277942135/Yujian_App_Aistudio/blob/f95897510a8b6acb623cbaf04007feed3fc6c0f3/recognition-ui/src/main/res/values/rf_feedback.xml)
- [recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/ResultGeometry.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/f95897510a8b6acb623cbaf04007feed3fc6c0f3/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/ResultGeometry.kt)
- [app/src/androidTest/java/com/yujian/ai/ResultSurfaceR253RuntimeTest.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/f95897510a8b6acb623cbaf04007feed3fc6c0f3/app/src/androidTest/java/com/yujian/ai/ResultSurfaceR253RuntimeTest.kt)
- [recognition-result-ui/src/test/java/com/yujian/ai/ui/recognition/result/RecognitionResultContractsTest.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/f95897510a8b6acb623cbaf04007feed3fc6c0f3/recognition-result-ui/src/test/java/com/yujian/ai/ui/recognition/result/RecognitionResultContractsTest.kt)
- [application-core/src/test/java/com/yujian/ai/catches/CatchSaveMetadataParserTest.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/f95897510a8b6acb623cbaf04007feed3fc6c0f3/application-core/src/test/java/com/yujian/ai/catches/CatchSaveMetadataParserTest.kt)
- [app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordDetailScreen.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/f95897510a8b6acb623cbaf04007feed3fc6c0f3/app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordDetailScreen.kt)
- [app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordEditSheet.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/f95897510a8b6acb623cbaf04007feed3fc6c0f3/app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordEditSheet.kt)
- [.github/workflows/android.yml](https://github.com/pan277942135/Yujian_App_Aistudio/blob/f95897510a8b6acb623cbaf04007feed3fc6c0f3/.github/workflows/android.yml)
- [harness/FAST_DEVELOPMENT.md](https://github.com/pan277942135/Yujian_App_Aistudio/blob/f95897510a8b6acb623cbaf04007feed3fc6c0f3/harness/FAST_DEVELOPMENT.md)
