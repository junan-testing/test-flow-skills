---
name: java-playwright-midscene
description: 团队是 Java 栈，需要 Playwright Java 结合 Midscene 时使用
metadata:
  category: UI 自动化
  subcategory: Web 方案总览
---

# Java Playwright CLI + Midscene 方案

- 分类：UI 自动化 / Web 方案总览
- 输入：UI 用例、Java 项目结构
- 输出：Java 自动化脚本 + 运行说明

## 怎么做

1. 确认 JDK、构建工具与依赖版本
2. 定位与断言分工：确定性部分用 Playwright，视觉判断用 Midscene
3. 用例独立、报告接入现有 CI 方式

## 护栏

- 先小范围试点验证稳定性，再推广到全量用例。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库。
- 产物先给人评审，再执行、提交或入库；执行类动作（压测、提单、造数）先确认范围与上限。
- 保留来源引用（文档章节、代码位置、页面、抓包样本），让结论可追溯。

## 验收自查

- 输出是否完整覆盖：Java 自动化脚本 + 运行说明？
- 每条结论是否有来源引用，推测是否与事实分开标注？
- 待确认项是否单独列出，并写清需要谁确认什么？
- 是否有敏感信息（账号、Token、真实个人信息）混入产物？有则脱敏后重出。

## 示例说法

> 用 Java Playwright+Midscene 落地冒烟用例
