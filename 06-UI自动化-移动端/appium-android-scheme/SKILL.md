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

1. case-generator 子 Skill 生成用例/脚本骨架
2. runner 子 Skill 执行并收集证据
3. analyzer 子 Skill 分析失败并归因
4. 定位优先 accessibility id，处理权限弹窗与登录态

## 护栏

- 坐标点击标注风险；真机结果单独报。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库。
- 产物先给人评审，再执行、提交或入库；执行类动作（压测、提单、造数）先确认范围与上限。
- 保留来源引用（文档章节、代码位置、页面、抓包样本），让结论可追溯。

## 验收自查

- 输出是否完整覆盖：Appium 脚本 + 执行记录（子 Skill 串联）？
- 每条结论是否有来源引用，推测是否与事实分开标注？
- 待确认项是否单独列出，并写清需要谁确认什么？
- 是否有敏感信息（账号、Token、真实个人信息）混入产物？有则脱敏后重出。

## 示例说法

> 用 Appium Android 方案落地冒烟用例
