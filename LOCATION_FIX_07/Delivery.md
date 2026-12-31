# 一次启动、双轮记录、Push main 与同包验收

## 1　启动与准入

只读从 pan277942135/Yujian_Visual_QA 获取同一提交 Q 的目录或根目录 ZIP，核包后保留在应用仓外。设备日志、回执、截图、测试账号和原始证据放在私有 RUN。使用主仓当前 AGENTS.md、CONTROL_PLANE_REGISTRY.yaml、登记的六层权威、harness/FAST_DEVELOPMENT.md、tools/visual_dev 的 README 和 START，检查状态、远端及工作区。仅首次创建 RUN，恢复时使用原 RUN 和封账信息。KIT 是含 Contract.md 的绝对路径。

~~~bash
export APP="$(git rev-parse --show-toplevel)"
git remote get-url origin
git status --short --branch
git fetch origin main
git rev-parse HEAD origin/main
export B="$(git rev-parse origin/main)"
# 核实应用仓 main，安全快进，保护其他任务。以下只在首次启动初始化
umask 077
export RUN="$(mktemp -d)"
python3 scripts/validate_control_plane_admission.py
python3 "$KIT/tools.py" verify
python3 "$KIT/tools.py" protect "$APP" "$B"
cp -n "$KIT/ledger.empty.json" "$RUN/ledger.json"
cp -n "$KIT/report.tsv" "$RUN/report.tsv"
cp -n "$KIT/CI.receipt.json" "$RUN/CI.receipt.json"
python3 scripts/check_functional_rounds.py "$RUN/ledger.json"
~~~

D 级，3 个目标、28 项、两轮。空模板经 B0 的原版 checker 与状态机核过，plan_sha256 为 c69ed960b4b8335e1eed8d0bdb721bfb40fa1ece34e17e841df558d52d7ee080。按 JSON 决策，RUN_SCOPE 不据退出码误判。模板未预填历史失败次数，因为 R31 公开表只说明共三轮，没有逐个症状原始次数。优先读取历史私有台账，保存真实问题 ID 与首证，按 B 的准入规则同步未耗尽的 prior_attempts 和 issues 并重新冻结摘要。原 R31 已停，不恢复其第四轮，不改原报告，不以换名重置计数。若既有硬门禁仍阻断某项，保留原判、已试方案、下一假设与恢复依据；继续本次授权的独立项。不能绕过准入、修改校验器或编造许可。

## 2　锁候选与写报告

- B 取证后实改生产 Kotlin、地图 CI 接线与最小测试。逐轮固定相对 B 的文件清单、含新增项的二进制差异、source_sha、patch_sha256、apk_sha256、设备、入口、run_ref、real_entry_ref、画面、帧时钟、实际命令与输出。未提交代码用真实 B 加补丁摘要表示，不虚构 SHA。可用 git diff --cached --binary "$B" -- 加精确暂存清单，排除迟写的报告与状态。每次冻结只含本项。
- R1 准确填写 report.tsv 前 28 行和主仓 ledger。FAIL 用稳定 issue，写首次失败、场景、前因、期望与实际、定位、优先级、首证和假设。只有可归因且允许的实测失败才针对性改一次；R2 同样 28 行逐项回归，登记 change、diagnosis、hypothesis、fix_evidence。全通过或仅缺证不做凑数修改，按现有脚本保留同候选复核，R2 独立观察写表，不伪造第二个 APK、重置次数或追加第三轮。PENDING_EVIDENCE 留同候选，JOINT_DIAGNOSIS 遵守其明确停止范围。不能跑的项目标具体原因。
- K01–K06 先判实际候选构建与设备能力。若编译或配置检查失败且根本没有 APK，单独列工程 FAIL 和首错，未能安装的设备用例填 BLOCKED 或 NOT_RUN，绝不伪填包摘要。缺签名、密钥、外部权限、网络或真机不得标通过。推前无 CI 发布物，报告中真实写待核验。推后再执行同 H 原包核实，结果放独立回执，不改写推前的两轮观察。禁止先填成功或以旧 APK 顶替。
- 在应用仓 harness/reports/LOCATION_FIX_07/REPORT.md 与逐项脱敏 TSV 中写结论。至少包含 Q/B、双轮源码与包指纹、变体、14 项历史对照、28 行 R1/R2 及状态迁移、保留功能、故障首因、修复差异、未测原因、截图编号、安全区误差、风险、回退范围与 CI 待核状态。不得提交真实位置、个人照片、日志、私有证书、签名文件、Key、APK 或整个资源包。功能、视觉、性能、数据、真机、工程构建独立列出。
- 保护清单 Source.tsv 共 111 个路径，B0 已知文件加 05.1 更新。tools.py protect 对比 B；FOCUS/BIND/TEST/BUILD 的实际 diff 与新文件须人工复查。若 B0 后已有改名、资源替换，记录差异后按最新真实 B 的授权资产比对，不回填旧文件，不把检查报错误写为通过。拆分包、资源压缩导致摘要变化要给实际证据。增量变更不得覆盖其他任务或取消其 CI。

