# 接口自动化

大分类：接口自动化。本目录按小分类分组，每条一句话说明干什么。

## 接口信息与图谱

| Skill | 干什么 |
|---|---|
| [scan-source-api-doc](scan-source-api-doc/SKILL.md)（源码扫描自动生成接口文档） | 全仓批量扫描源码生成接口文档并与旧文档 diff 时使用；单模块细读用 code-to-api-doc |
| [api-graph-build](api-graph-build/SKILL.md)（接口依赖知识图谱生成） | 需要理清接口之间的调用与数据依赖关系时 |

## 计划、生成、执行与诊断

| Skill | 干什么 |
|---|---|
| [api-test-plan](api-test-plan/SKILL.md)（接口测试计划生成） | 接口自动化开工前，需要生成测试计划时 |
| [api-case-to-pytest](api-case-to-pytest/SKILL.md)（Pytest 接口自动化代码生成） | 已有 API 用例表，需要落成可回归的 pytest 脚本时 |
| [api-execute-allure-report](api-execute-allure-report/SKILL.md)（接口用例执行与 Allure 报告汇总） | 接口用例需要批量执行并汇总 Allure 报告时 |
| [api-failure-analysis](api-failure-analysis/SKILL.md)（接口测试失败诊断与脚本修复） | 接口自动化失败，需要定位是脚本、数据、环境还是产品问题时 |
