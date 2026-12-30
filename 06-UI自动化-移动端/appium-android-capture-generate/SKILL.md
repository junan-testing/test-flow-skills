---
name: appium-android-capture-generate
description: 需要抓取 Android 页面结构并生成 Appium 用例时使用
metadata:
  category: UI 自动化
  subcategory: Android 方案与子 Skill
---

# appium-android-capture-generate

- 分类：UI 自动化 / Android 方案与子 Skill
- 输入：需求/页面结构、App 包
- 输出：Appium 用例与脚本骨架

## 怎么做

1. 先 dump 页面结构确认定位线索
2. 按主流程生成脚本骨架并补断言
3. 标注无稳定定位的元素

## 护栏

- 名称已编写，功能按命名设计。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库。
- 产物先给人评审，再执行、提交或入库；执行类动作（压测、提单、造数）先确认范围与上限。
- 保留来源引用（文档章节、代码位置、页面、抓包样本），让结论可追溯。

## 验收自查

- 输出是否完整覆盖：Appium 用例与脚本骨架？
- 每条结论是否有来源引用，推测是否与事实分开标注？
- 待确认项是否单独列出，并写清需要谁确认什么？
- 是否有敏感信息（账号、Token、真实个人信息）混入产物？有则脱敏后重出。

## 示例说法

> 生成 Android Appium 用例骨架
