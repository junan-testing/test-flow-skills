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

1. 确认设备与 App 版本：adb devices、Appium server 与驱动
2. 准备 pytest + Appium fixture；按 udid 分片，同一设备同一时间只跑一个 session
3. 执行：pytest -q tests/ --junitxml=out/junit.xml；失败保存截图、页面源码、logcat
4. 汇总结果并转 appium-android-analyze-report 分析

## 护栏

- 执行前确认设备、App 版本与登录态；失败保存截图、页面源码与 logcat。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 执行类动作先确认目标环境、范围与上限，再动手；不可逆操作（删除、下单、支付、提单）必须先经人确认。
- 截图、页面源码、日志、请求响应在保存或分享前脱敏；手机号、订单号、账号标识、Token 不进产物。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库；产物含敏感信息先脱敏。

## 验收自查

- 总数、通过、失败、重试后通过分别报数，四者能对上账；重试后通过单独标，不算稳定通过。
- 每条失败都有截图和当时页面/控件状态，能定位到具体步骤。
- flaky（同用例时过时不过）单独列出，不混进通过数。

## 失败与降级

- 执行环境不可用或前置缺失：停下说明缺什么，不假装执行；执行失败保留日志/截图/返回码，停在失败步骤，重试需有上限并记录。

## 示例说法

> 执行 Android Appium 脚本
