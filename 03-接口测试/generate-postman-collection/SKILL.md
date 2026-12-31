---
name: generate-postman-collection
description: 需要把接口用例输出成 Postman Collection 时使用
metadata:
  category: 接口测试
  subcategory: 生成接口用例与脚本
---

# 生成 Postman 接口用例

- 分类：接口测试 / 生成接口用例与脚本
- 输入：结构化接口文档/API 用例表
- 输出：Postman Collection JSON + 环境变量说明

## 怎么做

1. 按模块建文件夹，请求命名与用例编号对应
2. 变量化域名与 Token，预请求脚本只做必要的签名/取数
3. Tests 断言写到业务字段，不只断状态码
4. 附导入与运行说明（Runner 顺序、数据文件）
5. Collection 用 v2.1 schema，附 environment 文件（变量占位不写真实值），生成后导入 Postman/Newman 验证能跑
6. Newman/Postman 不可用时至少做 JSON 解析与 schema/字段校验，并明确标注未实际导入运行；不得声称已验证可运行

## 输出模板

````markdown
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
````

## 护栏

- Collection 里不写真实 Token 和密码，全部走环境变量。执行前确认环境、账号、请求范围；写/不可逆请求逐项确认，或默认只做 schema/导入校验；输出请求清单与清理方案。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库；产物含敏感信息先脱敏。

## 验收自查

- Collection 为 v2.1 schema，environment 文件存在且变量为占位值。
- 导入 Postman/Newman 校验通过；若无 Newman，至少 JSON 解析与 schema 校验并标注未实际导入运行。
- 写请求/不可逆请求已列出并经确认；请求命名与用例编号对应，断言到业务字段。

## 失败与降级

- 生成工具不可用或模板缺失：明确标注未生成/仅交文本，不用文本冒充文件；校验失败先修复再交付。

## 示例说法

> 把接口用例生成 Postman Collection
