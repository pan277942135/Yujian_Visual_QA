# HOME_REALM_R3｜执行入口
冻结原件来自[渔见原型中心](https://yujian-prototype-lab.pan277942135.chatgpt.site/#/review/homewater/R3?run=play)。签发参照见 data/baseline.json，实际起点永远是执行时 pan277942135/Yujian_App_Aistudio 最新 origin/main。

1. 从指令指定的 pan277942135/Yujian_Visual_QA 提交取根目录的 HOME_REALM_R3.zip 及 HOME_REALM_R3.zip.sha256，运行 sha256sum -c HOME_REALM_R3.zip.sha256，解压到产品工作区外。仓库中的同名子目录提供合同预览和原件，完整工具与帧数据以 ZIP 为准。先在包内执行 python3 tools/audit.py，核验冻结母版。
2. 通读 Contract.md、Motion.md、Acceptance.md、Cases.tsv、Legacy.tsv。先核实产品仓 remotes 及 main，fetch 后执行 python3 tools/audit.py --repo /产品仓绝对路径。依据主仓最新权威状态、真实源码和生产入口接续。禁止按签发 SHA 回滚。
3. 本机打开 reference/Yujian_Home_R3.html，依次体验单鱼、共游、点伴鱼、翻原照、点水和新鱼入境。Compare.html 可离线载入同名改前和候选截图，与冻结图并排和叠加。资源和数据用法见 Acceptance.md。Run.tsv 复制到私有证据目录后填写，默认尚未执行。
4. 落实 Android 代码、定向基础测试、普通入口实时对比与首差修复。先修单鱼开销，再测 3/5 鱼。单独披露 R21 历史 4 失败和 16 阻塞的最新状态。符合仓库硬门禁即直接 Push Main，视觉未过也如实提交；CI 后台运行，报远端 SHA、CI 链接和未闭环原因，不等 CI。

### 必跑接点
按实际模块名和构建变体确认 Gradle 任务。优先 HomeRealmMotionTest、HomeRealmTest、新增 R3 运动/身份/去重/接管测试、受影响模块编译和 debug 增量构建；设备就绪后接 SavedHomeArrivalTest 和生产普通入口实测。严禁把测试注入、调试 UI 或母版数值作为实机通过凭证。

### 包内索引
- Source.tsv 记录签发时 55 个接点文件及 Git 对象，供动态复核。
- reference/ 保留自包含 HTML；data/media.tsv 及 rig.json 提供 27 份素材校验与原始锚点；无需从网络二次取图。
- frames/ 及 data/frames.* 包含 77 个受控画面；data/contacts.json 是五个样片的四触水；data/poses.tsv 包含 17,495 个姿态样本。
- Cases.tsv 为 18 项新增，Legacy.tsv 为 20 项继承。SHA256SUMS 遍历本目录全部交付文件（自身除外）。
