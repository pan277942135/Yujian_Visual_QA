# CI 地图交付合同

## 1　目标与真实条件

普通受信 android.yml 的本仓 push main 必须交付**地图版 YuJian-debug.apk**。不能只给本地包、另建只有手动触发才带图的流程、依赖提交标签或仅在 Release 开启。现有另一路 ARM64 QA Release 在触发时同样履约；本专项不为制造第二个 run 而改变触发语义。未触发的变体写未构建。实际下载哪一份就测哪一份。交付范围不含商店发行与正式签名变更。

按[高德 Android Key 配置](https://lbs.amap.com/api/android-sdk/guide/create-project/get-key)核对真实包名和证书 SHA1。CI 验证还要固定证书 SHA256 和整包 SHA256。三者不可混淆。沿用已授权账号与密钥存放方案，不创建或轮换生产证书。以下为建议的变量名，沿用等价现有名称优先。

| 输入 | 交付要求 |
|---|---|
| YUJIAN_AMAP_ANDROID_KEY | 已授权 Android SDK Key，核 Android 平台、地图与搜索/逆地理可用范围以及签名绑定；Web 服务 Key、空串或仅格式合格均不算可用 |
| YUJIAN_QA_KEYSTORE_B64，YUJIAN_QA_STORE_PASSWORD，YUJIAN_QA_KEY_ALIAS，YUJIAN_QA_KEY_PASSWORD | 现有稳定且限 QA 的签名；可复用受信签名服务。不能使用仓库公开的通用密钥或每次临时生成的证书。无权替换现有用户的签名链 |
| YUJIAN_QA_CERT_SHA1，YUJIAN_QA_CERT_SHA256 | 由已登记证书与高德控制台记录核对的期望值。不可用待测 APK 自己计算的值作为期望值。若变体签名不同，分别提供实际映射 |
| applicationId、ABI 与 SDK 证据 | B0 普通包 com.yujian.ai.uiv2，核最终清单。不得误用 .v101qa。完整 APK 至少支持 arm64-v8a，并保留该路径原有 ABI。报告 SDK 坐标、解析版本和对应原生库名 |

启动即核环境和权限，只查配置项是否存在与非敏感证书标识。不要索取明文 Key、密码或密钥库。已有授权材料可用时直接接入。真实缺项列最小前置动作、位置和失败码，继续独立开发、测试与推送。无权配置外部平台时不得擅自创建账号或改变计费。该包必须标 BLOCKED_CONFIG，不能猜测可用。

## 2　具体落点与构建一致性

1. B0 app/build.gradle.kts 16–26 默认 off，132–141 开启时只给 debug 写 Key。为本次受信 main 交付明确传 -Pyujian.amap=enabled，并通过受保护环境传 Key。对实际 QA release 有条件赋值，原正式 release 保持既有边界。沿用源集切换，off 选 noMap；verify 仅编译校验，永远不得出地图交付物；enabled 必须真 implementation。不要仅把默认值改成全局开启。Key 或签名失配立即输出安全错误码。
2. .github/workflows/android.yml 485–497 临时证书只保留给无需高德的隔离路径。地图路径从可信存储恢复固定 QA 签名，在 Gradle 任务开始前验证别名和指纹，禁止找不到时临时补造。B0 debugConfig 指根目录 debug.keystore，QA release 复用 debugConfig，现有硬编码默认值不可作为稳定授权签名依据。给受信 QA 单独建 signingConfig 或严格限定覆盖，使用 RUNNER_TEMP、最小权限、构建后清理，不写入源码和可上传目录。不改 appId，不在失败时自动卸载旧应用；签名不兼容先保全数据，在独立测试用户或专用设备验证。
3. 源码、构建参数与 APK 一致。核 499–525 debug + androidTest、528 起实际包检查、560 lint、563 release 编译、580–592 条件 QA release、642 起 runtime pair、677–699 普通下载包、后续别名/整包归档。适用任务共享已冻结的 SDK/ABI/签名及 source SHA，避免 assembleDebugAndroidTest 或后续任务无参数重建覆盖已验包。对同一 variant 的 runtime、安装副本、别名分别算 SHA256 并相等，正式发布和测试 APK 不混淆。沿用原 Build Once、模型、资源、源码与打包校验。不要只修某一个上传文件。安装 APK、instrumentation APK 签名必须兼容。
4. B0 296–304 对 universal/x86_64 用 3dmap 9.8.3 + search 9.7.1，对仅 ARM64 用 11.3.300_loc11.3.300_sea9.8.1。核 resolved runtimeClasspath、重复类、Manifest 合并、ABI 和混淆后服务可用性。检查 ARM SDK 是否声明额外权限或后台组件，移除本项无关能力且保持已有功能。禁止用 ARM 转译模拟器替代 x86_64 原生测试。若 Release 有反射裁剪问题，只加经证据确认的最小 keep；不能关闭 R8、删模型、缩减原 ABI 或伪造版本。
5. 授权条件必须校验仓库全名、本仓已审可信代码、event、ref、checkout SHA 与既有准入；本项面向 push + refs/heads/main。不能把 PR、fork、任意分支、workflow_run 的外部代码变成取密入口。受信手动构建另核授权和确切提交。使用[GitHub Actions Secrets](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets)，仅授权步骤可见。禁止公开凭据、命令行传秘密、输出 SetApiKey 参数、打印环境、上传签名文件、私有缓存、未脱敏构建诊断或 BuildConfig 源文件。客户端 SDK Key 随客户端使用，不能承诺装包后仍不可见，必须做包签绑定和最小用途限制。日志只给布尔、自检码与证书公开指纹。参考[Android 定位授权](https://developer.android.com/develop/sensors-and-location/location/permissions/runtime)及[签名验证](https://developer.android.com/tools/apksigner)。

## 3　验包要求

在普通交付上传之前校验所有者、SHA、variant、签名、依赖与 APK。避免把待测 APK 先传给用户再做判定。加入最小 CI 断言与负例，不允许通过跳过已有检查让构建变绿。仅地图前置缺失时仍运行独立的非交付检查，最后明确地图交付失败，不能把 off 包标记为用户下载包。回执明确区分缺配置、构建失败、地图服务失败与真机未测。

- 检查 APK 最终 applicationId、前台粗略与精确授权、联网权限、不得新增后台定位；精确 SHA1/SHA256 期望签名；高德地图、搜索/逆地理运行依赖与实际 DEX、arm64 库和需要的 x86_64 库。依赖声明和 Key 非空不能代替真实验包。SDK 指纹以所用 AAR/版本真实清单为准，不能猜测。包内版本与 CI 注入 H 及已有模型追溯互证。混淆时参考同次 mapping 作内部核验，禁止上传明文配置。
- 附 apk_probe.py 是仓外辅助工具，要求 SDK 的 apksigner、apkanalyzer 在 PATH；用实际解析的地图库文件名作为 --map-lib，变体有不同库时分开测。它只查安装包静态条件，不执行 DEX 语义、Key、网络或运行时签收。另用候选生产代码非敏感自检证明 enabled、地图 factory 存在、真实服务调用路径与 consent 状态；不输出 Key，不注入假地图。确保 CI 中对应校验已移植进应用仓合适位置，不能依赖仓外 KIT。
- 实机必须使用从该 H 的制品下载并验过摘要的原始包，不能签后重打或换成本地包。至少证明授权前地图无越权、同意后有真实瓦片可交互、POI 查询和选点反查、拒绝系统授权仍能选、允许后取得新点并回填、保存重开一致。结果分别标 APK_STATIC、MAP_RUNTIME、FIX_RUNTIME、REVERSE_RUNTIME、SAVE_RELOAD、HUAWEI。只有全项有证据才可说“当次 CI APK 在目标真机地图定位可用”。没有连接设备、无网络或平台授权缺失时必须写未验证或失败，并交付实际可核验部分。此动作只核同一发布候选制品，不追加第三轮开发。

~~~bash
python3 "$KIT/apk_probe.py" "$APK" --cert-sha1 "$YUJIAN_QA_CERT_SHA1" --cert-sha256 "$YUJIAN_QA_CERT_SHA256" --map-lib "$AMAP_SO_FROM_RESOLVED_AAR" --abi arm64-v8a
~~~
