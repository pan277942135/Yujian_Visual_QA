# 一次取材，重复使用

需要有原始 QA Git 对象的克隆、Android 主仓、Python 3.10+、git、ffmpeg/ffprobe、gh 和现有 Android 工具链。ZIP 是轻量增量包；原 R3 大文件及用户已授权的 F1/F2 沿用同仓固定对象，不复制上传。私有目录用全新路径，恢复时复用已核验的路径。以下在 bash 中把 QA 指到合同仓**绝对路径**，KIT 指向本次固定提交的目录或已解压包。先记录真实合同 SHA。若用既有克隆，在仓外 git archive 指定提交提取合同，不覆盖工作区。

```bash
set -eu
umask 077
export PYTHONDONTWRITEBYTECODE=1
: "${QA:?QA clone required}"
KIT="${KIT:-$QA/MAIN_CLOSURE_12}"
(cd "$KIT" && sha256sum -c SHA256SUMS)
for ref in 33a25dd9ec377a3a77235ac54debe39d0c8c9e1d 77a94a69459447a97f162ed7c707fb16458df96f; do
  git -C "$QA" cat-file -e "$ref^{commit}" || git -C "$QA" fetch origin "$ref"
done
RUN=$(mktemp -d "$HOME/mc12.XXXXXXXX")
printf '%s\n' "$RUN"
python3 "$KIT/tools/prep.py" "$QA" "$RUN"
MC="$RUN/MC11"
```

prep.py 校验并还原 MC11 清单、矩阵、Compare11.html、ci.py、原始检查器和模板；F/mandarin.webp、F/grass.webp 核字节数及 Git blob；用固定 reference.py 验证 HOME_REALM_R3.zip（11063740 字节）、HTML SHA256 与77张帧图，输出 R3/。若 Git 大对象读取失败，取[冻结原始 ZIP](https://github.com/pan277942135/Yujian_Visual_QA/blob/77a94a69459447a97f162ed7c707fb16458df96f/HOME_REALM_R3.zip)，运行 python3 "$RUN/MC11/tools/reference.py" "$ORIGINAL_ZIP" "$RUN/R3-retry" 验证后使用。单独的 HTML 不能证明 77 张原帧齐备。禁止以网盘同名文件替换。按需以同一方式取 03/04/05.1/06/07 的母版。没有取到某资源先保全错误、继续独立工作，不能宣称对应视觉通过。

## 真实视频与三栏工具

本包包含 M、G 两段手机录屏的 SHA256、20 区间、起止包围帧和区间最大采集间隔，索引从0起。仅当私有原件在当前环境可读才跑第一条，缺原片用表定位后补普通入口录制，不从公开仓求原片。工具输出与真实 frameId、单调时钟分列。原视频有可变帧间隔，禁止按59/60fps整除倒推。样片不是视频逐像素同源证明。

```bash
python3 "$KIT/tools/pts12.py" "$VIDEOS" "$RUN/phone" > "$RUN/windows.tsv"
# 复制空模板，在仓外填写同一事件三列实际 PTS（秒）
cp "$KIT/matrix/Events.tsv" "$RUN/events.tsv"
# 填好后按一个短片段一组导出
python3 "$KIT/tools/trio.py" "$REF_MOVIE" "$BEFORE" "$AFTER" "$RUN/events.tsv" "$RUN/trio_01"
```

- 左冻结稿、中本批改前、右本批候选。普通生产入口必须同设备、视口、字号、主题、刷新率、内容、方向、场景、手势和状态。冻结 Demo 用其原有样例并注明和实拍差异。不同输入只作分层和事件语义比对。禁止局部挪位、合成补帧、重采样时间或复用一个帧号冒充两锚点。
- 动态母版可用时 trio.py 生成三栏 review.html、原尺寸 PNG、源摘要和 index.tsv，拒绝越界及同一视频锚点重用。每点检查实际 PTS 偏差、缺口及首差前后连续帧，首差之外核原速全段；不要用 nearest 掩盖缺帧。静态 R3 母版直接打开 MC11/tools/Compare11.html，按 frozen/frames.tsv 选同名 JPG/PNG 三组。保留每个动作前后原速片和逐帧 PTS，在 MC11/templates/Frames.tsv 追加帧号、身份、裁剪、曝光、遮挡、首差及原因。禁止用静帧推出时序。真实组件热调后撤销覆盖，回普通入口验收。
- matrix/Trace.tsv 是私有分层字段建议，选择已有真实回执填，缺字段标 unavailable。原始日志和手机画面不入仓，身份只用本轮随机别名。

## 每批触发后的只读后台快照

```bash
H=$(git rev-parse HEAD)  # 在 Android 主仓确认该 H 已推到 main
bash "$KIT/tools/ci_once.sh" "$MC" "$RUN/ci" "$H"
```

仅发起一次后台只读查询，不持有设备锁，不等待完成。返回查询目录，result 存在才读 receipt。退出码 0 代表查询到两流程成功，2 代表待核或不成功，3 代表查询异常，其余查 worker.log。后台进程中断则下一个工作节点重新取样。鉴别缺失、权限、排队、取消和失败，按同一 H 保存各次结果。不得将缺失写成通过，禁止看守式轮询。

## 最终 E

```bash
E="$RUN/E-$H"
python3 "$KIT/tools/evidence.py" init "$MC" "$E"
python3 "$KIT/tools/evidence.py" progress "$MC" "$E"
# 完成实测并填表后
python3 "$KIT/tools/evidence.py" audit "$MC" "$E"
```

首次 init 建旧结果表、bind.json 和21条 cross.tsv。每个 H 开独立目录，续跑不重复初始化。按原 MC11/Tools.md 填原表；ci.json 只复制最终相同 H 的两条成功完整回执。bind.json 填 H、run、attempt、artifact_id、签名验真、APK/安装回拉等证据文件。所有 proof 用 E 内相对路径，禁止链接逃逸。cross.tsv 的 profile 为隔离空间别名，A1、A2、A3 三个不同；run 为会话别名，first_diff 填首错帧或明确的无差判据；非通过写实际原因和下一步。audit 先查新表再调用原检查器。0 仅代表结构符合，不验眼见质量、手感、真值和授权。计轮始终用 Android 官方脚本。

签发侧已用用户两段私有原片实际跑 pts12，F1/F2 的固定 blob 及 MC11 清单做过核对。动态三栏用短合成测试信号检查导出，不是产品验收。大包用执行端 Git 取材，未在本轮签发端运行 Android 产品、签名联验或新机实拍。
