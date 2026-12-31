---
name: appium-ios-scheme
description: iOS App UI 自动化选 Appium 方案时使用；Android 用 appium-android-scheme，平台未指定先确认
metadata:
  category: UI 自动化
  subcategory: iOS 方案
---

# Appium 方案（iOS 端）

- 分类：UI 自动化 / iOS 方案
- 输入：App 包/设备、UI 用例
- 输出：Appium 脚本 + 设备配置 + 运行说明

## 怎么做

1. 确认平台、系统版本、真机/模拟器与驱动
2. 定位优先 accessibility id，其次文案，避免坐标点击
3. 处理权限弹窗、登录态、网络切换等移动端特有状态
4. 失败保存截图与页面源码
5. 前置门槛先确认：macOS/Xcode、WebDriverAgent 签名、真机 UDID 或模拟器 runtime、bundleId；缺一项先补齐再写脚本

## 护栏

- 真机与模拟器结果分开报；坐标点击必须标注风险。平台未指定时先确认 iOS/Android，不按默认平台猜。选型：iOS 原生深度控制选它；门槛是 macOS/Xcode 与签名，冒烟可先看 Maestro。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 截图、页面源码、日志、请求响应在保存或分享前脱敏；手机号、订单号、账号标识、Token 不进产物。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库；产物含敏感信息先脱敏。

## 验收自查

- 输出逐项对得上：Appium 脚本 + 设备配置 + 运行说明，缺项逐条说明原因。
- 待确认项单独列出，并写清需要谁确认什么。
- 产物无敏感信息混入；有则脱敏后重出。

## 失败与降级

- 输入缺失、权限不足或工具不可用：停下说明缺什么和下一步，不用猜测补齐；无法完成的步骤标「未执行」。

## 示例说法

> 用 Appium 落地这批 App 冒烟用例
