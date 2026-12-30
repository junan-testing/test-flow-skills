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
