# Changelog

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
