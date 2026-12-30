# Android Main 变更定位

核对基线 `0ee2b19a2d894fb381f5e1f8da4093f3f991dd90`，状态所指源码 `f3b47e8726ae0ccf9738adde11ab38a7b9f7a794`。行号仅用于定位该基线。执行时按最新 Main 的实际符号、调用关系与已有修复重新确认。

| 现有源码锚点 | 快照行号 | 改动或保护 |
|---|---|---|
| [ResultSurface.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/0ee2b19a2d894fb381f5e1f8da4093f3f991dd90/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/v3/ResultSurface.kt#L166) | 166–170、503–532、574–575 | result-location 触发 actions.place，现有占位为填写地点；按 R3.1 仅改地点行，不挤压 time 或重建结果页。 |
| [RecognitionResultScreen.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/0ee2b19a2d894fb381f5e1f8da4093f3f991dd90/recognition-result-ui/src/main/java/com/yujian/ai/ui/screens/RecognitionResultScreen.kt#L377) | 377–507、665–710、792–796、1082–1092、1542–1581 | 已有关联草稿、定位票据、12 秒外层超时、用途说明、权限入口、保存及退出判定。现有自动触发缺少 fromGallery 条件，onPermission(true) 可直接开偏好。替换为来源明确的事件，接入 03。 |
| [RecognitionLocationPicker.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/0ee2b19a2d894fb381f5e1f8da4093f3f991dd90/recognition-result-components/src/main/java/com/yujian/ai/ui/screens/RecognitionLocationPicker.kt#L72) | 72–135、139–267 | 共享全屏 Dialog、输入即填入、最近列表和开关。改为分层地图选点面板、只读选点及独立搜索状态。保留编辑历史限制。 |
| [RecognitionLocationSearch.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/0ee2b19a2d894fb381f5e1f8da4093f3f991dd90/recognition-ui/src/main/java/com/yujian/ai/ui/recognition/result/RecognitionLocationSearch.kt#L25) | 25–28、82–151 | RecognitionPlace 仅有名称与副地址。Geocoder 按名称查 8 条并按名称去重，当前定位转换为文字后丢失坐标。增加会话内 Point/POI 数据，保留已有文本接口。 |
| [LocationPrivacyState.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/0ee2b19a2d894fb381f5e1f8da4093f3f991dd90/application-core/src/main/java/com/yujian/ai/privacy/LocationPrivacyState.kt#L18) | 18–50、110–206、232–335、346–375 | 用户隔离、偏好三态、最近保存、授权时长不明、票据控制。勿把权限征询与 03 混为一谈。 |
| [DeltaPlace.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/0ee2b19a2d894fb381f5e1f8da4093f3f991dd90/application-core/src/main/java/com/yujian/ai/privacy/DeltaPlace.kt#L3) | 3–10 | 单行清洗、1–40 Unicode 码点、显式清空及新鲜位置检查。 |
| [AccountPrivacyScreens.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/0ee2b19a2d894fb381f5e1f8da4093f3f991dd90/app/src/main/java/com/yujian/ai/ui/screens/AccountPrivacyScreens.kt#L1749) | 1749–1785 | 隐私设置共用偏好及权限检查，恢复时同步；先核对现有测试的文案与稳定标签。 |
| [FishRecordEditSheet.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/0ee2b19a2d894fb381f5e1f8da4093f3f991dd90/app/src/main/java/com/yujian/ai/ui/recorddetail/FishRecordEditSheet.kt#L146) | 146–163、261–270、300–309 | editingHistory=true；不能在历史编辑中把当前地自动写为钓点。 |
| [YujianApp.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/0ee2b19a2d894fb381f5e1f8da4093f3f991dd90/app/src/main/java/com/yujian/ai/YujianApp.kt#L3321) | 3321–3331 | 仅成功保存且归属正确时 commitRecentOnSave，执行相邻回归。 |
| [GuestCatchRepository.kt](https://github.com/pan277942135/Yujian_App_Aistudio/blob/0ee2b19a2d894fb381f5e1f8da4093f3f991dd90/application-core/src/main/java/com/yujian/ai/catches/GuestCatchRepository.kt#L124) | 124–125、415–416、445 | 文本 location 落盘和历史兼容读取，显式空不能回退旧地点。 |

## 模块边界

- `recognition-result-components` 已依赖 application-core 和 recognition-ui，保留 ResultLocationPickerSheet 公共调用契约或同步迁移所有调用者。建议此模块持有 LocationSheet、PlaceMapHost、PlaceSearch 和 FirstUseDialog，地图生命周期封装在单一宿主。结果页与历史编辑共用面板，能力由入口给定。
- `recognition-result-ui` 持有识别流程与提交意图。保留 `activeDraftKey`、`placeOwner`、`automaticValue`、`attemptedAuto`、`saveBusy` 和退出确认语义。历史入口独立持有编辑草稿，禁止反向依赖 app。
- `recognition-ui` 复用现有搜索与实时定位来源。`application-core` 复用权限检查、`DraftLocationRequests` 和 `OwnerLocationPreferences`。不要再启用旧的全局 recognition_result_location_v1 偏好存储。
- `app` 层注入获准的地图服务、执行 SDK 必需配置以及保存后写最近记录。只接入实际需要的依赖，签名、密钥、ABI 变动单列。已查 app、两层 result 和 recognition-ui 模块依赖及应用 Manifest，看到系统定位和粗略/精确前台权限，未看到已配置的地图 SDK。运行时再核对全仓、宿主已有配置与已批准授权。勿以首页 AquaGlassMaps 的光效贴图充当地理地图。
- 本期以结果页地点选择为开发范围。详情编辑、隐私设置、游客记录读取是共享调用方。保护已冻结的鱼种、时间、鱼境、手记、背景和保存顺序。不得借机更改 R27 鱼体动效、R28 构图或后端协议。
