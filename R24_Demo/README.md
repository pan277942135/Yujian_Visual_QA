# 渔见 AI｜冻结 R24 HTML Demo（原始字节无损分块）

原文件：`Yujian_V24_Visual_Demo_R24.html`  
大小：29,530,024 bytes  
SHA-256：`434f3b7c102d56703b9f62b3fc2b0e7ddc2006ef22e7a87f3e892b9fd8f7a524`

上传通道单请求有 16 MiB 限制，因此完整原始 HTML 以三个连续字节分段提交。三个片段按 01、02、03 顺序拼接即可无损恢复，未修改 HTML 代码、资源及动效。不要单独打开片段。

**有当前目录全部文件时：**

```bash
python3 restore_r24.py
```

**只有恢复脚本时：** 用本次 GitHub 提交的完整 40 位 SHA 调用 `python3 restore_r24.py --ref <exact-commit-sha>`，脚本自动从固定提交下载清单和三个片段并逐项校验，再输出完整 HTML。若输出已存在且不同，将拒绝覆盖。

出现 `RESTORE_OK` 且 SHA-256 与上述值一致后，使用可运行本地 HTML 的浏览器打开恢复文件。此 Demo 内联图像资源，无需额外下载外部图片；静态核验不等于 AI Studio 浏览器运行验证。禁止使用片段或旧版 Demo 假充视觉参考。
