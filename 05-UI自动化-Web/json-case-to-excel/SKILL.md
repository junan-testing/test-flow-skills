---
name: json-case-to-excel
description: JSON 用例需要转回 Excel 供评审/归档时使用
metadata:
  category: UI 自动化
  subcategory: Playwright CLI 子 Skill
---

# JSON 用例转 Excel

- 分类：UI 自动化 / Playwright CLI 子 Skill
- 输入：JSON 用例文件
- 输出：Excel 用例表

## 怎么做

1. 字段映射：编号、模块、标题、前置、步骤、预期
2. 步骤多行编号，预期与步骤对应
3. 保留 JSON 原编号，保证双向可追溯

## 护栏

- 转换不丢字段；转完抽查行数与编号连续性。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库；产物含敏感信息先脱敏。

## 验收自查

- 产物文件已真实生成并验证能打开/能导入/能跑（不是只交文本冒充文件）。
- 编号唯一、字段无空缺；示例数据是具体值，不是“某某”占位。
- 冒烟子集实际跑过并报结果；没跑的明确说没跑。

## 示例说法

> 把 JSON 用例转成 Excel
