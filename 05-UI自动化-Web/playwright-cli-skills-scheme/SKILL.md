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
2. 再用 playwright-cli-run-steps 子 Skill 逐步执行并记录
3. 最后用 json-to-excel 子 Skill 转 Excel 归档评审
4. 每步产物落盘，可单独重跑任一步

## 输出模板

````markdown
# JSON 用例模板

> Playwright CLI 流水线（docs-to-json → run-steps → 转 Excel）共用的用例格式。

```json
{
  "id": "TC-login-001",
  "title": "正确账号密码登录成功",
  "priority": "P0",
  "preconditions": ["测试账号已准备，环境为测试环境"],
  "steps": [
    {"action": "goto", "target": "/login", "expect": "登录页打开"},
    {"action": "fill", "target": "账号输入框", "value": "${TEST_USER}", "expect": "账号已填入"},
    {"action": "click", "target": "登录按钮", "expect": "跳转到首页，显示用户名"}
  ],
  "cleanup": ["退出登录"]
}
```

- `id` 全局唯一，格式 `TC-<模块>-<序号>`；重复编号生成时报错，不自动改号。
- `value` 里的账号密码用环境变量占位 `${...}`，不写真实值。
- 每步必须有 `expect`（可见判定），没有判定的步骤不算用例步骤。
- 字段缺失时生成方报错并列缺失项，不自己补。
````

## 护栏

- 子 Skill 之间字段规范先对齐，见本文件「输出模板」段。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 截图、页面源码、日志、请求响应在保存或分享前脱敏；手机号、订单号、账号标识、Token 不进产物。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库；产物含敏感信息先脱敏。

## 验收自查

- 输出逐项对得上：JSON 用例、执行记录、Excel 用例（子 Skill 串联），缺项逐条说明原因。
- 待确认项单独列出，并写清需要谁确认什么。
- 产物无敏感信息混入；有则脱敏后重出。

## 失败与降级

- 输入缺失、权限不足或工具不可用：停下说明缺什么和下一步，不用猜测补齐；无法完成的步骤标「未执行」。

## 示例说法

> 用 Playwright-CLI+Skills 方案跑这批用例
