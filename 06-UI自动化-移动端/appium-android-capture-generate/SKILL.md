---
name: appium-android-capture-generate
description: 需要抓取 Android 页面结构并生成 Appium 用例时使用
metadata:
  category: UI 自动化
  subcategory: Android 方案与子 Skill
---

# Appium Android 抓取生成

- 分类：UI 自动化 / Android 方案与子 Skill
- 输入：需求/页面结构、App 包
- 输出：Appium 用例与脚本骨架

## 怎么做

1. dump 页面结构：adb shell uiautomator dump /sdcard/window.xml && adb pull /sdcard/window.xml，或用 Appium inspector
2. 按主流程挑关键控件，定位优先 resource-id，其次 content-desc，标注无稳定定位元素
3. 按主流程生成 pytest + Appium 脚本骨架并补断言
4. 标注无稳定定位元素的替代方案（图像/坐标）与风险

## 护栏

- 定位优先 resource-id，其次 content-desc，避免坐标和脆弱 XPath；无稳定定位的元素单独列出。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 截图、页面源码、日志、请求响应在保存或分享前脱敏；手机号、订单号、账号标识、Token 不进产物。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库；产物含敏感信息先脱敏。

## 验收自查

- 每个元素有定位器；无稳定定位的元素列出替代方案与风险。
- 生成的脚本骨架语法检查通过；未在设备运行则标注未执行。
- 用例/脚本编号唯一；真机与模拟器分开。

## 失败与降级

- 生成工具不可用或模板缺失：明确标注未生成/仅交文本，不用文本冒充文件；校验失败先修复再交付。

## 示例说法

> 生成 Android Appium 用例骨架
