---
name: playwright-cli-midscene-scheme
description: Web UI 自动化选 Playwright CLI 操作 + Midscene 视觉判断组合时使用
metadata:
  category: UI 自动化
  subcategory: Web 方案总览
---

# Playwright CLI + Midscene 方案

- 分类：UI 自动化 / Web 方案总览
- 输入：UI 用例、测试环境
- 输出：自动化脚本/执行记录 + 方案说明

## 怎么做

1. 分工：确定性操作与断言走 Playwright CLI，视觉判断走 Midscene
2. 定位优先角色/文案，视觉定位只用于无稳定定位的元素
3. 失败保存截图与页面状态，区分定位失效与产品问题

## 护栏

- 视觉判定可能误判，关键断言用确定性方式复核。选型：页面变化频繁、定位难维护时考虑；需模型 API 与调用费用，视觉判定有误判率。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库；产物含敏感信息先脱敏。

## 验收自查

- 输出逐项对得上：自动化脚本/执行记录 + 方案说明，缺项逐条说明原因。
- 待确认项单独列出，并写清需要谁确认什么。
- 产物无敏感信息混入；有则脱敏后重出。

## 示例说法

> 用 Playwright CLI+Midscene 落地这批 Web 用例
