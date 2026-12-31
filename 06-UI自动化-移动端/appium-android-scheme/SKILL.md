---
name: appium-android-scheme
description: Android App UI 自动化选 Appium 方案时使用；iOS 用 appium-ios-scheme，平台未指定先确认
metadata:
  category: UI 自动化
  subcategory: Android 方案与子 Skill
---

# Appium 方案（Android 端）

- 分类：UI 自动化 / Android 方案与子 Skill
- 输入：Android App/设备、UI 用例
- 输出：Appium 脚本 + 执行记录（子 Skill 串联）

## 怎么做

1. 确认前置：JDK 17、Android SDK platform-tools、adb devices、Appium 2 与 uiautomator2 驱动
2. 用 appium-android-capture-generate 抓取页面生成用例/脚本骨架
3. 用 appium-android-run-pytest 执行并收集证据
4. 用 appium-android-analyze-report 分析失败并归因
5. 定位优先 resource-id，其次 accessibility id，再 uiautomator；避免脆弱 XPath 与坐标点击
6. 处理权限弹窗（autoGrantPermissions）与登录态；真机/模拟器结果分开

## 护栏

- 坐标点击标注风险；真机结果单独报。平台未指定时先确认 iOS/Android，不按默认平台猜。选型：Android 原生深度控制、WebView 混合应用选它；纯冒烟可先看 Maestro。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 截图、页面源码、日志、请求响应在保存或分享前脱敏；手机号、订单号、账号标识、Token 不进产物。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库；产物含敏感信息先脱敏。

## 验收自查

- 输出逐项对得上：Appium 脚本 + 执行记录（子 Skill 串联），缺项逐条说明原因。
- 待确认项单独列出，并写清需要谁确认什么。
- 产物无敏感信息混入；有则脱敏后重出。

## 失败与降级

- 输入缺失、权限不足或工具不可用：停下说明缺什么和下一步，不用猜测补齐；无法完成的步骤标「未执行」。

## 示例说法

> 用 Appium Android 方案落地冒烟用例
