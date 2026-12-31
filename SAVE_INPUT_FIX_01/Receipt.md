# 成败记录和 CI 回执

## 产品仓提交前写入

以下为脱敏摘要模板，按产品仓现有任务记录结构填写。完整日志与证据留私有工作区。不得用占位符或伪造运行填充实际账本。

- SAVE_INPUT_FIX_01 · 第 1/1 轮 · 实际基线、受测源码 S、受测补丁摘要（如适用）、设备、输入法和 APK 摘要
- 已修改的文件、对应的 I01 / S01 / L01、首个偏差、已确认原因与剩余假设
- A 目标测试执行数及首错，B 同行 y 差与安全区实测，D01–D09 逐项写预期、实测、状态、证据编号及失败或阻塞原因
- D 合计 PASS __ / FAIL __ / BLOCKED __ / NOT_RUN __，四者合计 9。未修项列具体影响、可复现动作和下一步。华为真机状态另记
- 两个按钮各自的请求和记录增量，数值与照片重读。详情取消编辑、旧表单、手记和相邻模块的回归结论
- 提交前 CI 写“尚未推送，回执见交付消息”。不把私有照片、位置、口令、原始设备日志或用户身份上传

## 推送后只读核对

H 使用本轮实际 push 顶端的完整 40 位提交号，KIT 是合同仓外绝对目录。RUN 为当前私有证据目录。在授权的产品 Git 工作区中运行。若没有 gh，使用 GitHub 连接器查询同一仓库、工作流、push、main 和 head_sha，逐项核对。

```bash
git fetch origin main
git merge-base --is-ancestor "$H" origin/main
git rev-parse origin/main
gh api --method GET repos/pan277942135/Yujian_App_Aistudio/actions/workflows/android.yml/runs \
  -f branch=main -f event=push -f head_sha="$H" -f per_page=30 > "$RUN/ci-runs.json" &&
python3 "$KIT/check.py" "$H" "$RUN/ci-runs.json"
```

退出码 0 表示查到匹配运行，仍须读取 status 和 conclusion。没有匹配时返回 3。工具只读取本地 API 响应，不能证明响应来源、代码差异或测试通过。必要时按工作流路径和 API 网页互证。

## 发给用户的简报

1. 本轮修改及是否达标，三个结果逐项说明。
2. 一轮测试的通过、失败、阻塞、未测数量，残留首因与影响，详情等相邻项是否受损。
3. 实测 S、推送 H、远端 main、提交链接与记录路径。若三者不同解释差异。
4. Android CI 的 Run ID、URL、head_sha、event、status、conclusion、查询时间。排队写“已触发，排队中”，运行中写“已触发，运行中”，完成写实际结论。若失败，附首个失败作业和可见首错。未推或未匹配独立标明。
5. 到此结束，不延伸到鱼体、取景、水面或其他专项。
