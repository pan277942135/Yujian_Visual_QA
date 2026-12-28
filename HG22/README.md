# 渔见 AI ｜ 首页与快门 · 鱼鳞流金 R2.2

本目录是 HG22 唯一交付单元。将本目录的全部文件放在产品仓外同一目录，用 Python 3.10+ 执行 python3 restore.py。它验证 SHA256SUMS，安全解包至 kit 并检查清单与 771 个时刻。已解压副本不一致时停止，不覆盖本地编辑。运行 python3 kit/tools/check.py --repo /绝对路径/Android主仓 可查看基线差异。全程不联网、不更改主仓。

- Contract.md 给 Main 开发。Audit.md 给代码复核。CODEX_START.txt 只用于任务启动。
- HG22.zip 内含 kit/reference/Review.html 离线组件校对页、gold.js 冻结原码、两张去背景鱼体样本、双轮廓与星点坐标、时序数据、帧图、测试矩阵和检查器。线上原型有原始照片和快门场景。公开样本通过原轮廓裁剪并换为中性底色，压缩及画布实现可能引入像素差，不能取代原图验收。
- [原型中心冻结版](https://yujian-prototype-lab.pan277942135.chatgpt.site/?rev=2026.12.28-19#/review/home/R3?run=play) 需要原有访问权限。不会向公开仓发布原始人物照、私有页面或站点凭证。
- kit/qa/frames.webp 上排青鱼，下排鳜鱼。五列是停稳后 0、181、278、418、646 ms 的参考渲染，来自冻结算法和去背景样本，不是设备证据。
- 开发完成后可把生产曲线纯函数逐毫秒导出为与 kit/spec/curve.csv 相同列名的 CSV，运行 python3 kit/tools/check.py --trace /path/to/actual.csv。不要把参考表复制进生产代码。
