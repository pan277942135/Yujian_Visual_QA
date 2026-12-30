# 渔见｜视觉专项统一入口

复制以下指令到已有授权的 Android Main Codex 会话，沿用当前任务、原云机和已批准范围。

> 按最新 Android Main 的 AGENTS.md、控制面、《高效开发与精准验收规范 V1.0》和 tools/visual_dev/START.md 接续当前任务。聚焦 1–3 项可见差距，复用健康常驻模拟器和生产组件，先交同样本三栏与首个偏差，再用隔离热调或增量编译改进，回到普通入口复核。保留原停测与计轮，分报画质、耗时、未验项和真机状态，不自动扩测或发布。

## 版本和使用边界

- 运行时读取 [Main 指令](https://github.com/pan277942135/Yujian_App_Aistudio/blob/main/tools/visual_dev/START.md)、[工具说明](https://github.com/pan277942135/Yujian_App_Aistudio/blob/main/tools/visual_dev/README.md) 和 [规范](https://github.com/pan277942135/Yujian_App_Aistudio/blob/main/harness/FAST_DEVELOPMENT.md)。工具代码只在 Android Main 维护。此入口不自行授权新任务、写入产品仓或改变发布状态。
- 初始[工具提交](https://github.com/pan277942135/Yujian_App_Aistudio/commit/0b652e55e8071fc0b58110c1327081be97ca7049)与[状态检查点](https://github.com/pan277942135/Yujian_App_Aistudio/commit/3ecc2b1a57cf52501547a0be4812828dd65e87d3)用于追溯。操作时核对实际 SHA。旧工作区仅可在原授权范围内引用，不能跨版本移植产品状态。
- [原 R1 打样](../HOME_GLASS_PILOT_R1/Contract.md)的历史证据按原口径保留。新适配器须先校准。默认不新增云机、不重开旧回归、不逐次重装或全测。原照、设备日志、私有适配器和原始计时留在私有目录。
