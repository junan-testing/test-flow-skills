# 测试全流程提效 Skills

测试全流程的 Agent Skills 库，一共 **79 个 Skill**：需求、用例、接口、接口自动化、UI 自动化、性能、执行与缺陷、知识库。

每个 Skill 就是一个文件夹，里面一份 `SKILL.md`，写清什么时候用、给什么输入、出什么结果、具体怎么做、哪些事不能做、做完怎么自查。智能体读 `description` 自己匹配，你也可以点名让它用哪个。

## 目录

- [快速开始](#快速开始)
- [分类总览](#分类总览)
- [典型链路](#典型链路)
- [Skill 标准格式](#skill-标准格式)
- [交接字段约定](#交接字段约定)
- [目录结构](#目录结构)
- [维护与校验](#维护与校验)
- [状态与限制](#状态与限制)

## 快速开始

先看全目录，挑用得上的装。别一股脑全装，装得越多，智能体越容易匹配错。

```bash
git clone https://github.com/junan-testing/test-flow-skills.git
# Gitee 镜像：git clone https://gitee.com/junan-testing/test-flow-skills.git
cd test-flow-skills

# 看有哪些分类和 Skill
python3 tools/install.py --list

# 装单个 Skill（Claude Code 示例）
python3 tools/install.py --skill har-to-api-doc --dest ~/.claude/skills

# 按大分类目录整组装
python3 tools/install.py --category 03-接口测试 --dest ~/.claude/skills

# 全装
python3 tools/install.py --all --dest ~/.claude/skills
```

不同工具的 Skills 目录不同，`--dest` 换成对应目录即可：

| 工具 | 常见 Skills 目录 |
|---|---|
| Claude Code | `~/.claude/skills/`（全局）或项目内 `.claude/skills/` |
| Codex / 通用 Agent Skills | `~/.agents/skills/` |
| Cursor 等其他工具 | 查该工具文档的 skills 目录 |

安装是把 Skill 文件夹平铺复制过去（`<skills-dir>/<skill-name>/SKILL.md`），装完重启智能体让它重新读列表。之后直接描述任务即可，例如「根据这个 HAR 生成接口文档」，智能体会按描述匹配到 `har-to-api-doc`；也可以点名让它用某个 Skill。

不想装也可以直接用：把某个 `SKILL.md` 的内容发给智能体，让它照着做。

## 分类总览

大分类按测试流程分，小分类按干什么分。全部 79 条的逐条目录见 [CATALOG.md](CATALOG.md)，每个分类目录下也有自己的 `README.md` 按小分类列清。

| 大分类 | 目录 | 小分类 | 数量 |
|---|---|---|---|
| 需求与用例 | `01-需求输入与分析/` | 原型读取 / 文档与代码读取 / 需求分析与评审 | 9 |
| 需求与用例 | `02-用例生成与评审/` | 测试点与用例生成 / 用例评审 | 5 |
| 接口测试 | `03-接口测试/` | 读取与生成接口文档 / 生成接口用例与脚本 | 7 |
| 接口自动化 | `04-接口自动化/` | 接口信息与图谱 / 计划、生成、执行与诊断 | 6 |
| UI 自动化 | `05-UI自动化-Web/` | Web 方案总览 / Playwright CLI 子 Skill / Browser-use 子 Skill / Midscene 子 Skill | 15 |
| UI 自动化 | `06-UI自动化-移动端/` | iOS 方案 / Maestro 子 Skill / Android 方案与子 Skill | 9 |
| UI 自动化 | `06b-UI自动化-其他端/` | 小程序 / Windows 桌面 / 桌面视觉 / 鸿蒙 | 9 |
| 性能测试 | `07-性能测试/` | 需求与计划 / 数据与环境准备 / 脚本、执行与分析 | 7 |
| 执行与缺陷 | `08-执行回归与缺陷/` | 代码变更与风险 / 测试数据与文档生成 / 缺陷管理与质量统计 | 10 |
| 知识库 | `09-知识库检索/` | 笔记检索 | 2 |

整套库就一个思路，分三层：

1. **读取层**：原型、文档、代码、抓包等异构输入，先统一转成结构化需求/接口文档（模板在 `10-通用规范与模板/`）。
2. **分析层**：需求分析、测试视角评审、测试点拆解。
3. **生成与执行层**：生成用例和脚本并评审、执行、报告、提 Bug、统计。

说白了：输入先统一成一种格式，后面所有 Skill 都吃同一份产物，不用每个 Skill 再去啃一遍原始材料。

## 典型链路

需求到用例：

```text
read-axure-prototype → requirement-analysis → generate-test-points
→ generate-excel-cases → test-case-review
```

接口从抓包到回归：

```text
har-to-api-doc → generate-api-cases-from-doc → api-case-to-pytest
→ api-execute-allure-report → api-failure-analysis
```

代码变更回归：

```text
code-change-regression-list → code-case-early-bug-check
→ 执行回归 → submit-bug-* → bug-statistics-analysis
```

## Skill 标准格式

每个 Skill 统一这个结构（模板见 `10-通用规范与模板/SKILL模板.md`）：

```markdown
---
name: har-to-api-doc
description: 只有抓包文件（HAR），需要反推接口文档时使用
metadata:
  category: 接口测试
  subcategory: 读取与生成接口文档
---

# 基于抓包生成接口文档

- 分类：接口测试 / 读取与生成接口文档
- 输入：HAR 文件、目标域名/路径范围
- 输出：结构化接口文档 + 真实请求/响应示例（脱敏）

## 怎么做
1. ...

## 护栏
- ...

## 验收自查
- ...

## 失败与降级
- ...

## 示例说法
> 根据这个 HAR 生成接口文档
```

约定：

- 文件夹名 = `name`，英文小写短横线，一眼能看出干什么。
- `description` 写触发场景，智能体靠它匹配，不要写空话。
- 护栏是硬要求：不编造未提供的信息、待确认单独列、凭据只走环境变量、产物先评审再执行或提交、结论保留来源引用。
- 需要账号的 Skill（Figma、飞书、TAPD、禅道、Jira、Notion 等）不写真实凭据；没有对应工具时，Skill 里写了导出文件的降级办法。
- 引用了通用模板的 Skill 会把模板内联到自己的 `SKILL.md`，安装单个 Skill 文件夹后也能直接使用。
- 「失败与降级」写清工具不可用、输入缺失、执行失败时是停下说明还是降级交付。

## 交接字段约定

跨 Skill 传递时必须保留编号和确认状态，不能只靠执行者口头记忆：

- 需求：`REQ-<模块>-<序号>`（功能点）、`BR-<模块>-<序号>`（业务规则）、`Q-<序号>`（假设/待确认）
- 需求分析：`FA-<模块>-<序号>`（分析功能点）、`AR-<模块>-<序号>`（分析规则）
- 接口：`API-<模块>-<序号>`、`Q-API-<序号>`（假设/待确认）
- 测试点：`TP-<模块>-<序号>`；Excel 用例保留「关联测试点」「关联需求编号」「假设/待确认编号」三列
- 用例：`TC-<模块>-<序号>`；Excel 每个步骤一行，同一用例的多行共用用例编号
- 未确认的假设不得在下游被改写成确定结论；pytest 中对应未确认字段用 `pytest.xfail(reason=...)` 或 `xfail(strict=True)` 并写明原因，确保 XPASS 不算通过

## 目录结构

```text
test-flow-skills/
├── README.md                  # 本文件
├── CATALOG.md                 # 79 个 Skill 全目录（大分类→小分类→干什么）
├── CHANGELOG.md               # 版本记录
├── 01-需求输入与分析/          # 以下为 Skill 分类目录
├── 02-用例生成与评审/          #   每个分类有 README 按小分类索引
├── 03-接口测试/                #   每个 Skill 一个文件夹，内含 SKILL.md
├── 04-接口自动化/
├── 05-UI自动化-Web/
├── 06-UI自动化-移动端/
├── 06b-UI自动化-其他端/
├── 07-性能测试/
├── 08-执行回归与缺陷/
├── 09-知识库检索/
├── 10-通用规范与模板/          # 结构化需求/接口模板、测试点模板、Skill 模板、验收清单
└── tools/
    ├── install.py             # 安装 Skill 到智能体目录
    ├── generate_skills.py     # 从目录数据生成全部 SKILL.md
    ├── apply_taxonomy.py      # 应用大小分类、生成 CATALOG 与分类索引
    └── validate_skills.py     # 校验格式、分类、凭据泄漏
```

## 维护与校验

改 Skill 内容改 `tools/generate_skills.py` 里的数据，不要直接改生成的 `SKILL.md`，改完重新生成：

```bash
python3 tools/generate_skills.py
python3 tools/apply_taxonomy.py
python3 tools/validate_skills.py   # 79 个 Skill 格式/分类/凭据校验
```

新增 Skill：先在生成数据里加条目（选大分类、定小分类），或照 `10-通用规范与模板/SKILL模板.md` 手写；命名用动词短语，如 `read-*`、`generate-*`、`submit-*`。新增后跑校验，并更新 `CHANGELOG.md`。

## 状态与限制

- 79 个 Skill 经过多轮调试与 AI 辅助评估：结构/触发检查、逐个内容评审、样例链路模拟、重复 Skill 合并、验收条款修正与模板内联，问题已逐项修复并复验（格式校验、分类/链接校验、安装实测）。
- UI 自动化里方案类 Skill（Playwright / Midscene / Browser-use / Appium / Maestro 等）是选型入口，具体稳定性取决于项目和环境，先小范围试点。
- 性能、造数、提 Bug 等执行类 Skill 都有确认门：范围、上限、目标环境经确认后再执行，默认不碰生产。

## 许可证

[MIT](LICENSE)。随便用、随便改、商用也行，保留版权声明就行。
