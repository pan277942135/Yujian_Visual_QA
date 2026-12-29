# 复现证据与 Android 排查起点

## 版本定位

[Android Main 9dd0169](https://github.com/pan277942135/Yujian_App_Aistudio/tree/9dd0169969f6e241b91d06e1b032386e5bb7339e) 的树为 b2067a34a8b730e91b575fd0e0b68c824879c37e。对照 [CI 52425823187](https://github.com/pan277942135/Yujian_App_Aistudio/actions/runs/52425823187) 所用 3550a874，共前移 5 个提交、126 个文件，涉及 R27。该段未见首页 aquaglass 或 FishPhotoCropPlanner 直接变动。共享导航、识别输出与图片准备时序仍可能影响结果。随后 [DETAIL_FIX_01 产品提交 2a843f1](https://github.com/pan277942135/Yujian_App_Aistudio/commit/2a843f108c90af071d5a657e3d2d656c1a87dbc6) 与 [状态检查点 aa68466](https://github.com/pan277942135/Yujian_App_Aistudio/commit/aa6846639b579649f6df993ec08ff2c23a6b8a53) 已进入 Main，最新审计树为 a46212f954b0bae7f4f7c146b8222f6984e6cc70。增量共 22 个文件，变更限于 recorddetail、对应测试、报告和两份状态文件，前述首页排查位置仍适用。已更新 source_blobs.json 与 fixtures.json 到该检查点。

[详情收尾记录](https://github.com/pan277942135/Yujian_App_Aistudio/blob/aa6846639b579649f6df993ec08ff2c23a6b8a53/docs/reports/DETAIL_FIX_01/REPORT.md) 中 DETAIL-07、VIS-01、EDIT-01、IME-02、NOTE-01、NOTE-02、SAFE-01、MOTION-01 保留失败或阻塞状态。最后一轮 REG-01 的抽查通过不能关闭 HD02 或 HD01，必须重跑指定追加与嵌套返回。详情新增 FlowR2VisualAnchor 记录详情内部偏移，不能用作首页浏览锚点。保留 FishRecordDetailScreen 的归属、记录和图像版本核验。首页 R03 只判跨页链路及相对前单新增回归，不借本单补做详情第四轮。

[上一轮 HOME-D1 原始报告](https://github.com/pan277942135/Yujian_QA_Evidence/blob/9b5458f590af739133c1c5732f030359d66a3ea2/QA_HOME_DATA_01/HOME-D1-20261229T041608Z-b868/REPORT.md) 与 history/ 内文字材料对应。两台独立模拟器通过普通 App 游客真实保存 9+2 条，30 组中通过 7、失败 7、部分 16。以下时间点均为旧包证据。需要完整录屏时读取 history/INDEX.json 的 evidence，验证 348417223 字节与 SHA-256 `7973aa6eb2d6e87249e1e9c94e42afbf68316342732fb7b978d1da21696c37f4` 后私有解压。下载受限仍用同包报告、索引和缩略样本推进。历史报告里的 movies、images 和 frames 路径相对旧 ZIP 根目录。

## 找到第一帧异常

| 项目 | 旧证据 | 接续时优先回答 |
|---|---|---|
| HF01 · HD02 | 两设备从一条到两条均失败。主机追加 3/8。movies/saveB.mp4 9.138 新 B、9.322 第 113 帧空色和旧时间、9.572 A。lowSave.mp4 22.449–23.240。addH 77.018→77.288、addI 78.601→78.830 都回 G | 新卡仍在列表。先找哪次写入改变选中 ID 或物理页，再查真实目标是否已绘制。不要按丢库修 |
| HF02 · HD01 | 3/3。returns.mp4 4.345–10.147、17.273–22.771。free.mp4 22.174–33.554。D、A 和绕过详情的 B 最终都回 C。直接进 D 详情是对照 | 列表返回时实际消失的是出发 ID、窗口，还是只丢失 Pager 状态 |
| HF03 · HD03 | API 30 单卡 3/3。lowSecond.mp4 14–23、32–44。位移 425、438、417 px，时长 350、405、535 ms。两卡为阴性对照 | 抬手前是否已有一方记录 slop、消费拖动或失去手势。必须补测 API 36 的单卡 |
| HF04 · OBS1 | B/C 横照头尾受截，已按产品决定保留 | 仅比同输入同几何下新旧策略及成图可视范围 |
| HF05 · OBS2 | restart.mp4 25.315–25.849 文字和空窗，26.744 已见照片。保存落地另有单帧空窗 | 分清未读到记录、记录已有但未解码、可用预览被阻断，以及接管时丢失图层 |
| HF06/07 | v2.mp4 20.509–21.636、light.mp4 3.571、release149.png。C 有峰值信号，60/60 有存档轮廓，逐事件资格分母未知，部分间隔 171–350 ms | 分别查准备、绘制、实际呈现和采集。不能用静态轮廓数当合格播放数 |
| HF08–11 | H07 为 PARTIAL，曾记录下缘色带、纵向条纹，缺短高光及双影拆层。ISSUES.csv 未单列。补看 Dhome、Chome、hold149、moves | 分开建立 C03–C06 结论与证据。静态可见缺陷即入问题单，不等待录像补齐 |

## 源码证据和可证伪假设

先用 `tools/samples.py` 的清单差异功能定位接手时改动。路径见 source_blobs.json，行号只对应审计 SHA。以下是检查链，只有修前事件、代码路径和修后对照一致才可写 CONFIRMED。

1. **保存有多个状态所有者。** YujianApp.kt 1795–1802、1839–1862、2202–2244、3444–3471 查看 pendingSavedRecordId 建立、消费及各完成分支，区别 focusSaved、handedOff 与降级。SavedPhotoFlight.kt 181–210、253–350 对齐飞行会话与目标绘制。AquaGlassHomeScreen.kt 208–218、618、682–686、789–810 查 key(ids) 重建、scrollToPage、gold.settled。对同一请求按单调时间记录提交、列表代次、选中来源、目标、物理页、首绘、交接、清空、旧回调。把延迟快照、目标先到、旧回执晚到分别倒序喂给生产状态机验证。
2. **导航返回的语义不同。** CatchDetailTransition.kt 167、207、276 核对 lastOpenedRecordId。详情最近打开项与首页出发项可不同。查从首页进列表前是否存出发卡，列表内详情是否写错层，重组是否把第一张当选中项。检查 HomeCardSequence.kt 108–121 最近 8 条、两条有限、三条起循环。验证同图不同记录、真实照片版本变化及归属切换。
3. **单卡分支可能跳过拖动取消。** AquaGlassHomeScreen.kt 841 的提前返回与 990–1009 的 detectTapGestures 并看。核对同一 pointerId 的 DOWN/MOVE/UP 及被消费状态，勿同时挂两个都能导航的识别器。AquaGlassCarouselMotion.kt 17–18、71–80 的距离与速度判定为 >0.30 页、>0.85 页/秒。按实际函数复核边界和方向。0.38/0.39 是历史动作样本。
4. **帧交接与材质准备。** AquaGlassHeroCard.kt 188–206、244–279、326–361、475–596、598–630。分别记录预览、正式解码、900 ms 回退、C0 获取、有效矩形、目标首绘与绘制抑制。验证同图延展期间可见性，确认图像是否已经进入当前合成层。
5. **玻璃有效路径。** AquaGlassUnifiedMaterial.kt 64–67、80–147、153–169 追踪 home.glass 开关、实际选择和最长边约 64 的低频输入。对 API 33+ 核对 AquaGlassUnifiedMaterialShader33.kt 35–54 与 assets/home_r3/HomeR3Glass.agsl 62–80。水线以下 low.y 受 panelTop 和 0.24 倍深度约束，核实真实采样覆盖，照片混合约 25%、透明度约 0.86。降级路径约 291–300 只取底部 16%。HomeR3Optics.kt 75–86 查水色 15 点平均。假设为纵向采样范围过窄叠加亮底导致条纹、发白或渐变压缩。输出底片、低频、水色、合成、带字五层对照验证。以真实走到的路径为准，不能仅修改旧内嵌 shader。
6. **厚度、投影、高光。** AquaGlassHeroCard.kt 422–457 已有两层影，HomeR3Motion.kt 65–74 已有位置映射。分别检查角度、半径、父裁切、多次预乘、卡外像素和各页材质实例。代码中存在两次绘制不保证屏幕可见两层。冻结目标见 frozen/R3-06.3.md。
7. **长帧。** HomeGoldMotion.kt 76–116 核对边界停点，原型也保留关键节点，检查额外 181/646 的成本。HomeGoldLayer.kt 51–76、HomeGoldTexture.kt 204–249 查 shine、setPixels、网格，以及相邻卡读回和纹理上传。API 36 历史录屏关→开 P95 为 541.188→594.971 ms，开→关 560.989→572.952 ms，静置 420.036 ms。API 30 为 595.460 ms。数值均属历史 HWUI，录屏影响方向不一致，禁止扣一个固定值或外推到华为。
8. **锁定裁切。** AquaGlassPhotoPolicy.kt 226、242 及 FishPhotoCropPlanner.kt 168–208 的 homeWindow 为受保护逻辑，核对上游真实版本、源/目标、遮罩映射和 UI 窗口。只补回归断言。

## 校准对照与证据边界

旧工具的背景空白区读数无法解释卡边折射、底栏明暗和外影。按 tools/README.md 所列坐标复算。R3 底栏中央 Y′ 约 184，历史 D 约 234，A/B/C 约 228/233/245。底边远减近约 80 vs 42，左边约 62 vs 29。图像来自不同照片，历史缩略图还经过 PDF 压缩。此组只校准工具是否能揭示发白和贴地感差异，不据此判色差、直接设定色值或要求所有照片同亮度。正式结论另做同图、同尺寸、同状态的分层对照。
