# 执行、交付与继续条件

本文件与 [Contract.md](Contract.md) 合读。指定执行者 AI Studio。实际开发位置仅 pan277942135/Yujian_App_Aistudio main。合同包在 QA 仓。不要把 QA 仓作为应用远端，也不要把参考脚本和照片写入 APK。

## 1　每轮的固定动作

1. 查本地、远端、最近记录、已有轮次、前轮 CI 及阻塞变化。先核实 Android [R035](https://github.com/pan277942135/Yujian_App_Aistudio/blob/695ee87430b8a029b699bd09970455e52e35d6b3/harness/reports/MAIN_CLOSURE_09/R035.md) 和更新记录。轮号取主仓报告、已共享台账及本地保全记录的最大号加一。记录实际基线 B。若并行同仓修复，先核源文件和轮号归属，保留对方工作。
2. 从 P0-A 开始，记录一个可反证的假设、首错、影响入口、保护点与回退方法。复用成功证据缩小排查范围。失败先补观测，不能循环调相同参数。已修只回归；无法拿到硬件先做自动化、替代环境和独立问题。
3. 自测一轮。普通入口留修前证据，补最小失败测试，实施受限修改，跑目的用例、负例和邻接保护。按首错针对性修复，提交受控源码和测试 S。若无须改码，S 指实际测试的已存在提交。不允许仅补断言或改阈值制造通过。
4. 在干净的 S 同源候选上做一次同包回归。每个开发轮必须执行 Cases.tsv 全部 CORE，即两条连续保存链、鱼境、转正、冷开、详情、负例和交付。另跑受影响 EXT、上一轮失败和新发现反例。A 涉及 S01–03，B 涉及 R01–03，C 涉及 M01–02，相关视觉或分类涉及 V01–04。跨组按并集。修后仍失败，保留初始结果并带入下一轮，不以重复成功的一次覆盖失败。若不能构建或运行，如实记失效点和未执行，及时交付，不阻塞其他可做工作。
5. 主仓原生计轮用 scripts/check_functional_rounds.py 与私有版本账，按仓内实际参数执行。禁止改写历史 STOP、JOINT_DIAGNOSIS、未签收及失败。遇既有停止项，核本次用户授权与新增真机证据，依原规则登记 authorization_ref、旧轮、失败与新假设。在同一失败上无新增证据时换观测点、复核旁路或停止该假设，不能清空预算不停盲跑。
6. 准备脱敏报告及检查点，直推并开始后台追踪。核上一轮所有 pending；执行下一项不必等用户。禁止只跑状态、空提交、刷计数、只追加报告代替尚可执行的代码修复。每轮给一屏摘要。

## 2　构建和同包

先从主仓根目录执行，只使用已授权工具和已有环境。

```bash
git status --short --branch
git remote -v
git fetch origin main
git rev-parse HEAD origin/main
python scripts/validate_control_plane_admission.py
./gradlew --version
./gradlew projects
```

记录 remote 时去掉带凭据的信息。保持干净的产品快照，不重置用户工作；确认在 main 且可快进才 git merge --ff-only origin/main。JDK 21、仓内 Wrapper、Android SDK 35 / Build Tools 35.0.0、Platform Tools。先通过 projects 和 tasks --all 核实任务名。按影响面取用以下实际任务，受信 QA 出包沿用主仓原工作流。

```bash
./gradlew :app:testDebugUnitTest :recognition-ui:testDebugUnitTest :recognition-result-ui:testDebugUnitTest
./gradlew :app:assembleDebug :app:assembleDebugAndroidTest
adb devices -l
```

筛选真实测试名，记录命中数。零用例不能报通过。设备安装和 instrument 仅针对已核准的隔离目标与指定用例，不跑破坏性全量设备测试。集成收口执行仓内规定的 ./gradlew test、:app:lintDebug 及应用和测试包编译，分开记录命令、耗时、用例数、退出码、首错。编译测试 APK 不是设备执行。缺 KVM 时不要长时间软件模拟。优先已连接硬件或受信远端执行。

- 每轮 S 构建后锁定一个候选 APK 与内容 SHA-256，记录构建方式、实际安装文件摘要、包名 com.yujian.ai.uiv2、签名核对结果、ABI、设备与私有账号别名。受信包用 apksigner、aapt、sha256sum 核验。按真实安装路径校验，不以压缩包摘要冒充 APK。换签换隔离环境，禁止卸载、清库或覆盖私人鱼获。
- 逐轮可并行做本地候选全链路回归和 H 的后台出包。两套结果严禁混合。最后选取包含全部修复、两条 CI 成功的**同一个受信 APK**，对该包完整重跑 CORE、EXT、Z01–08 和全部新增关键反例。若各设备不支持同一个包，应选兼容正式候选或分开标阻塞，不能跨 ABI 构建拼接。受信包内主程序与测试包分辨身份。历史 APK、测试夹具、仅 Debug 注入均不替代普通入口。
- 真机优先 HUAWEI CMS-AL20、Android 16、标准字号与显示、动画 1×。辅验 API 36、720×1600、280 dpi 和真实手势导航栏，以及 360×740 dp / 1.3 倍字。确认系统手势确有进度，模拟器无边缘处理器须换隔离配置。时间线以原速视频、绘制事件、Perfetto 或帧统计对齐。照片与数据私存，成功、失败、阻塞、未跑分列。

## 3　成败均推送

- B 是本轮起点，S 是受测源码，D 为报告提交，H 为符合主仓规则的最终检查点。报告写入 harness/reports/AISTUDIO_MAIN_CLOSURE_10/Rnnn.md，索引按实际轮号顺延。历史 09 不覆盖。程序与测试提交 S，报告引用已存在的 S，按主仓协议单独提交所需状态检查点。H 不能引用自身。最终核实 S 到 H 只含报告/合规状态增量，若含产品变化则重验。
- 有用的安全增量无论业务验收通过与否均及时推。不得提交秘密、用户资料、越权改动或已证实会造成数据损坏的路径。危险变更先最小隔离或撤回，只交安全部分、失败测试与复现报告。主仓准入失败修正原因，不关检查，不重写历史。推送前核 git diff --cached --check、逐文件审核、准入、git fetch origin main 和 git merge-base --is-ancestor origin/main HEAD。确认当前 HEAD 可推，执行 git push origin HEAD:main。再 git fetch origin main 并核 git merge-base --is-ancestor "$H" origin/main，其中 H 为推前 git rev-parse HEAD 得到的完整值。
- 上游推进时保留对方提交，在新基线重新应用自己的必要差异和相邻测试，记录新 S/H。禁止强推、自动合并、跳 CI、绕保护或将所有轮次攒到最后。无远程写权限则记 PUSH_BLOCKED，保全提交与可应用补丁、报告，给出精确恢复点。不能把 AI Studio 的本地快照、下载按钮、PR 或模拟日志称为已推送。

## 4　CI 回执必须到终态

每次 H 均按仓库、分支 main、完整 SHA、事件 push 查 **control-plane-admission** 与 **Android CI**。参考 tools/ci.py。若工具环境只有 GitHub 连接能力，直接用同条件查询。轮内可先报 PENDING，随后轮次补齐；继续开发不等于丢弃结果。轮末收每个 H 的 URL、run、attempt、首错作业与步骤、结论、制品 ID、大小、下载和摘要。排队不重复触发。取消、跳过、过期、异 SHA 和无触发均不得报绿。确认确实无触发后先查路径过滤、权限和事件，再按主仓授权的同 SHA 方式补跑，保留原状态及补跑来源。不能把其他提交的绿灯顶替本轮。

失败先看首错，基础设施与业务分开；确定同源瞬态失败才针对失败 job 复跑并保留旧 attempt。代码缺陷转下一轮处理。制品缺失、签名错误、Key 未注入、无法覆盖安装、地图无法实际工作逐项列出，不能仅凭 CI 成功关闭。最后一个 H 的 CI 终态在交付消息与仓外回执给出，避免“记录回执→再推→再出包”的死循环。

## 5　何时结束

每轮摘要格式为「轮号｜首错和修改｜实测前后｜四类数量｜S/H｜Push｜双 CI 及 APK｜关闭/重开｜剩余与下一步」。正式收口列出所有轮、最终受信安装包链接/大小/SHA、设备证据、旧失败去向、回退办法。继承受影响的 01–08.1、首页 R3、09 关键遗留和本次新增项，外部门禁另列，不扩展其他功能。无关键缺口才可结束为通过。授权不包括发布。

无轮数上限。还有独立可做项时自动继续。若环境没有 Git、可写主仓、ADB、可用真机、原图真值或获准服务，先跑可用层并尝试已有获准通道。确实只剩外部阻塞时，交付未闭环清单、影响项、已完成工作、需要谁提供什么、复验动作和下一空轮。禁止索取明文 Key、密码或私钥。上下文中断后从最近已推报告、未完 CI 与私有账恢复，不重复已签证据，不另建平行任务。
