---
name: appium-android-scheme
description: Android App UI 自动化选 Appium 方案时使用
metadata:
  category: UI 自动化
  subcategory: Android 方案与子 Skill
---

# Appium 方案（Android 端）

- 分类：UI 自动化 / Android 方案与子 Skill
- 输入：Android App/设备、UI 用例
- 输出：Appium 脚本 + 执行记录（子 Skill 串联）

## 怎么做

1. appium-android-capture-generate 子 Skill 抓取页面生成用例/脚本骨架
2. runner 子 Skill 执行并收集证据
3. appium-android-analyze-report 子 Skill 分析失败并归因
4. 定位优先 accessibility id，处理权限弹窗与登录态

## 护栏

- 坐标点击标注风险；真机结果单独报。选型：Android 原生深度控制、WebView 混合应用选它；纯冒烟可先看 Maestro。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库；产物含敏感信息先脱敏。

## 验收自查

- 输出逐项对得上：Appium 脚本 + 执行记录（子 Skill 串联），缺项逐条说明原因。
- 待确认项单独列出，并写清需要谁确认什么。
- 产物无敏感信息混入；有则脱敏后重出。

## 示例说法

> 用 Appium Android 方案落地冒烟用例
