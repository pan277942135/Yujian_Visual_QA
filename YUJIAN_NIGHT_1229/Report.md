# 每轮进展与最终交接模板

复制到独立运行目录填写，不修改本模板。第一行写实际结论、已用轮次、最重要的未关闭问题及接下来执行的动作。每个结论可由链接追溯。空值明确未取得及原因。

## 本轮决策

|字段|填写要求|
|---|---|
|范围|run、任务、轮号/上限、累计已用/剩余、历史继承、起止时刻、耗时、计划摘要|
|候选|基线、已测源码与产品树、主包/测试包哈希、安装回读、设备与配置摘要|
|处置|首败与根因、采用及排除的方案、修改文件与符号、反例、影响面、软件检查与真实结果|
|提交|分支、代码 SHA、状态 SHA、远端回读、精确 CI 运行链接及状态、未推原因。下一候选与已测包分别填|
|验收|计划、实跑、通过、失败、阻塞、未执行、覆盖率，主流程/视觉/性能/真机分列。补充实际耗时与最差场景|
|问题|期初、首次新增、复发、持续、已复验关闭、期末 P0/P1/P2/P3 及编号。注明仅修复待验的 ID|
|下一步|检查器输出、继续或停测依据、下一动作、真实外部依赖、私有断点代号、下次预估|

### 附表最少字段

~~~text
cases.csv
task,round,case_id,subcase,entry,profile,source_sha,apk_sha256,expected,actual,status,reason,issue_ids,evidence_ref
issues.csv
stable_id,legacy_ids,priority,first_seen,steps,expected,actual,case_ids,first_bad_frame_or_event,location,cause,analysis,attempts,fix_sha,verify_sha,verify_evidence,status,dependency
timing.csv
task,round,case_id,attempt,entry,device_alias,stage,clock,start_ms,end_ms,duration_ms,from_click_ms,valid,missing_reason
evidence-index.csv
evidence_ref,case_id,kind,scope,source_sha,apk_sha256,artifact_alias,sha256,pts_or_event,redaction,review
~~~

- 计划数 = PASS + FAIL + BLOCKED + NOT_RUN。实跑 = PASS + FAIL。覆盖率 = 实跑 / 计划。零分母写不适用。用例、样本、断言、执行尝试与唯一问题分别统计。
- 期末开放 = 期初开放 + 新增 + 复发 − 本轮已验证关闭，按唯一 ID 集合核算。修复未验仍开放。旧项被阻塞仍保留。已验证但随后被改动影响的项目重新挂待验。
- QUICK.md 在 T2 每轮第 20 分钟列六项实测、首败和缺口。LATEST.md 按顺序列 M0–M5、T1–T4 每轮产品提交、报告永久链接、CI、最终候选和剩余额度。不要把自身尚未生成的提交当本次链接。
- FINAL.md 先写清零是否成立、主鱼五条达成数、16 格保存、账号隔离、三页还原、首次体验、华为真机状态及最差性能，再附逐轮趋势和每阶段时长。列出所有未解决问题，按优先级写复现、证据、已做修复、阻塞与恢复条件。提供最新 main、最近实测包、最近成功 CI 的各自链接与差异。最终仅对证据覆盖的范围签字。
