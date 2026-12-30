---
name: appium-android-run-pytest
description: 已有 Android Appium 脚本，需要用 pytest 执行时使用
metadata:
  category: UI 自动化
  subcategory: Android 方案与子 Skill
---

# Appium Android 执行（pytest）

- 分类：UI 自动化 / Android 方案与子 Skill
- 输入：Appium 脚本、设备
- 输出：执行记录、截图、页面源码

## 怎么做

1. 确认设备与 App 版本
2. 逐条执行，失败保存截图与页面源码
3. 汇总结果并转 appium-android-analyze-report 分析

## 护栏

- 执行前确认设备、App 版本与登录态；失败保存截图、页面源码与 logcat。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 执行类动作先确认目标环境、范围与上限，再动手；不可逆操作（删除、下单、支付、提单）必须先经人确认。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库；产物含敏感信息先脱敏。

## 验收自查

- 总数、通过、失败、重试后通过分别报数，四者能对上账；重试后通过单独标，不算稳定通过。
- 每条失败都有截图和当时页面/控件状态，能定位到具体步骤。
- flaky（同用例时过时不过）单独列出，不混进通过数。

## 示例说法

> 执行 Android Appium 脚本
