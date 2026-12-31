# Postman Collection 模板说明

> 使用 Collection schema v2.1；凭据只放 environment 变量，不写入 Collection。

## 结构
- `info.name` / `info.schema`：集合名与 v2.1 schema
- `item`：按模块分组，请求名带用例编号
- `request.url`：使用 `{{baseUrl}}`，路径变量写清
- `event`：Tests 断言写到状态码 + 业务字段
- `environment`：`baseUrl`、`token` 等变量占位，真实值不落库

## 最小骨架
```json
{
  "info": {"name": "API Cases", "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"},
  "item": [
    {
      "name": "TC-模块-001 接口名",
      "request": {
        "method": "POST",
        "url": "{{baseUrl}}/path",
        "header": [{"key": "Authorization", "value": "Bearer {{token}}"}],
        "body": {"mode": "raw", "raw": "{}", "options": {"raw": {"language": "json"}}}
      },
      "event": [{"listen": "test", "script": {"exec": ["pm.test('status 200', function () { pm.response.to.have.status(200); });"]}}]
    }
  ]
}
```

## 验收降级
- 有 Postman/Newman：实际导入并运行一条安全请求。
- 无 Newman：至少做 JSON 解析与 schema/字段校验，并明确标注「未实际导入运行」；不得声称已验证可运行。
