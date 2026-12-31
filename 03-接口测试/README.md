# 接口测试

大分类：接口测试。本目录按小分类分组，每条一句话说明干什么。

## 读取与生成接口文档

| Skill | 干什么 |
|---|---|
| [read-swagger-api-doc](read-swagger-api-doc/SKILL.md)（读取 Swagger/OpenAPI 接口文档） | 有 Swagger/OpenAPI 文档，需要转成统一结构化接口文档时 |
| [read-yapi-api-doc](read-yapi-api-doc/SKILL.md)（读取 YApi 接口文档） | 接口文档在 YApi，需要导出并结构化时 |
| [code-to-api-doc](code-to-api-doc/SKILL.md)（读取项目代码生成接口文档） | 单个模块/少量接口，需要细读代码生成接口文档时使用；全仓批量扫描用 scan-source-api-doc |
| [har-to-api-doc](har-to-api-doc/SKILL.md)（基于抓包生成接口文档） | 只有抓包文件（HAR），需要反推接口文档时 |

## 生成接口用例与脚本

| Skill | 干什么 |
|---|---|
| [generate-api-cases-from-doc](generate-api-cases-from-doc/SKILL.md)（生成 API 测试用例（接口文档版）） | 在接口测试阶段，已有结构化接口文档，需要按接口逐个生成用例时 |
| [generate-jmeter-script](generate-jmeter-script/SKILL.md)（生成 JMeter 脚本） | 接口功能串联需要 JMeter 脚本（单线程/小并发验证流程）时使用；正式压测用 perf-jmeter-script |
| [generate-postman-collection](generate-postman-collection/SKILL.md)（生成 Postman 接口用例） | 需要把接口用例输出成 Postman Collection 时 |
