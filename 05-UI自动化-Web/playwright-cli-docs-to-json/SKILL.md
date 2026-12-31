---
name: playwright-cli-docs-to-json
description: 需要把需求/页面文档转成结构化 JSON 用例供执行器消费时使用
metadata:
  category: UI 自动化
  subcategory: Playwright CLI 子 Skill
---

# Playwright CLI 文档转 JSON 用例

- 分类：UI 自动化 / Playwright CLI 子 Skill
- 输入：需求文档/页面说明
- 输出：JSON 用例（步骤、动作、目标、预期）

## 怎么做

1. 按页面拆场景，步骤原子化：打开、点击、输入、断言
2. 目标元素写多重定位线索：角色、文案、test-id
3. 预期写可观察结果，不写感觉描述
4. 输出 JSON 并校验字段完整性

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

- JSON 字段规范先与执行器对齐，见本文件「输出模板」段。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 截图、页面源码、日志、请求响应在保存或分享前脱敏；手机号、订单号、账号标识、Token 不进产物。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库；产物含敏感信息先脱敏。

## 验收自查

- JSON 文件真实生成并能被解析；步骤/动作/目标/预期字段齐全。
- 每条用例编号唯一；定位线索至少含一种可执行定位。
- 未实际探索页面时标注用例来自文档、待核对。

## 失败与降级

- 输入缺失、权限不足或工具不可用：停下说明缺什么和下一步，不用猜测补齐；无法完成的步骤标「未执行」。

## 示例说法

> 把需求文档转成 JSON UI 用例
