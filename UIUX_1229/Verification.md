# UIUX_1229｜本轮基本软件检查与停止条件

**执行级别 BASIC_PUSH**。仅 Android 产品代码、关联必需的本地资源和基本测试。本次用户明确要求高于默认模拟器、运行时和验收轮次要求。旧的设备记录、轮数、未闭环缺陷与预算原样保留。不得把本轮写成专项验收通过。

## 开始前

1. 从入口地址确定资源仓的准确提交，取同版本 ZIP 和清单。仓外校验，以解压根的 `python3 tools/check.py` 确认资源、基准、采样和用例完整。不要把工具装入产品。主仓先核对改动归属和当前有效仓规，再 fetch，执行准入和只读的 `python3 <解压根>/tools/preflight.py <Android 主仓目录>`。工具仅比较本地引用，不能代替 fetch、源码检查或仓规准入。
2. 判定是否已经存在等价实现。只补当前实际差异。若全部符合且既有提交已推送，按提交核对后如实停止，不制造空提交。
3. `Cases.csv` 是 4 个工作包和交接保护的检查矩阵。将可在宿主上验证的重要不变量聚合到现有单测或少量参数化测试。DEVICE_LATER 只描述未来观察点，不触发排期、执行或跟踪。

## 本地基本验证

- 先做 `git diff --check`，核对新旧资源和调用者，避免误打包示例、无用体积增长、旧标签残留、资源限定符漏改。检查暂存范围和 `git diff --cached --check`。演示图、水域、图标和动画文件可按清单核对图像尺寸、透明通道与资源引用。
- 用本地 JVM 假时间、假状态和无副作用回调检查资格与恢复、会话隔离、首页分流、星月同点、双波、任选鱼种、水境稳定、咬钩门槛、提拉晚拍、快照身份、一次性事件、示例零写入。以本轮最少相关单测覆盖真实生产函数，不能反向从 CSV 插值驱动生产，也不能只断言常量。
- 复用可用的 CatchArchiveStateTest、HomeInteractionTest、ResultLandingUiTest、EmptyHomeLayoutMappingTest、R212DawnMathTest、R3ShutterPulseTest、HomeGoldTest、HomeCardSequenceTest、StartupCrashReportTest 等。按实际变更裁剪。已有 test 覆盖项不用重跑。
- 仓规当前为 JDK 21、项目 Wrapper、compileSdk 35。若后续仓规变化，取当前允许的主机端最小有效组合。当前主机侧命令如下，兼容任务可合并。

~~~bash
./gradlew --version
./gradlew projects
./gradlew test
./gradlew :app:lintDebug
./gradlew :app:assembleDebug
./gradlew :app:assembleDebugAndroidTest
~~~

最后一项仅为仓规要求的编译。执行前复核最新构建任务依赖，任何会启动、连接、探测设备的任务均不得执行。**不运行模拟器、ADB、KVM 探测、真机、connectedCheck、connectedAndroidTest、managed device、设备烟测、录屏、逐帧、性能、专项 QA 或多轮回归。** 不安装任何包。不改工作流、控制面校验规则、测试断言或跳过参数来伪造通过。历史默认的模拟器轮次在本单明确延期。保留实际失败原因，必要的本地检查失败先在本单范围内修复，再只重验受影响部分。

## Main 变化与提交

- 提交前再次 `git fetch origin main`。确认本次识别的最新远端为候选的祖先，检查当前工作区与差异。远端如有推进，保护已做工作，先核对新代码、仓规、真实命中入口和共享依赖。对未发布任务差异在最新 main 上重新应用必要部分，不覆盖已合入修复或他人文件。保留历史，回到本轮受影响的基本检查，并按实际最终 SHA 重做准入。禁止用无关合并、硬重置、强制推送或固定审查 SHA 绕过变化。
- 产品提交只含本单。若仓规要求单独状态检查点，以真正源提交为引用，检查点和源提交可一起正常推送。记录当前源 SHA 与最终 push HEAD SHA。按最新 .github/workflows/android.yml 检查普通推送路径，不加设备或运行时触发标签，不手工 dispatch。不额外开启任何设备任务。
- 正常执行 `git push origin HEAD:main`。如发生非快进拒绝，再按上段同步，禁止强推。推送成功时核对远端接收了本次提交。若随后又有别人推进，应检查祖先关系，仍按自己本次 push 的完整 head SHA 查询，不能把后一个人的 CI 当作本次。

## 确认创建后立即结束

用现有 GitHub 只读凭据按实际仓库、push、main、android.yml 和本次完整 PUSH_SHA 查运行。以下命令只读取触发情况。

~~~bash
gh run list --repo pan277942135/Yujian_App_Aistudio --workflow android.yml --branch main --event push --commit "$PUSH_SHA" --limit 3 --json databaseId,headSha,event,status,url
~~~

发现精确匹配记录立即结束，排队即算已触发。若暂未显示，只可每 5 秒查询一次，累计不超过 60 秒。权限错误、无匹配或工作流未触发，按实际说明并停止。不等待 CI 完成，不 watch、不补发、不 rerun、不取 APK、不创建后台跟踪。无法安全提交时说明保全位置和真实阻塞。

**最后仅回复**　实际 BASE、各项新增或复用、改动范围、基本检查及失败或未执行项、必要的本地构建摘要、源码和推送 SHA、Android CI 链接或未确认原因、设备测试 NOT_RUN_USER_DEFERRED。手机观感、真实触觉、系统掩膜及流畅度均未验。
