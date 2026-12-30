---
name: playwright-cli-skills-scheme
description: Web UI 自动化选 Playwright CLI 配合子 Skill 流水线时使用
metadata:
  category: UI 自动化
  subcategory: Web 方案总览
---

# Playwright CLI + Skills 流水线方案

- 分类：UI 自动化 / Web 方案总览
- 输入：需求文档/页面地址、测试环境
- 输出：JSON 用例、执行记录、Excel 用例（子 Skill 串联）

## 怎么做

1. 先用 docs-to-json 子 Skill 把文档转 JSON 用例
2. 再用 execute-steps 子 Skill 逐步执行并记录
3. 最后用 json-to-excel 子 Skill 转 Excel 归档评审
4. 每步产物落盘，可单独重跑任一步

## 护栏

- 子 Skill 之间字段规范先对齐，见 10-通用规范与模板。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库。
- 产物先给人评审，再执行、提交或入库；执行类动作（压测、提单、造数）先确认范围与上限。
- 保留来源引用（文档章节、代码位置、页面、抓包样本），让结论可追溯。

## 验收自查

- 输出是否完整覆盖：JSON 用例、执行记录、Excel 用例（子 Skill 串联）？
- 每条结论是否有来源引用，推测是否与事实分开标注？
- 待确认项是否单独列出，并写清需要谁确认什么？
- 是否有敏感信息（账号、Token、真实个人信息）混入产物？有则脱敏后重出。

## 示例说法

> 用 Playwright-CLI+Skills 方案跑这批用例
