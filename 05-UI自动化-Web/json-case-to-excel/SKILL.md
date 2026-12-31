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

- Excel 文件真实生成并能打开；行数与 JSON 用例数对账。
- 编号、步骤、预期一一对应；原编号保留。
- 字段无丢失、无空行。

## 失败与降级

- 生成工具不可用或模板缺失：明确标注未生成/仅交文本，不用文本冒充文件；校验失败先修复再交付。

## 示例说法

> 把 JSON 用例转成 Excel
