# 渔见 AI｜AISTUDIO_MAIN_CLOSURE_10.1

**R036 三段真机复核与 R037 起增量开发合同**　·　2027-01-01　·　执行人 AI Studio

[真机问题清单](Review.md) · [开发合同](Contract.md) · [新增验收表](Cases.tsv) · [源码定位](Source.md) · [回执模板](Round.md) · [启动指令](START.txt)

## 接单即执行

1. 先读本目录 Review、Contract、Cases、Round 和 [父合同 10 固定版本](https://github.com/pan277942135/Yujian_Visual_QA/tree/b0fd16b6b997483e836c9ffae1a53bdf3d1575a4/AISTUDIO_MAIN_CLOSURE_10) 的 README、Contract、Delivery、Cases、Tools。继承原夹具、32 条用例、历史失败与证据规则。新增表 X01–X14 与旧表分开跑。本次明确的顺序、检查点和反例优先。
2. 只在 **pan277942135/Yujian_App_Aistudio 最新 main** 修改生产代码和测试。签发基线 [2916896](https://github.com/pan277942135/Yujian_App_Aistudio/commit/29168963f30c7e83af66c03e4a2c2f5c918e4023) 供定位。远端已变化时先核增量。继承 R036，核主仓、共享记录与本地保全轮号，R037 已占则顺延。沿用 harness/reports/AISTUDIO_MAIN_CLOSURE_10/，禁止覆盖历史。QA 仓只放指令，禁止把此目录打进 APK。
3. 先修准入并查清鳜鱼首次丢失可播放能力的边界。先取可反证证据再动代码。保存回错卡、空屏若复发立即提到首位。转正、保存接管、卡片同帧、A/B 视觉均需要修复或提供已修实证。缺 F5 原件时继续 F1/F2 与自动化。保护 01–09 已有成果。
4. 每轮最小自测、针对首错修复、同包全链回归。通过或失败均及时直推 main，逐 SHA 追到双 CI 终态。未执行、受阻、失败分列。未经核验不得把构建成功、素材存在、首页已展示或方法返回成功当成体验通过。无独立可执行工作时才报最少外部配合。

## 交付物

- 远端真实代码、回归测试、逐轮报告、有效状态检查点及双 CI 回执。
- 私有证据保留同包身份、原速录屏、真实绘制轨迹与首次失败。本目录不含真机录屏、截图、个人位置、账号或测试签名。A/B/C 指三段录屏，原照面 / 鱼境面分别指结果 A 面 / B 面。
- 配套脚本 check.py 只检查增量包和回执表完整性，不能判断视觉或功能通过。运行 python3 check.py；可追加一个 14 行的增量回执 TSV 路径。
