# 交接基线与反证归属

截至 2027-01-02 的 [Android main](https://github.com/pan277942135/Yujian_App_Aistudio/commit/a2fdcea86b221b8e0cde4341595caca3c98e7027) 为 a2fdcea86b221b8e0cde4341595caca3c98e7027。上游合同固定为 [77a94a6](https://github.com/pan277942135/Yujian_Visual_QA/tree/77a94a69459447a97f162ed7c707fb16458df96f)。Source.tsv 的 48 处为定位索引，非全部可改文件；先按 git diff 和调用关系复核。References.tsv 固定已有资源的 Git blob 与字节数。两份原仓报告为本地/推前口径，见 R040.md、R041.md，签名包补测摘要来自用户提供的执行回执，须读取执行环境原台账。

|轮次|主仓状态提交|Android CI|控制面|边界|
|---|---|---|---|---|
|R040|6290679f51533633f8e216c597bb459d519c1bce|[53221167025](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/53221167025) 成功|[53221167018](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/53221167018) 成功|本地报告推前 1/0/12/33；回执联合 46 项中 3 通过、6 失败、37 缺证或阻塞，不能推算未给出的逐项终态|
|R041|a2fdcea86b221b8e0cde4341595caca3c98e7027|[53223490106](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/53223490106) 成功|[53223490071](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/53223490071) 成功|仅定向 IME 修复，未获 CMS-AL20 签收，禁止套用 R040 的 46 项结果|

R041 [QA](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/53223490106/artifacts/18436711208) 和 [回执中的 debug](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/53223490106/artifacts/18436606514) 在 .github/workflows/android.yml 707–720 行均从 app-debug.apk 复制并执行 location07.py aliases。ZIP 摘要不同不代表 APK 不同；不得猜测 APK 摘要。执行端使用同 run 同 attempt 的实际字节核对。R041 本地 d286… 是开发包，不能代签。

- 回执证实的子结果包括七次保存记录唯一、旧记录保持、六份鱼境强停后恢复、18/1.6 回读、快速返回等。明确遗留有反向横漂与背景跳变、B 长名遮挡、大致定位重入超时、详情冷开过渡层首绘中位 188ms。188/70ms 为 R040 补证的冷/热过渡首绘，详情首绘另为 1859/1515ms，均不当作 R041 真机值。R041 新增 18/0.6 跨面验证，V01、X12、C03 仍 BLOCKED。两轮定向预算触顶，按 Decision.md 接续。
- [R031 首页](https://github.com/pan277942135/Yujian_App_Aistudio/blob/main/harness/reports/MAIN_CLOSURE_09/HomeR3-reg.tsv) 38 项为 1/2/30/5；R317、G03 失败。[R034](https://github.com/pan277942135/Yujian_App_Aistudio/blob/main/harness/reports/MAIN_CLOSURE_09/R034.md) 软件环境 1/3/5 尾绘制 P95 为 30.5/34.8/38.0ms，录屏 P95 为 129/126.2/129.5ms。R039 选择器压栏未再现，V02/X11/X13 仍未签收。不得重复宣称 38 项都失败或均通过。
- 先取私有原报告、46 行逐项账和时间戳，核同版本。无法取到注明原证据缺失，以新候选实测补足，不覆盖历史。参考资料出现路径为历史来源，不是本仓新增公开材料。
