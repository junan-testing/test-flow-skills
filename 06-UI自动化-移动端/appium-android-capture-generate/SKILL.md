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

1. 先 dump 页面结构确认定位线索
2. 按主流程生成脚本骨架并补断言
3. 标注无稳定定位的元素

## 护栏

- 定位优先 resource-id，其次 content-desc，避免坐标和脆弱 XPath；无稳定定位的元素单独列出。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库；产物含敏感信息先脱敏。

## 验收自查

- 产物文件已真实生成并验证能打开/能导入/能跑（不是只交文本冒充文件）。
- 编号唯一、字段无空缺；示例数据是具体值，不是“某某”占位。
- 冒烟子集实际跑过并报结果；没跑的明确说没跑。

## 示例说法

> 生成 Android Appium 用例骨架
