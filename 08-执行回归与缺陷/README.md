# 执行回归与缺陷

大分类：执行与缺陷。本目录按小分类分组，每条一句话说明干什么。

## 代码变更与风险

| Skill | 干什么 |
|---|---|
| [code-change-regression-list](code-change-regression-list/SKILL.md)（识别代码改动生成回归清单） | 有代码变更（diff/PR），需要生成回归测试清单时 |
| [code-case-early-bug-check](code-case-early-bug-check/SKILL.md)（对比代码与用例提前排查 Bug） | 提测前想用代码与用例对照提前发现问题时 |
| [scan-source-dev-risk](scan-source-dev-risk/SKILL.md)（扫描源码排查并发风险） | 需要扫描源码找常见开发风险时 |

## 测试数据与文档生成

| Skill | 干什么 |
|---|---|
| [test-data-generation](test-data-generation/SKILL.md)（批量构造测试数据） | 功能测试需要批量造业务数据（非压测量级）时使用；压测数据用 perf-data-prep |
| [code-to-business-flowchart](code-to-business-flowchart/SKILL.md)（基于代码库绘制业务流程图） | 需要把代码里的业务流程画成流程图时 |
| [playwright-operation-manual](playwright-operation-manual/SKILL.md)（网站操作手册编写） | 需要用 Playwright 探索网站并编写操作手册时 |

## 缺陷管理与质量统计

| Skill | 干什么 |
|---|---|
| [submit-bug-tapd](submit-bug-tapd/SKILL.md)（提交 Bug 到 TAPD） | 缺陷要提交到 TAPD 时 |
| [submit-bug-zentao](submit-bug-zentao/SKILL.md)（提交 Bug 到禅道） | 缺陷确认后要提交到禅道（建 Bug、填版本与指派）时 |
| [submit-bug-jira](submit-bug-jira/SKILL.md)（提交 Bug 到 Jira） | 缺陷要提交到 Jira 时 |
| [bug-statistics-analysis](bug-statistics-analysis/SKILL.md)（Bug 统计分析） | 需要统计分析一批 Bug 时 |
