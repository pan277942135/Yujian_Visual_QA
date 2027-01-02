# 执行工具与实证归档

使用 Git、Python 3.10+ 标准库、ffprobe、GitHub CLI 及原 Android 工具链。工具不写主仓、不代替现行准入。QA 为合同仓本地克隆的绝对路径，KIT 为本目录。签发后固定合同提交，Android 每轮重新取实时 main。不要在原 QA 检出上切换或清掉其他人的修改。

## 取冻结资源

```bash
umask 077
export PYTHONDONTWRITEBYTECODE=1
KIT="$QA/MAIN_CLOSURE_11"
BASE=77a94a69459447a97f162ed7c707fb16458df96f
(cd "$KIT" && sha256sum -c SHA256SUMS) || exit 1
git -C "$QA" cat-file -e "$BASE^{commit}" || git -C "$QA" fetch origin "$BASE"
RUN=$(mktemp -d "$HOME/closure11.XXXXXXXX")
printf '%s\n' "$RUN"
python3 "$KIT/tools/reference.py" "$QA" "$RUN/R3"
python3 "$KIT/tools/check.py" init "$RUN/E"
```

保留 RUN 路径，续接用原目录。init 不覆盖已有数据。轻量包只存文档、校验工具与索引，复用同仓 [HOME_REALM_R3.zip](https://github.com/pan277942135/Yujian_Visual_QA/blob/77a94a69459447a97f162ed7c707fb16458df96f/HOME_REALM_R3.zip) 的 11,063,740 字节原件，包含离线母版和配套帧。reference.py 的第一个参数也可传已下载原包路径。校验 Git blob、HTML SHA256、77 个 JPG 名称与文件头。失败先查取包、对象可用性及完整性，不用网页新版本覆盖。原件未取到时，保留现象与生产复现，禁止给视觉通过。

baseline/References.tsv 列 245 个来源对象。按需 git -C "$QA" show "$BASE:相对路径" 定点导出到私有目录，git hash-object 对照第二列。读取旧 10、10.1、10.2 的合同与历史索引，先取 F1、F2 和所改页母版；CAPTURE_R27 分卷按其 README 和校验清单恢复。frozen/ 下为原文摘存，文件内相对引用以原始 HOME_REALM_R3 目录为准，原文中的旧开发 SHA、推送、授权与验收说明由本合同更新。

## 三栏、PTS 和回执

- 在本地打开解压原件中的 Compare.html 或本包 tools/Compare11.html。后者需手动选取已校验的 frames/ 下全部母版图。另两列各自选同名改前和候选帧，文件名如 S0.png、E0_4800.png。一次载入整组，每次重选替换该列，左右键、叠加滑块、聚焦候选检查首差。保留原始帧和映射表。左右键按场景锚点跳转，不会合成设备未录到的帧。
- 以下示例 T0 是原始视频中事件的实际 PTS 毫秒数，禁止套用假定起点。gap 阈值依采集规格校准，默认 33.4ms 仅作异常标记。退出 2 说明存在缺 PTS、非递增或采集空洞，核原片和硬件呈现时间。不要按固定帧率推算事件。
- H 为主仓推送的完整 40 位 SHA。每轮单独命名，保留中间状态。ci.py 用 gh 只读轮询，0 表示已查到对应两条成功结论，2 为缺少、运行中或未成功，3 为查询异常。另查 artifact、签名、安装和两条 workflow 的 attempt，失败时把日志首错归档。完整回执写 templates/Receipts.tsv 的私有副本。终局选定同一个 H 的最终成功回执复制为 E/ci.json。

```bash
python3 "$KIT/tools/pts.py" "$VIDEO" "$T0" > "$RUN/$CLIP.pts.tsv"
python3 "$KIT/tools/ci.py" "$H" > "$RUN/$H.$(date -u +%Y%m%dT%H%M%SZ).json"
python3 "$KIT/tools/check.py" audit "$RUN/E"
```

## 终局账与反例

1. 每个候选独立目录。E/bind.json 中 head 填最终 H，run、attempt、artifact_id 用 JSON 数字，apk 为从该 QA 制品解压的包、installed_base 为独立回读的 base.apk。cert_verified 仅在签名、包名与双指纹核对后为 true。signature_proof、hardware_proof、home_report、chain_report 及 proof 均填 E 内非空文件的相对路径。脚本核两份包摘要一致，文件签名真伪、证书、机型、素材、可下载性、测试真实性仍需独立核验。
2. results.tsv 中 CL10 46、HOME 38、D51 28、S81 19 各自保留原 ID。KEY 77 个对照条目和 H09 266 个历史交叉引用只作追溯，不重复计数。H09 可指向本轮同条件的实际证据索引，注明对应行、触发条件与差异，无需机械重复跑。历史快照中的事实按原时间保留。每行填当前适用范围 scope、完整原要求 original、H、APK 小写 SHA256、proof 与 reason。证据带原始路径别名、对应 frameId、偏差、设备和断言。改前包只写入 proof，不能放入候选列。
3. 状态 PASS、FAIL、BLOCKED、NOT_RUN，仅 CL10/M01 与 H09/02/T03 用 DEFER 并说明原因。混合项若范围内已通过、原要求仍未过，reason 以 FishPose/、FishBody3D/ 或 Model/ 开头精确写转交断言及责任、已过部分与依据，保留原项未过。仅限确属既定算法边界且不影响本范围者。外部条件缺失不能这样处理。H09 历史关联中仅有算法部分时，核清对本轮的影响、未越界及回归保护，注明该范围，绝不把旧失败改判。
4. audit 只查结构、缺行、证据路径、候选一致性和 CI 回执。失败返回非零，成功只显示 STRUCTURE_ONLY。工作流改名、多重同名运行等情况人工逐条核对并保留原始记录，不篡改 JSON。人工审核三栏首差、实机视频、保护与缺口，并同时满足 Evidence.md 才能签收。检查器不能代替实测或成为停止其他工作的理由。
