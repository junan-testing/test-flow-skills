---
name: playwright-test-cli
description: Web UI 自动化选 Playwright Test 框架时使用
metadata:
  category: UI 自动化
  subcategory: Web 方案总览
---

# Playwright Test + CLI 方案

- 分类：UI 自动化 / Web 方案总览
- 输入：UI 用例、测试环境、账号（环境变量）
- 输出：Playwright Test 脚本 + 配置 + 运行说明

## 怎么做

1. 先确认浏览器、baseURL、登录态方案
2. 定位优先角色/文案/标签，其次 test-id，避免脆弱 XPath
3. 用例独立、数据自备，失败保留 trace/截图
4. 输出运行与报告命令，冒烟子集单独标记

## 护栏

- 不把等待写成固定 sleep，用自动等待与断言等待。选型：适合长期回归、要 CI 与并行；不适合一次性探索。需 Node 环境与登录态管理。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库；产物含敏感信息先脱敏。

## 验收自查

- 输出逐项对得上：Playwright Test 脚本 + 配置 + 运行说明，缺项逐条说明原因。
- 待确认项单独列出，并写清需要谁确认什么。
- 产物无敏感信息混入；有则脱敏后重出。

## 示例说法

> 用 Playwright Test 落地这批 UI 用例