~~~bash
git diff --check
git diff --cached --check
python3 "$KIT/tools.py" protect "$APP" "$B"
python3 "$KIT/tools.py" assets "$APK"
python3 "$KIT/tools.py" report "$RUN/report.tsv"
python3 scripts/check_functional_rounds.py "$RUN/ledger.json"
~~~

## 3　成败均直接推送

把本项代码、测试、workflow、脱敏逐项成功失败报告一并提交为 S。按当前应用仓规在必要时另外做状态检查点 H，引用真实 S，避免自引用；不需要检查点则 H=S。运行最终准入，推前重查 origin/main，保持基线祖先和已有提交，若已前进安全纳入，不强推，不覆盖其他改动，重算受影响差异并标明未验证部分。**无论自测或回归通过与否，均普通 Push main**，不建开发分支、不发 PR、不等产品签收、不发布。不得触碰授权和安全边界。若真实远端拒绝、权限或不可安全合并的冲突，保全提交与首错，明确说明未推部分。

~~~bash
export H="$(git rev-parse HEAD)"
export REPO=pan277942135/Yujian_App_Aistudio
git push origin HEAD:refs/heads/main
git ls-remote origin refs/heads/main
gh api --method GET "repos/$REPO/actions/workflows/android.yml/runs" -f branch=main -f event=push -f head_sha="$H" -f per_page=30 > "$RUN/android.json"
python3 "$KIT/tools.py" ci "$H" "$RUN/android.json"
~~~

查 push 退出状态、远端 H（如有并发证明 H 在 main 上），只接受同仓、push、main、精确 H、.github/workflows/android.yml、Android CI。3=暂未匹配，间隔 15/30/60s 查索引和 path filters；4=排队或进行中，报告 Run ID 后继续监控；0=成功；5=其他终态；2=输入错误。不能把 control-plane-admission、QA 合同仓或其他 SHA 当成应用 CI。无 gh 时用 GitHub 连接器同条件核验。

~~~bash
gh run watch "$ID" --repo "$REPO" --interval 45 --exit-status
gh api "repos/$REPO/actions/runs/$ID" > "$RUN/terminal.json"
gh api "repos/$REPO/actions/runs/$ID/jobs?filter=latest&per_page=100" > "$RUN/jobs.json"
gh api "repos/$REPO/actions/runs/$ID/artifacts?per_page=100" > "$RUN/artifacts.json"
gh run download "$ID" --repo "$REPO" --name "$EXACT_ARTIFACT" --dir "$RUN/download"
~~~

ID 和 EXACT_ARTIFACT 取对应 run 实值。即使 watch 非零也抓取终态与首败 job、step、脱敏原因。索引仍无匹配要检查实际提交范围、事件、过滤及权限，记 UNCONFIRMED 与时间；不得用空提交反复触发。已触发则跟至终态，权限或服务持续阻塞写真实状态。重跑必须对应最新 attempt 的同一产物。

## 4　CI 后独立回执

核制品归属、过期状态、attempt、归档与 APK 两种摘要。以 Build.md 在专用设备验原 APK，核已安装 base.apk 的摘要或同等可证据化的安装链；不能证明同包时写未验证。保存 $RUN/CI.receipt.json，包括 RUN、首败、制品地址、安装记录和六项实机结论。执行 python3 "$KIT/evidence.py" "$H" "$RUN/CI.receipt.json" "$APK" 仅作同包与回执完整性检查，非零须保留真实失败或缺证。不要为回填终态制造循环 push。

最终回复按顺序给出 S/H、远端核验、应用报告、R1/R2 计数与状态变化、定位/地图/权限/单层面板、历史 L05/L07/L14、01–06 及 05.1、Run ID/URL/终态、APK 名称下载地址和摘要、实机与缺证。把独立回执交用户，失败明确到环节，禁止“已提交等同可用”。
