---
name: midscene-js-skill-scheme-desktop
description: 桌面端 UI 自动化选 Midscene.js 视觉方案时使用
metadata:
  category: UI 自动化
  subcategory: 桌面视觉（Midscene）
---

# Midscene.js 方案（桌面端）

- 分类：UI 自动化 / 桌面视觉（Midscene）
- 输入：桌面应用、用例说明
- 输出：Midscene 用例、执行结果、报告

## 怎么做

1. 步骤写用户动作与可见判定
2. 视觉定位失败时保存截图复核
3. 关键断言人工抽查
4. 串联子 Skill：midscene-desktop-req-to-cases → midscene-run-desktop-cases（含报告）

## 护栏

- 桌面视觉定位受分辨率与缩放影响，执行前固定分辨率与 DPI；截图含敏感信息先脱敏。选型：桌面自绘界面、控件抓不到时考虑；需模型费用，误判要人工复核关键步。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库；产物含敏感信息先脱敏。

## 验收自查

- 输出逐项对得上：Midscene 用例、执行结果、报告，缺项逐条说明原因。
- 待确认项单独列出，并写清需要谁确认什么。
- 产物无敏感信息混入；有则脱敏后重出。

## 示例说法

> 用 Midscene.js 跑桌面端用例
