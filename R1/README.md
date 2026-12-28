# 渔见 AI · QA R1 开发交接

先读 [开发指令](START.md) 和 [失败定位](RC2.md)。针对 Android 主仓 main，2026-12-28。仅含交接材料和候选补丁。独立 QA 需等精确 Main CI 交包。

- R1_Main_RC2.zip 含执行合同、28 文件补丁、哈希、26 项计划、复测和交接模板。
- R1_Media.zip.01 至 .11 为同一个证据压缩包的连续字节，按编号合并。包含 7 段 R1 视频、2 段原型视频、关键帧、原型图、实测截图及输入。
- DOWNLOAD.sha256 校验下载文件，SHA256SUMS 校验解压后的全套文件。

正常使用上级目录的 r1.sh 启动。若需离线检查，在此目录执行以下命令。校验成功后在输出目录阅读 START.md，勿将材料写入应用仓库。

```bash
set -e
sha256sum -c DOWNLOAD.sha256
out=$(mktemp -d)
cat R1_Media.zip.?? > "$out/media.zip"
python3 -m zipfile -e R1_Main_RC2.zip "$out/kit"
python3 -m zipfile -e "$out/media.zip" "$out/kit"
(cd "$out/kit" && sha256sum -c SHA256SUMS)
printf '%s\n' "$out/kit"
```
