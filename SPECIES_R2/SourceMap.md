# Android Main 变更定位与实施次序

编制核对点 [625ceb0](https://github.com/pan277942135/Yujian_App_Aistudio/commit/625ceb0f1ad1b7f518d2c50e531a032f2fb96d5a)，状态关联源码 a99597cd，已含地点 R3.1、时间 R2 及 R28-B.1 构图首批。文件全路径和 Git blob 见 sources.tsv。以下行为来自静态阅读，须以执行时 main 及实屏重新确认。

|实际文件与符号|现状与改造|
|---|---|
|recognition-result-components / RecognitionSpeciesSelectorScreen.kt，choose、SpeciesGridCard、SpeciesThumbnail|当前两列，窄屏或大字一列。默认分区列表、180 ms 延迟搜索、远程封面、底部暂不确认。重构共享全屏内容，入口上下文、无障碍及测试语义保留。状态上提为一次选择会话，分离浏览、搜索、手动、提交。使用本包标准透明图优先，保留旧资源加载器供其他页面|
|recognition-result-ui / RecognitionResultScreen.kt，selectorVisible、selectorSpecies、openSpeciesSelector、chooseSpecies|当前用遮罩和 86% 高圆角底板包装。仅替换鱼种容器为全屏，父层 BackHandler 让子页先处理。保留打开时才合并 availableSpecies、DemoData、预测候选的策略，不给识别首帧加预解码。补入当前显示名、类型和回执，保留中低置信上下文与原候选直选|
|同文件 confirmedResult、PickClock、FeedbackPolicy.canConfirm、requestsToSave、FeedbackDraft、CatchSaveDraft|空 key 会回到待确认，旧 dirty 判断只比 key，旧纠错判断只看是否等于 top1。补齐显式手动/未定类型、名称脏检查、资料和反馈边界。保持真实 image、draft、model 和 prediction，临时取消不触发选择。不要把所有空 key 直接当作已确认|
|recognition-ui / ResultSurface.kt，修改鱼种及 InkSpeciesTitle|只在需要时修触发、长名和无学名时的显示。改名后旧凝字不得覆盖新名，单行过长可省略但须保留原值及完整无障碍文案，不挤长度、重量和照片。严禁重做 R28-B.1 投影|
|app / FishRecordEditSheet.kt，speciesOptions、selectorSpecies、speciesInvalid、CatchEditTarget.SPECIES|已有全屏 Dialog 与 manual_unknown，保存时新 ID 不在 speciesOptions 可能被改为手动。共用新选择器及同一可信目录，辨别原旧值和新选择，校验与回填同源。历史不弹二层重复 Dialog，不提前落库，取消不改变旧名|
|application-core / GuestCatchRepository.kt，species_id、species_name、confirmedSpecies|核查保存、JSON 重读、统计以及游客迁移。沿调用追踪正式登录仓库、详情、手账、知识关联和同步。仅在原有语义不匹配且测试先复现时改共享数据代码。不得以游客成功代替账号成功|
|RecognitionSpeciesSearch、SpeciesSelectorRecentStore、SpeciesThumbnailLoader、R24UiMediaContractTest|用 git grep 定位实际定义和调用。旧测试要求全局去重，R2 要固定12格和快捷区可同时展示同一物种。保留原通用方法及测试，增加 R2 视图投影和排序测试。同区按 ID 去重，跨区用区域加 ID 作稳定 key。核对测试标签重复问题，旧契约变化写明替代断言，不删测试求绿|

## 先验证数据再替换界面

1. 在当前 Main 查 FishGuideItem.id、预测 speciesKey、离线鱼种表、远端合法值及 manual_unknown 约定。产出20行映射表，列为 Demo ID、标准名、应用 ID、可保存性、别名、素材 SHA、证据。android/catalog.json 的 ID 是参照，禁止将它按索引写成分类器编号、按同名猜应用 ID 或默认扩充模型。核对黄骨鱼/黄颡鱼、翘嘴鲌、红眼鳟等不同命名。存在歧义时保留当前原值，记录具体冲突，不把标准种悄悄降成手动。需要服务端变更的部分单列。
2. 共享选择结果区分未操作、标准、手动有名、主动未定。当前记录与试填分离，返回只丢试填。结果页原子提交检查 owner、draftKey、activeDraftKey、gate、saving、clock，历史检查 owner 与 record.id。选择中防连击、旧回调和关闭后写入，拒收或取消可继续操作，释放锁。选择以单次回填为界，保存仍用宿主原按钮。
3. 手动有名与未定优先复用已有手动记录能力，未定显示「未定鱼种」。如存储必须非空，采用两端已支持的手动 ID 和可回读语义，单测同 ID 改名、空白、旧「手动记录」、用户输入与占位同名的边界。禁止覆盖已有记录、编造标准 ID、把未定或自定义算作新标准鱼种、把私有名称作为模型纠错样本上传。保存所需字段遵守已有数据协议。没有可靠区别时明确报告限制，不扩大后端范围。
4. 原 choose 在回调前 commit(item.id)。改为宿主接收后更新本草稿的最近选择，仿照 Demo 切离当前标准鱼时将它设为最近，点同种保持。手动、未定不进入标准最近。跨记录优先沿用现有已保存历史，在成功边界持久化并按 owner 隔离，失败、取消、切账号不得污染。无可信历史时显示空态。这里是生产适配，Demo 初始值仅作对照。
5. 先跑受影响模块及新增纯逻辑测试，检查实际 Gradle 任务。建议 :recognition-ui:testDebugUnitTest --tests '*R24UiMediaContractTest*' 单独调用，另跑新规则、结果与历史入口、app 保存回读、资源链接和 :app:assembleDebug。定向检查检索排名、退出保护、确认时钟、来源统计、游客隔离与同 ID 改名。记录实跑数、跳过数和首败。全仓历史失败先对照未改基线，勿干预其他专项。
