# UI自动化-Web

大分类：UI 自动化。本目录按小分类分组，每条一句话说明干什么。

## Web 方案总览

| Skill | 干什么 |
|---|---|
| [playwright-test-cli](playwright-test-cli/SKILL.md)（Playwright Test + CLI 方案） | Web UI 自动化选 Playwright Test 框架时 |
| [playwright-codegen-to-script](playwright-codegen-to-script/SKILL.md)（Playwright codegen 方案） | 需要录制操作再整理成可维护脚本时 |
| [java-playwright-midscene](java-playwright-midscene/SKILL.md)（Java Playwright CLI + Midscene 方案） | 团队是 Java 栈、Web 自动化想用 Playwright+Midscene 时使用；先验证 Java 侧调用链 |
| [playwright-cli-midscene-scheme](playwright-cli-midscene-scheme/SKILL.md)（Playwright CLI + Midscene 方案） | Web UI 自动化选 Playwright CLI 操作 + Midscene 视觉判断组合时 |
| [playwright-cli-skills-scheme](playwright-cli-skills-scheme/SKILL.md)（Playwright CLI + Skills 流水线方案） | Web UI 自动化选 Playwright CLI 配合子 Skill 流水线时 |
| [browser-use-skills-scheme](browser-use-skills-scheme/SKILL.md)（Browser-use + Skills 方案） | Web 探索/冒烟选 Browser-use 智能体 + Skills 方案时 |
| [midscene-js-skill-scheme-web](midscene-js-skill-scheme-web/SKILL.md)（Midscene.js 方案（Web 端）） | Web UI 自动化选 Midscene.js 视觉方案时使用；桌面端用 midscene-js-skill-scheme-desktop，平台未指定先确认 |

## Playwright CLI 子 Skill

| Skill | 干什么 |
|---|---|
| [playwright-cli-docs-to-json](playwright-cli-docs-to-json/SKILL.md)（Playwright CLI 文档转 JSON 用例） | 需要把需求/页面文档转成结构化 JSON 用例供执行器消费时 |
| [playwright-cli-run-steps](playwright-cli-run-steps/SKILL.md)（Playwright CLI 执行步骤） | 已有 JSON 用例，需要用 Playwright CLI 逐步执行并记录时 |
| [json-case-to-excel](json-case-to-excel/SKILL.md)（JSON 用例转 Excel） | JSON 用例需要转回 Excel 供评审/归档时 |

## Browser-use 子 Skill

| Skill | 干什么 |
|---|---|
| [browser-use](browser-use/SKILL.md)（Browser-use 单任务探索） | 需要智能体直接操作浏览器完成探索任务时 |
| [browser-use-case-runner](browser-use-case-runner/SKILL.md)（Browser-use 按用例执行） | 已有用例清单，需要 Browser-use 逐条批量执行并记录时使用；单任务探索用 browser-use |

## Midscene 子 Skill

| Skill | 干什么 |
|---|---|
| [midscene-req-to-cases](midscene-req-to-cases/SKILL.md)（Midscene 需求转用例（Web）） | Web 端用 Midscene 方案，需要从需求生成可执行用例时使用；桌面端用 midscene-desktop-req-to-cases，平台未指定先确认 |
| [midscene-run-web-cases](midscene-run-web-cases/SKILL.md)（Midscene 执行 Web 用例） | Web 端已有 Midscene 用例，需要执行并收集结果时使用；桌面端用 midscene-run-desktop-cases，平台未指定先确认 |
| [midscene-ui-test-report](midscene-ui-test-report/SKILL.md)（Midscene Web 测试报告） | Midscene 执行完，需要生成可读报告时 |
