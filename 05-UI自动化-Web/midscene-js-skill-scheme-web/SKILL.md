---
name: midscene-js-skill-scheme-web
description: Web UI 自动化选 Midscene.js 视觉方案时使用；桌面端用 midscene-js-skill-scheme-desktop，平台未指定先确认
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

- 视觉模型判定需抽查截图，关键用例人工复核。平台未指定时先确认 Web/桌面，不按默认平台猜。选型：适合视觉驱动的 Web 用例；需模型配置与费用，关键断言建议确定性校验兜底。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 截图、页面源码、日志、请求响应在保存或分享前脱敏；手机号、订单号、账号标识、Token 不进产物。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库；产物含敏感信息先脱敏。

## 验收自查

- 输出逐项对得上：Midscene 用例、执行结果、UI 报告（子 Skill 串联），缺项逐条说明原因。
- 待确认项单独列出，并写清需要谁确认什么。
- 产物无敏感信息混入；有则脱敏后重出。

## 失败与降级

- 输入缺失、权限不足或工具不可用：停下说明缺什么和下一步，不用猜测补齐；无法完成的步骤标「未执行」。

## 示例说法

> 用 Midscene.js 方案跑 Web 用例
