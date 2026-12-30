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

- 视觉模型判定需抽查截图，关键用例人工复核。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库。
- 产物先给人评审，再执行、提交或入库；执行类动作（压测、提单、造数）先确认范围与上限。
- 保留来源引用（文档章节、代码位置、页面、抓包样本），让结论可追溯。

## 验收自查

- 输出是否完整覆盖：Midscene 用例、执行结果、UI 报告（子 Skill 串联）？
- 每条结论是否有来源引用，推测是否与事实分开标注？
- 待确认项是否单独列出，并写清需要谁确认什么？
- 是否有敏感信息（账号、Token、真实个人信息）混入产物？有则脱敏后重出。

## 示例说法

> 用 Midscene.js 方案跑 Web 用例
