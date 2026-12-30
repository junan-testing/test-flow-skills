---
name: appium-android-run-pytest
description: 已有 Android Appium 脚本，需要用 pytest 执行时使用
metadata:
  category: UI 自动化
  subcategory: Android 方案与子 Skill
---

# appium-android-run-pytest

- 分类：UI 自动化 / Android 方案与子 Skill
- 输入：Appium 脚本、设备
- 输出：执行记录、截图、页面源码

## 怎么做

1. 确认设备与 App 版本
2. 逐条执行，失败保存截图与页面源码
3. 汇总结果并转 analyzer 分析

## 护栏

- 名称已编写。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库。
- 产物先给人评审，再执行、提交或入库；执行类动作（压测、提单、造数）先确认范围与上限。
- 保留来源引用（文档章节、代码位置、页面、抓包样本），让结论可追溯。

## 验收自查

- 输出是否完整覆盖：执行记录、截图、页面源码？
- 每条结论是否有来源引用，推测是否与事实分开标注？
- 待确认项是否单独列出，并写清需要谁确认什么？
- 是否有敏感信息（账号、Token、真实个人信息）混入产物？有则脱敏后重出。

## 示例说法

> 执行 Android Appium 脚本
