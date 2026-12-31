# Changelog

## v1.4（2026-12-31）
- 补齐跨 Skill 交接：需求/接口/测试点/用例编号与「假设/待确认」编号贯穿交接，未确认项不得在上游被记成已确认。
- 新增需求分析表、Excel 用例、性能测试计划、Postman 模板；测试点模板补充关联需求与假设编号。
- 细化参数：HAR 脱敏格式与 path 规范化、Obsidian 截断上限、Bug 积压/趋势粒度/严重程度、性能阶梯建议值、Newman 降级校验。
- 修复 Excel 每步预期列、测试点失败降级文案、平台未指定路由，以及部分模板/验收错配。

## v1.3（2026-12-31）
- 第二轮复审与修复：合并重复的 `generate-api-cases`（保留接口文档版），Skill 数 80 → 79。
- 修正错配的验收条款：澄清需求、性能计划、环境就绪、造数、Excel/XMind 生成、接口执行报告、移动端分析等按各自产物验收。
- 清理重复步骤与流程矛盾：缺陷提交先查重再提交、JMeter 功能/压测边界、Hypium 与 UiTest 分工、子 Skill 引用全名。
- 补齐可执行前置：JMeter 登录态变量作用域、TPS/并发控制、压测机检查、Playwright 探索、Appium/Maestro/小程序/Pywinauto 命令与设备前提。
- 模板内联：引用通用模板的 Skill 把模板放入自身 `SKILL.md`，安装单个 Skill 后仍自包含；校验脚本增加分类、数量、断链、占位与自包含检查。
- 每个 Skill 增加「失败与降级」章节，明确工具不可用、输入缺失、执行失败时的停止与交付方式。

## v1.2（2026-12-31）
- 三轮调试 + AI 辅助评估后修复：触发描述撞车（API 用例两版、JMeter 两版、Appium/Midscene 平台区分）、验收自查改可判定标准、护栏去模板化、方案类补选型边界。
- 安全门补齐：抓包先脱敏、探索只读优先、造数环境确认与打标清理、Browser-use 步数/域名上限、codegen 录制脱敏、JMeter 脚本安全默认值与真跑验证。
- 模板补齐并被 Skill 引用：JSON 用例、缺陷提交、压测需求澄清表；SKILL 模板补 metadata 与失败降级。

## v1.1（2026-12-31）
- 大分类 + 小分类两级目录：CATALOG.md 全目录、分类 README 按小分类分组、SKILL.md frontmatter 增加 category/subcategory。
- Skill 文件夹统一自有命名（如 pywinauto-capture-generate、midscene-run-desktop-cases、appium-android-run-pytest）。
- README 重写为标准项目说明：快速开始、安装脚本、分类总览、典型链路、格式约定、维护校验、状态限制。
- 新增 tools/install.py（按 Skill/分类安装）、tools/apply_taxonomy.py。
- 仓库公开，MIT 许可证。

## v1.0（2026-12-31）
- 80 个 Skill 建齐：需求与用例 15、接口测试 7、接口自动化 6、性能 7、UI 自动化 33、执行与缺陷 10、知识库 2。
- 通用模板、生成与校验脚本。
