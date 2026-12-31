---
name: maestro-ios-scheme
description: iOS 冒烟/回归选 Maestro 方案时使用（子 Skill：maestro-flow-author 编写、maestro-run 执行、maestro-report 报告）
metadata:
  category: UI 自动化
  subcategory: iOS 方案
---

# Maestro 方案（iOS 端）

- 分类：UI 自动化 / iOS 方案
- 输入：App、冒烟流程说明
- 输出：Maestro YAML 流程 + 运行说明

## 怎么做

1. 把主流程写成 YAML：启动、点击、输入、断言
2. 文案定位为主，流程保持短小
3. 本地先跑通一条再批量

## 护栏

- Maestro 适合冒烟与主流程，复杂断言回 Appium/原生框架。选型：适合冒烟与主流程快速覆盖；复杂断言与深度控制不如 Appium。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 截图、页面源码、日志、请求响应在保存或分享前脱敏；手机号、订单号、账号标识、Token 不进产物。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库；产物含敏感信息先脱敏。

## 验收自查

- 输出逐项对得上：Maestro YAML 流程 + 运行说明，缺项逐条说明原因。
- 待确认项单独列出，并写清需要谁确认什么。
- 产物无敏感信息混入；有则脱敏后重出。

## 失败与降级

- 输入缺失、权限不足或工具不可用：停下说明缺什么和下一步，不用猜测补齐；无法完成的步骤标「未执行」。

## 示例说法

> 用 Maestro 写登录到首页的冒烟流程
