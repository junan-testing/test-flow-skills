---
name: midscene-js-skill-scheme-web
description: Web UI 自动化选 Midscene.js 视觉方案时使用
metadata:
  category: UI 自动化
  subcategory: Web 方案总览
---

# Midscene.js 方案（Web 端）

- 分类：UI 自动化 / Web 方案总览
- 输入：需求/用例、测试环境
- 输出：Midscene 用例、执行结果、UI 报告（子 Skill 串联）

## 怎么做

1. req-to-cases 子 Skill 从需求生成用例
2. run-web-cases 子 Skill 执行并收集截图
3. ui-test-report 子 Skill 生成报告并分类失败

## 护栏

- 视觉模型判定需抽查截图，关键用例人工复核。选型：适合视觉驱动的 Web 用例；需模型配置与费用，关键断言建议确定性校验兜底。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库；产物含敏感信息先脱敏。

## 验收自查

- 输出逐项对得上：Midscene 用例、执行结果、UI 报告（子 Skill 串联），缺项逐条说明原因。
- 待确认项单独列出，并写清需要谁确认什么。
- 产物无敏感信息混入；有则脱敏后重出。

## 示例说法

> 用 Midscene.js 方案跑 Web 用例
