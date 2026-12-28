# 渔见 AI｜鱼获管理与鱼鉴冻结方案增量补齐 R1

[执行合同](Contract.md) · [逐项对照及 Android 源码链接](Audit.md) · [入口指令](CODEX_START.txt)

从同一个 GitHub 提交获取完整 AG_R1 文件夹，含 parts 中 001–008 全部分片。在产品仓外独立临时副本内用 Python 3.8+ 运行 `python3 restore.py`，只依赖标准库。脚本先验证本目录清单和分片，再验证整包、ZIP CRC、内外合同一致及包内校验清单，生成 AG_R1.zip 和 kit/。如目录已有不同内容会停止，不覆盖。无需另取历史大包。用完保留原 GitHub 版本即可，勿提交解压目录到 Android。

- 整包 60,013,280 字节，SHA-256 为 `73699cc39bd4c5a887831d6f21d5d45977dc89b8f8f4140abcd4c317b0b3ccde`。
- kit/index.html 为离线索引。reference 内含五个冻结模块、14 张原稿及对应预览、3 份 HTML 与 74 张关键帧。spec 内是五份固定历史资源的相关规范节选，仅用于对照。
- kit/matrix.csv 和 source.json 支持增量复查。运行 `python3 kit/check.py --repo <Android源码根目录>`，以 UTF-8、统一换行、移除末尾换行后的 SHA-256 辅助定位基线差异。脚本不修改主仓。
- kit/tests.csv 含 14 组 BASIC 与 7 组 QA_ONLY。仅执行前者。后者留给独立 QA，后续绑定实际 APK 与 SHA，在 390dp 参考宽、窄屏与大字、标准字体 HUAWEI CMS-AL20 等条件对照。保留同源原图、实际截图、差异图、原速录屏、事件时间戳和帧率。排除系统栏、真实照片与样例差异，分别看位置、尺寸、层级、透明度、首绘、动作中断及返回身份。未实测保持 NOT_RUN。
- 本次仅交付开发资料。静态审计不签设备还原度，校验脚本不运行 Android 测试。
