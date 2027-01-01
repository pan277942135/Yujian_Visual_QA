# 配套工具用法

在 ZIP 解压后的 AISTUDIO_MAIN_CLOSURE_10 目录运行。Python 3.9+ 标准库。Actions 查询额外需要已获准的 GitHub CLI，只有只读 GET 请求。可用主仓既有工具或 GitHub 连接器完成同口径操作。不要把回执、凭据和原始视频写进本目录。

## 1　启动和账本

```bash
python3 -B tools/check.py kit
python3 -B tools/test_checks.py
P="$(pwd -P)"
D="$HOME/.local/state/yujian/AISTUDIO_MAIN_CLOSURE_10"
umask 077
mkdir -p "$D"
```

在应用主仓确认轮号后设置 ROUND 为本次实际值，例如 R036。在同一终端保留 P 和 D。以下不会覆盖已有矩阵。

```bash
python3 -B "$P/tools/check.py" init "$D/$ROUND.tsv"
```

填写 [默认结构](templates/Results.tsv)。每行保留原 case，状态为 PASS、FAIL、BLOCKED、NOT_RUN。head 填本候选对应的完整推送 H，apk_sha256 填同一台账下被实际安装的应用 APK 摘要，不能填 ZIP 摘要。device 填设备环境别名，evidence 填实际证据索引，finding 填可验证结果，next 填未通过原因对应动作。先记录受测 S，H 产生后核对仅文档或状态变化才绑定；新构建或新安装包另建台账。真机、模拟器、注入诊断、本机包和正式候选分别保留，不能用一张混合表签收。新增案例单列附表，不能删改签发表。

[阶段跟踪](templates/Trace.tsv) 推荐顺序为 select → mask → seal → offer → claim → visible → accept → stage → commit → bind → selectTarget → firstDraw → landed → restore → pageReady，实际异步顺序单独记录。所有标识用当前测试私有别名。记录目标 ID 与实绘 ID、时间和拒因。无现成事件只增最小诊断，测完回到普通入口。[运动表](templates/Motion.tsv) 的 head 为屏幕单位向量，torso 为同躯干点，PTS 为原片时间。优先复用 [08 运动工具](https://github.com/pan277942135/Yujian_Visual_QA/blob/9c33e669d7fc27e7a3da7f9123fc211e0ff40fe0/REALM_SWIM_FIX_08/tools/motion.py)，保持弱证据规则。[轮报模板](templates/Round.md) 可按仓内规则调整。

## 2　确认推送与结果

应用仓推前保留 H，推送后用本次完整 H 查询。每次查询存独立文件，避免覆盖原回执。轮次与 H 来自主仓，不能误用本合同的提交号。

```bash
H="$(git rev-parse HEAD)"
CI="$D/$ROUND-$H-$(date -u +%Y%m%dT%H%M%SZ).json"
python3 -B "$P/tools/ci.py" "$H" > "$CI"
```

ci.py 返回 0 仅表示查到的两条指定 push 工作流均为绿；2 为缺运行、未完成或非成功，需看 JSON；3 为工具、权限或读取异常。查询仅含本次看到的 run_attempt，前次记录必须另存。制品另核 SHA、签名、可用性与安装，失败查看工作流原日志。接口有分页提示时补齐并保留原回执。

```bash
python3 -B "$P/tools/check.py" audit "$D/$ROUND.tsv" "$CI" --extra S01 S02 S03
python3 -B "$P/tools/check.py" audit "$D/$ROUND.tsv" "$CI" --final
```

首条为保存轮示例。--extra 后填实际受影响项并集。--final 检查全部 32 行。结构检查拒绝漏行、重复、混包、错误仓或 H、缺证、失效制品、取消与未跑。它不能检查证据真实性、Signed APK、外部签收、真实像素、设备或新增缺陷，也不会验证全部 09 历史条目。即使返回 0 仍需审查原始资料。11 项离线自测只测试本包工具，不计 Android 测试。

## 3　下载与完整性

目录内 SHA256SUMS 相对于本目录，ZIP 外的 .sha256 校验整包。若沙箱不能读取外部 GitHub，请先用可用连接器或绑定主仓中的授权文件，缺资源只阻塞依赖项。应用仓不需依赖这些脚本即可构建。
