# 渔见 AI｜SHUTTER_MOTION_FIX_06

[开发合同](Contract.md) · [两轮验收](Acceptance.md) · [28 项](Cases.tsv) · [交付、推送与 CI](Delivery.md) · [短指令](START.txt)

下载[同一提交根目录 ZIP](../SHUTTER_MOTION_FIX_06.zip)，解压到应用仓外，以含 Contract.md 的目录为 KIT。也可读取整个本目录。先校验内容，按合同在应用仓落代码，禁止把整个包打入 APK。GitHub 网页只显示 HTML 源码，下载后本地浏览器打开即可离线对照。

| 资源 | 用法 |
|---|---|
| [R1](reference/R1.html) | 浅水、深水与循环呼吸，浅水上方人物照片区已遮去，保留快门区。不可沿用旧碎裂 |
| [R1.1](reference/R1_1.html) | 以主视图看承光、绕环、收芯。与 R1.2 均去除未用的浅水人物图区域 |
| [R1.2](reference/R1_2.html) | 丰盈版、慢放和同步对照。分段冻结，鱼身静帧不规定 02 游动 |
| [图册](reference/Frames.html) · [运动数据](reference/vectors.json) | 31 个关键时刻，101×2 弧长向量与 218 个候选粒子参数 |
| [同提交 R1.2 原速与慢放 MP4](../SHUTTER_MOTION_FIX_06_R1_2.mp4) | 独立视频在仓库根目录，ZIP 内为可运行原型与图册。第 0–4 秒原速、4–8 秒半速、8–16 秒四分之一倍对照 |
| [草鱼](samples/grass.webp) · [鳜鱼](samples/mandarin.webp) | 复用 05.1 已公开样本，输入只供本项验证 |
| Source.tsv、V10.tsv、backgrounds.tsv | B0 定位、文件保护、五套鱼境与三底图校验 |
| ledger.empty.json、frames.tsv、track.tsv、report.tsv、CI.receipt.json | 仓外计轮、逐帧、单次双鱼、两轮 56 行、推后回执模板 |

~~~bash
python3 "$KIT/tools.py" verify
python3 "$KIT/motion.py"
# 按 Delivery.md 初始化后，在 RUN 内填写原始观测副本
python3 "$KIT/motion.py" "$RUN/track.tsv"
python3 "$KIT/tools.py" report "$RUN/report.tsv"
~~~

仅工具和参考数据已在出单环境校验。执行者必须另行验证 Android 生产路径。模板不含预填成功、历史 CI 结论或发布授权。三版演示仅供对照，界面中的人像区遮盖与时间标签不进入产品。
