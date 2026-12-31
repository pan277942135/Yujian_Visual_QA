# 渔见 AI｜MAIN_CLOSURE_09 从 R023 续跑

**本文件是接续 R022 的执行入口。先救通受信 Main 的高德地图版 APK，再连续解决所有可执行的关键问题。接到指令即改代码、做定向测试、交付并追踪 CI。每轮由 Codex 决定下一步，成功和失败都及时直推 main 并记账，不等用户回复“继续”。**

项目负责人本次明确授权 **08.1、首页 R3、详情 05.1** 重新诊断、必要的生产代码修复、定向自测和修后回归，含受影响的 Z03、Z06。解除 R022 对这三组“等待恢复许可”的限制。旧结论原样保留。本指令覆盖 [原入口](START.md) 中冲突的启动点和上述停测决定，其余范围、验收线、数据保护及发布权限不变。继续同一 09，不从 R001 重做，也不只交分析报告。

## 1　起跑核对

|签发时已核实的断点|判读|
|---|---|
|[Android Main d3ea584](https://github.com/pan277942135/Yujian_App_Aistudio/commit/d3ea584675b48f25a22a00b3f2a0422d575e253c) · [R022](https://github.com/pan277942135/Yujian_App_Aistudio/blob/d3ea584675b48f25a22a00b3f2a0422d575e253c/harness/reports/MAIN_CLOSURE_09/R022.md)|R022 沿用 R020 源码 `219d2eb` 的本地包。三项限定补证通过，未完成 CI 包真机验收。|
|[准入成功](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52988222663) · [Android 失败作业](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52988222704/job/164065173430)|1,856 项单测通过。第 27 步 `Validate registered map QA identity for trusted Main` 报 `BLOCKED_CONFIG MISSING`，七项输入均为空，无 APK。R020 的 52986757104 也已失败，补录旧在途状态。|
|[后端 Main b91774f · R021](https://github.com/pan277942135/Yujian/blob/b91774fbf13e2f3671d26d01068fed9a66823ce7/docs/reports/MAIN_CLOSURE_09/R021.md) · [CI 成功](https://github.com/pan277942135/Yujian/actions/runs/52986796916)|隔离恢复已验证，正式入口和业务验收保留。|
|[R022 逐条覆盖](https://github.com/pan277942135/Yujian_App_Aistudio/blob/d3ea584675b48f25a22a00b3f2a0422d575e253c/harness/reports/MAIN_CLOSURE_09/Coverage.tsv)|266 条原判中已新验 8、依赖不变可复用 13、失败 22、阻塞 176、未执行 47。08.1 独立 19 条为 3 通过、5 失败、11 阻塞。分母分开，旧通过按影响重验。|

1. 在 `pan277942135/Yujian_App_Aistudio` 和 `pan277942135/Yujian` 分别获取最新 `origin/main`，核远端、工作树、并发持有人、未推提交、两仓最新 R 报告、原私有台账、在途 CI 和可复用证据。用 `git merge-base --is-ancestor` 和差异核对签发点。已有更晚安全增量就接续，保护并行工作，不硬退到表中 SHA。编号跨仓唯一，从 R023 起，遇已存在报告先恢复，禁止覆盖。
2. 读 [15 项](Tasks.tsv)、[验收与 Z01–Z08](Acceptance.md)、[历史](History.tsv)、[冻结资源](Sources.tsv)、[代码入口](Code.tsv)、[回执](Receipts.md) 及本轮相关原合同。QA 仓由执行端只读。Android 遵循最新 `AGENTS.md`、`CONTROL_PLANE_REGISTRY.yaml`、状态及同步协议、`harness/FAST_DEVELOPMENT.md` 和 `tools/visual_dev` V1.1。跑 `python3 scripts/validate_control_plane_admission.py`。单设备串行，复用常驻 API 36 与增量编译，CI 和证据分析可并行。

## 2　R023 先把 CI 出包问题查到底

**第一件事查最新 Android Main 对应的 push 运行。** 在 Android 仓确认远端后可执行以下核对命令，按名称和 SHA 选中 Android CI。若本机缺 gh，使用有权的 GitHub 接口做同等核实。

```bash
repo=pan277942135/Yujian_App_Aistudio
git fetch origin main
head_sha=$(git rev-parse origin/main)
gh run list -R "$repo" --commit "$head_sha" --event push --json databaseId,headSha,workflowName,status,conclusion,url
gh api --paginate "repos/$repo/actions/secrets" --jq '.secrets[].name | select(test("^YUJIAN_(AMAP_ANDROID_KEY|QA_(KEYSTORE_B64|STORE_PASSWORD|KEY_ALIAS|KEY_PASSWORD|CERT_SHA1|CERT_SHA256))$"))'
```

若已出包直接验包。否则查 attempt、取消原因、第一处失败及产物。对照 [android.yml](https://github.com/pan277942135/Yujian_App_Aistudio/blob/d3ea584675b48f25a22a00b3f2a0422d575e253c/.github/workflows/android.yml) 和 [location07.py](https://github.com/pan277942135/Yujian_App_Aistudio/blob/d3ea584675b48f25a22a00b3f2a0422d575e253c/scripts/ci/location07.py) 的 `prepare → assembleDebug → debug → 上传`。旧首错只证明作业未收到七项输入，尚无证据认定证书错误或地图 SDK 故障。

### 2.1　先自查，确需本人再联系

核当前仓库身份、Actions 读写能力、Secrets 名称及可见范围、事件、环境绑定、工作流引用和已获授权的安全配置渠道。R022 可见仓库 Secrets 和环境均为 0。读权限不足写“不可见”，不能当作未配置。只查是否存在、能否注入、是否匹配。受保护输入按下表核，普通 Variables、开发机可出图或另一个仓的配置不能证明本作业已获得输入。

|[Android 仓 Actions → Repository secrets](https://github.com/pan277942135/Yujian_App_Aistudio/settings/secrets/actions) 精确名称|管理员在安全环境中使用的来源|
|---|---|
|`YUJIAN_AMAP_ANDROID_KEY`|高德 Android SDK Key，登记包名 `com.yujian.ai.uiv2` 和本次稳定 QA 签名 SHA-1，核对应的实际签名栏。|
|`YUJIAN_QA_KEYSTORE_B64`|原稳定、限制 QA 使用的签名库完整二进制的单行 Base64。|
|`YUJIAN_QA_STORE_PASSWORD`、`YUJIAN_QA_KEY_ALIAS`、`YUJIAN_QA_KEY_PASSWORD`|分别为该库密码、私钥别名、对应私钥密码，三条独立 Secret。|
|`YUJIAN_QA_CERT_SHA1`、`YUJIAN_QA_CERT_SHA256`|由该别名的签名证书导出，和独立登记记录比对。不要填 APK、ZIP 或签名库文件摘要。|

- 已有授权渠道和材料时在授权范围内解决。缺件或无权时立即发一次简报，列缺的名称、设置链接、由谁在何处完成、如何恢复和正在并行处理的工作。先核签名库是否确有备份。本人只需回复“已配好”或“原 QA 签名不可用”。禁止在对话、仓库、日志、命令行参数或回执中传递密钥、签名库、密码或其编码。本地调试地图能用只代表本地链路成立，先核对 [07 身份要求](../LOCATION_FIX_07/Build.md)。若原库遗失，先请负责人确认找回渠道或另行批准新身份及高德登记，说明覆盖升级影响。禁止擅自换签、借用生产私钥、禁用地图、跳过校验或拿手动普通包顶替。
- 名称齐而未注入，先定位作用域、受信事件和引用。确认代码错误才最小修改工作流或构建脚本，补缺项、错误证书被拒和正确输入通过的定向验证。配置到位后，若仍为 `d3ea584` 且原失败运行仍适用，执行一次 `gh run rerun 52988222704 --failed -R pan277942135/Yujian_App_Aistudio`。主干已变则只跟最新适用运行。已有运行就跟踪，未改变输入不反复重跑。遇新首错继续修到出包并核完 CI。
- 缺配置时把实查差异、旧 CI 终态、授权恢复记录和下一动作落到 R023，及时交付，立刻转 `08.1 / R3 / 05.1` 可独立工作。每轮开始及收尾回查，条件恢复优先验包。只缺等待时不空推、不反复打扰。

### 2.2　按三层分开签收

1. **有包**　同一 H 核准入、Android CI 的触发和终态，验 `YuJian-debug.apk` 可下载，立即给可用的 Actions 制品直链、源码 SHA、attempt、大小、ZIP 与 APK 各自 SHA-256。若已上传但后续作业失败，标候选并追首错。
2. **身份正确**　核 `-Pyujian.amap=enabled`、`apksigner`、`aapt`、测试包同签、ABI/高德库、权限与模型，核实际安装包摘要。签名冲突保留原档，改用隔离目标，禁卸载清数据。仅存脱敏校验结果。
3. **地图可用**　同包实测出图、搜索、逆地理、手选回填和保存重读。有可用新点时，大致/精确、准星预览与直接使用两种意图分别查 8 秒窗及近间隔触发，旧点不顶替新点。拒权、关服务、弱网、取消、手填和无地点保存可走通，单层面板安全区不回退。API 36 与 CMS-AL20 Android 16 标准字号/显示、1× 动画分列。实际连续两次拍摄、定位和中文组字缺真机才请本人配合，附同包链接与最短复测路径。

## 3　三项恢复决定立即生效

在 R023 私有记录中保存本文件实际提交链接与本次用户授权，关联各原任务、问题 ID、旧台账摘要、首败、已试修法、原次数及停止原因。保留封存的 `JOINT_DIAGNOSIS`，先据旧证据做联合诊断，提出可反证的新假设和最小观测。按主仓允许的新授权续验计划登记 `authorization_ref` 与历史引用，冻结范围后用 `python3 scripts/check_functional_rounds.py <私有台账路径>` 校验。不得向已终止台账硬追加、清零、改名、迁移耗尽次数、套用他项 `approved_recovery` 或改门禁。缺原证据先在授权目录找可核同源副本，精确记录缺口。

**不用再向用户申请这三项的诊断或修复许可。** 对本次有新依据的修复，各按原专项矩阵执行一轮自测、一次针对性集中修复、一轮回归，允许分多个交付轮及时推送。无改善立即换诊断方法，保留反证。有新根因按授权和主仓规则继续处理。遇硬性停测只暂停对应验收，报告具体规则、退出码、剩余问题与恢复条件，继续可做的诊断、修复和其他链路。提交次数与正式验收次数分开。

### 3.1　08.1 先解决真实鱼体接管，再修回身和方向

- 对照 [两轮实测](https://github.com/pan277942135/Yujian_App_Aistudio/blob/d3ea584675b48f25a22a00b3f2a0422d575e253c/harness/reports/REALM_SWIM_FIX_08.1/REPORT.md)、[19 项](Cases08_1.tsv) 与 [冻结路线](../REALM_SWIM_FIX_08.1/PLAN.md)。优先 A01/A03。双鳜鱼结果 68 次配对、0 次接管，66 次姿态落后超 126 ms，中位 242.7 ms。草鱼也未稳定接管。以手持鳜鱼成功首接为对照。
- 从 `PondSession → PondView.offer → PondRenderer → SurfaceTexture → SwimBridge.firstLatchMatches` 按同一时钟串起素材、实例、viewport、epoch、帧号、姿态采样、提交、纹理时间、实际显示、接受/拒绝原因。分清渲染慢、队列滞留、读到旧纹理及轻量层已前进。依证据处理过时排队、首帧时间和同姿态交接，旧票据过期保护保留。禁止仅放宽 126 ms、卡住轻量层、持续用平面鱼或仅用接受计数判通过。
- B02/B03/B08 联查 `PondMotion`、姿态、深度投影与真实材质。复核草鱼 #32→33 沿头反向 1.62%W、冷开双鳜 #72/#147 缩成薄片。分离转弯投影、视差、缩放和真实倒游。保住冷开 1.93 秒与已测四秒推进效果。验近景 ≤2.5 秒、后 500 ms 无二次放大或回退，首稳后固定 4 秒沿头推进 ≥20%W，直航任意 2 秒 ≥2%W。未知方向随流按原弱判规则独立验收。保住多鱼归属、蒙版、摆尾、五境 V10、点水、翻面、离线重开及 06 时钟。
- 普通入口连续录制揭晓、结果 ≥20 秒、详情 ≥32 秒，覆盖 18/30 秒过圈、冷开、晚到、反向、失焦恢复。19 项逐条判，5 项旧失败及 11 项旧阻塞分别销账。原型实屏缺件优先核私有 `Yujian_Swim_R2_Frozen.zip` 及原片版本。路线图、日志、开发变体不能替代实录、独立盲测和自然度终审。

### 3.2　首页 R3 先保住字和鱼，再减卡顿

- 读 [R013](https://github.com/pan277942135/Yujian_App_Aistudio/blob/d3ea584675b48f25a22a00b3f2a0422d575e253c/harness/reports/MAIN_CLOSURE_09/R013.md)、[R019](https://github.com/pan277942135/Yujian_App_Aistudio/blob/d3ea584675b48f25a22a00b3f2a0422d575e253c/harness/reports/MAIN_CLOSURE_09/R019.md) 和 R020。定位亮景 #30–32、月夜 #32–33 标题矩形截断，检查 `ResultSurface.style04` 正面条件与 B 面实际录制、`SavedPhotoFlight / RealmPhotoPlane / RealmCanvas / HomeRealmScene` 的裁区和绘制顺序。按活跃面、源记录和真实轮廓保证字层完整、主鱼唯一接管。已撤的无效回填方案不照搬。保持 R020 路由同步，不能再提前消费入境。
- 同图明暗各录完整 ≥7.2 秒，核四次触水、4.8 秒前后及一次落定。逐帧排除横竖双体、漏播、丢字和闪底。单/三/五尾比较 UI、RenderThread、GPU、栅栏等待、解码、纹理释放。模拟器单/五尾 P95 118.9/129.2 ms 仅作定位。60 Hz 正常硬件 P95 ≤33.4 ms、无 ≥100 ms 连续冻结。禁减鱼、降材质、缩时、关互动换速度。

### 3.3　详情 05.1 分段修进退场、水膜和短屏

- 沿 [05.1 原矩阵](../DETAIL_IMMERSIVE_FIX_05.1/Acceptance.md) 28 项核准备、直达、临时水膜、时间显示。旧 #68–75 先查 `SavedPhotoFlight.drawFlightWaterMembrane`，#76 起再查 `DetailPhoto05 / DetailOptics05`。用记录、图像、投影、透明度、层归属和首个实际可见画面对齐，消除旧膜横边、矩形和空帧。与首页共享文件串行，修改后两路交叉回归。
- `CatchDetailTransition` 分解点击、首反馈、准备、首绘、精绘接管、返回、原卡首绘、释放。首个可见反馈 ≤100 ms。草鱼与鳜鱼同配置冷热各五次，报原值与 P50/P95，沿用各自热进入限值，不能移动计时点。`DetailFacts05` 实测 360×740 dp、1.3 倍字下时钟、最小宽、分隔线和行高，分钟完整，无挤压。首页/列表/保存直达、即退、手势取消和再入不退桌面、不丢位置、不二次保存。

## 4　每轮如何交付和接着跑

1. **自主选题。** 先收在途 CI 和外部变化。出包、数据安全与新增 P0/P1 优先，然后按首错、影响面和依赖选择一组同根问题，最多 1–3 个可见结果。对正例、反例、相邻保护做定向验证。通过即锁证，失败按新证据再修，缺证补同候选。每轮不扫全部 266 条，不扩散新功能。
2. **逐轮实交。** 记录 B 基线、S 实际测试源码、H 本轮推送头。源码与测试先提交 S，报告引用已存在 S，状态检查点按主仓分开。无代码变更写实测来源。Android 用 `harness/reports/MAIN_CLOSURE_09/Rnnn.md`，后端用 `docs/reports/MAIN_CLOSURE_09/Rnnn.md`。逐条写首错、前后值、改动/撤回、命令、四类结果、证据索引、风险、未决项、下一动作。原图、原日志和敏感资料只存私有目录。
3. **成败均及时直推。** 限定本轮文件，核暂存差异和准入后 `git push origin HEAD:main`，查远端等于或包含 H。禁止强推、覆盖他人、等所有专项结束才提交。危险改动先定向隔离或撤回，照交安全增量及失败记录。拒推则保全本地提交，写 `PUSH_BLOCKED` 并排查。不为凑轮数空推。
4. **追到终态。** 每次推送按仓库、H、push 事件查实际工作流，登记 run/attempt、链接、结论、首错和制品。先发一屏简报，在途可记 PENDING，随下一轮补终态。不可将取消、跳过、无触发或其他 SHA 的通过算本轮通过。最后一轮在独立回执和交付消息补齐，避免为记录 CI 再触发。可并行做不改变待签候选的工作。
5. **每轮简报统一用** `Rnnn｜目标与修前→修后｜PASS / FAIL / BLOCKED / NOT_RUN｜S→H、推送｜CI 与 APK 链接｜关闭/重开/仍缺｜需本人事项｜下一步`。给完继续执行，不等逐轮确认。

## 5　收尾条件

三组恢复之外继续 [原总任务](Tasks.tsv)。保护 01–08 和 05.1 已通过路径，尤其两条游客记录保存与强停重读、数字光标/纠错、03 三底和聚光、04 金线、06 双波与凝字、07 单层地图、08 真实资产与旧档静默恢复。补实拍、弱网、低置信、中断及真键盘。C1/C2 先做获准环境的账号隔离、鱼鉴映射与恢复，C3 仅原成就范围。缺正式端点、独立标注、素材权属或本人通行密钥时按项列出，禁止重放 211、代签、人为放开服务或生产迁移。

A0–A5、B1–B5、C1–C2、Z1 和新增 P0/P1 关键项均须有证据，关键 FAIL、未解 BLOCKED、必测 NOT_RUN 均为 0。以包含最终改动且双 CI 通过的同一 APK 做 Z01–Z08，换包重验受影响项和主链，实机、模拟器、人工观感、业务签收分列。给最终安装包、双仓 S/H、CI、旧失败去向和回退说明。非关键余项另列。

**总任务不预设结束轮号。** 尚有独立工作就继续。若所有可独立工作均已完成，剩余确需外部条件，明确写“未闭环”，仅列必要配合、影响项、已完成证据、恢复命令与下一可用轮号。授权不包含发布上线。
