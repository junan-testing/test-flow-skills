# Skill 目录（CATALOG）

79 个 Skill，按大分类 → 小分类排列。每个 Skill 一个文件夹，内含 `SKILL.md`。
安装方法见 [README](README.md#快速开始)。

## 需求与用例 · 01-需求输入与分析

### 原型读取

| Skill | 干什么 | 路径 |
|---|---|---|
| [read-figma-prototype](01-需求输入与分析/read-figma-prototype/SKILL.md) | 读取 Figma 原型：用户给出 Figma 链接或导出文件，需要把原型转成结构化需求时 | `01-需求输入与分析/read-figma-prototype/` |
| [read-lanhu-prototype](01-需求输入与分析/read-lanhu-prototype/SKILL.md) | 读取蓝湖原型：用户给出蓝湖链接或导出图，需要提取原型内容时 | `01-需求输入与分析/read-lanhu-prototype/` |
| [read-axure-prototype](01-需求输入与分析/read-axure-prototype/SKILL.md) | 读取 Axure 原型：用户给出 Axure 原型（HTML 导出或链接），需要转需求文档时 | `01-需求输入与分析/read-axure-prototype/` |
| [read-modao-prototype](01-需求输入与分析/read-modao-prototype/SKILL.md) | 读取墨刀原型：用户给出墨刀链接或导出，需要生成需求文档时 | `01-需求输入与分析/read-modao-prototype/` |

### 文档与代码读取

| Skill | 干什么 | 路径 |
|---|---|---|
| [read-feishu-requirement](01-需求输入与分析/read-feishu-requirement/SKILL.md) | 读取飞书需求文档：需求写在飞书文档/多维表格里，需要结构化整理时 | `01-需求输入与分析/read-feishu-requirement/` |
| [read-office-requirement](01-需求输入与分析/read-office-requirement/SKILL.md) | 读取 PDF/Word/PPT 需求：需求是 PDF、Word 或 PPT 文件，需要提取成结构化需求时 | `01-需求输入与分析/read-office-requirement/` |
| [code-to-requirement-doc](01-需求输入与分析/code-to-requirement-doc/SKILL.md) | 基于项目代码输出需求文档：没有需求文档、只有代码，需要反推功能说明时 | `01-需求输入与分析/code-to-requirement-doc/` |

### 需求分析与评审

| Skill | 干什么 | 路径 |
|---|---|---|
| [requirement-analysis](01-需求输入与分析/requirement-analysis/SKILL.md) | 需求分析：需求文档已有，需要拆解成功能点、规则与分析表时使用；只评审找问题用 requirement-review-test-view | `01-需求输入与分析/requirement-analysis/` |
| [requirement-review-test-view](01-需求输入与分析/requirement-review-test-view/SKILL.md) | 需求评审（测试视角）：需求要评审找问题（遗漏、冲突、不可测）时使用；拆解分析用 requirement-analysis | `01-需求输入与分析/requirement-review-test-view/` |

## 需求与用例 · 02-用例生成与评审

### 测试点与用例生成

| Skill | 干什么 | 路径 |
|---|---|---|
| [generate-test-points](02-用例生成与评审/generate-test-points/SKILL.md) | 生成测试点：已有需求分析，需要生成测试点清单时 | `02-用例生成与评审/generate-test-points/` |
| [generate-xmind-cases](02-用例生成与评审/generate-xmind-cases/SKILL.md) | 生成 XMind 用例：需要把测试点输出成 XMind 脑图结构时 | `02-用例生成与评审/generate-xmind-cases/` |
| [generate-excel-cases](02-用例生成与评审/generate-excel-cases/SKILL.md) | 生成 Excel 用例：需要把测试点展开成可执行 Excel 用例时 | `02-用例生成与评审/generate-excel-cases/` |
| [playwright-doc-to-cases](02-用例生成与评审/playwright-doc-to-cases/SKILL.md) | 基于 Playwright CLI + 需求生成用例：需要结合真实页面探索和需求文档生成 UI 用例时 | `02-用例生成与评审/playwright-doc-to-cases/` |

### 用例评审

| Skill | 干什么 | 路径 |
|---|---|---|
| [test-case-review](02-用例生成与评审/test-case-review/SKILL.md) | 测试用例评审：用例写完后，需要评审覆盖与质量时 | `02-用例生成与评审/test-case-review/` |

## 接口测试 · 03-接口测试

### 读取与生成接口文档

| Skill | 干什么 | 路径 |
|---|---|---|
| [read-swagger-api-doc](03-接口测试/read-swagger-api-doc/SKILL.md) | 读取 Swagger/OpenAPI 接口文档：有 Swagger/OpenAPI 文档，需要转成统一结构化接口文档时 | `03-接口测试/read-swagger-api-doc/` |
| [read-yapi-api-doc](03-接口测试/read-yapi-api-doc/SKILL.md) | 读取 YApi 接口文档：接口文档在 YApi，需要导出并结构化时 | `03-接口测试/read-yapi-api-doc/` |
| [code-to-api-doc](03-接口测试/code-to-api-doc/SKILL.md) | 读取项目代码生成接口文档：单个模块/少量接口，需要细读代码生成接口文档时使用；全仓批量扫描用 scan-source-api-doc | `03-接口测试/code-to-api-doc/` |
| [har-to-api-doc](03-接口测试/har-to-api-doc/SKILL.md) | 基于抓包生成接口文档：只有抓包文件（HAR），需要反推接口文档时 | `03-接口测试/har-to-api-doc/` |

### 生成接口用例与脚本

| Skill | 干什么 | 路径 |
|---|---|---|
| [generate-api-cases-from-doc](03-接口测试/generate-api-cases-from-doc/SKILL.md) | 生成 API 测试用例（接口文档版）：在接口测试阶段，已有结构化接口文档，需要按接口逐个生成用例时 | `03-接口测试/generate-api-cases-from-doc/` |
| [generate-jmeter-script](03-接口测试/generate-jmeter-script/SKILL.md) | 生成 JMeter 脚本：接口功能串联需要 JMeter 脚本（单线程/小并发验证流程）时使用；正式压测用 perf-jmeter-script | `03-接口测试/generate-jmeter-script/` |
| [generate-postman-collection](03-接口测试/generate-postman-collection/SKILL.md) | 生成 Postman 接口用例：需要把接口用例输出成 Postman Collection 时 | `03-接口测试/generate-postman-collection/` |

## 接口自动化 · 04-接口自动化

### 接口信息与图谱

| Skill | 干什么 | 路径 |
|---|---|---|
| [scan-source-api-doc](04-接口自动化/scan-source-api-doc/SKILL.md) | 源码扫描自动生成接口文档：全仓批量扫描源码生成接口文档并与旧文档 diff 时使用；单模块细读用 code-to-api-doc | `04-接口自动化/scan-source-api-doc/` |
| [api-graph-build](04-接口自动化/api-graph-build/SKILL.md) | 接口依赖知识图谱生成：需要理清接口之间的调用与数据依赖关系时 | `04-接口自动化/api-graph-build/` |

### 计划、生成、执行与诊断

| Skill | 干什么 | 路径 |
|---|---|---|
| [api-test-plan](04-接口自动化/api-test-plan/SKILL.md) | 接口测试计划生成：接口自动化开工前，需要生成测试计划时 | `04-接口自动化/api-test-plan/` |
| [api-case-to-pytest](04-接口自动化/api-case-to-pytest/SKILL.md) | Pytest 接口自动化代码生成：已有 API 用例表，需要落成可回归的 pytest 脚本时 | `04-接口自动化/api-case-to-pytest/` |
| [api-execute-allure-report](04-接口自动化/api-execute-allure-report/SKILL.md) | 接口用例执行与 Allure 报告汇总：接口用例需要批量执行并汇总 Allure 报告时 | `04-接口自动化/api-execute-allure-report/` |
| [api-failure-analysis](04-接口自动化/api-failure-analysis/SKILL.md) | 接口测试失败诊断与脚本修复：接口自动化失败，需要定位是脚本、数据、环境还是产品问题时 | `04-接口自动化/api-failure-analysis/` |

## UI 自动化 · 05-UI自动化-Web

### Web 方案总览

| Skill | 干什么 | 路径 |
|---|---|---|
| [playwright-test-cli](05-UI自动化-Web/playwright-test-cli/SKILL.md) | Playwright Test + CLI 方案：Web UI 自动化选 Playwright Test 框架时 | `05-UI自动化-Web/playwright-test-cli/` |
| [playwright-codegen-to-script](05-UI自动化-Web/playwright-codegen-to-script/SKILL.md) | Playwright codegen 方案：需要录制操作再整理成可维护脚本时 | `05-UI自动化-Web/playwright-codegen-to-script/` |
| [java-playwright-midscene](05-UI自动化-Web/java-playwright-midscene/SKILL.md) | Java Playwright CLI + Midscene 方案：团队是 Java 栈、Web 自动化想用 Playwright+Midscene 时使用；先验证 Java 侧调用链 | `05-UI自动化-Web/java-playwright-midscene/` |
| [playwright-cli-midscene-scheme](05-UI自动化-Web/playwright-cli-midscene-scheme/SKILL.md) | Playwright CLI + Midscene 方案：Web UI 自动化选 Playwright CLI 操作 + Midscene 视觉判断组合时 | `05-UI自动化-Web/playwright-cli-midscene-scheme/` |
| [playwright-cli-skills-scheme](05-UI自动化-Web/playwright-cli-skills-scheme/SKILL.md) | Playwright CLI + Skills 流水线方案：Web UI 自动化选 Playwright CLI 配合子 Skill 流水线时 | `05-UI自动化-Web/playwright-cli-skills-scheme/` |
| [browser-use-skills-scheme](05-UI自动化-Web/browser-use-skills-scheme/SKILL.md) | Browser-use + Skills 方案：Web 探索/冒烟选 Browser-use 智能体 + Skills 方案时 | `05-UI自动化-Web/browser-use-skills-scheme/` |
| [midscene-js-skill-scheme-web](05-UI自动化-Web/midscene-js-skill-scheme-web/SKILL.md) | Midscene.js 方案（Web 端）：Web UI 自动化选 Midscene.js 视觉方案时使用；桌面端用 midscene-js-skill-scheme-desktop，平台未指定先确认 | `05-UI自动化-Web/midscene-js-skill-scheme-web/` |

### Playwright CLI 子 Skill

| Skill | 干什么 | 路径 |
|---|---|---|
| [playwright-cli-docs-to-json](05-UI自动化-Web/playwright-cli-docs-to-json/SKILL.md) | Playwright CLI 文档转 JSON 用例：需要把需求/页面文档转成结构化 JSON 用例供执行器消费时 | `05-UI自动化-Web/playwright-cli-docs-to-json/` |
| [playwright-cli-run-steps](05-UI自动化-Web/playwright-cli-run-steps/SKILL.md) | Playwright CLI 执行步骤：已有 JSON 用例，需要用 Playwright CLI 逐步执行并记录时 | `05-UI自动化-Web/playwright-cli-run-steps/` |
| [json-case-to-excel](05-UI自动化-Web/json-case-to-excel/SKILL.md) | JSON 用例转 Excel：JSON 用例需要转回 Excel 供评审/归档时 | `05-UI自动化-Web/json-case-to-excel/` |

### Browser-use 子 Skill

| Skill | 干什么 | 路径 |
|---|---|---|
| [browser-use](05-UI自动化-Web/browser-use/SKILL.md) | Browser-use 单任务探索：需要智能体直接操作浏览器完成探索任务时 | `05-UI自动化-Web/browser-use/` |
| [browser-use-case-runner](05-UI自动化-Web/browser-use-case-runner/SKILL.md) | Browser-use 按用例执行：已有用例清单，需要 Browser-use 逐条批量执行并记录时使用；单任务探索用 browser-use | `05-UI自动化-Web/browser-use-case-runner/` |

### Midscene 子 Skill

| Skill | 干什么 | 路径 |
|---|---|---|
| [midscene-req-to-cases](05-UI自动化-Web/midscene-req-to-cases/SKILL.md) | Midscene 需求转用例（Web）：Web 端用 Midscene 方案，需要从需求生成可执行用例时使用；桌面端用 midscene-desktop-req-to-cases，平台未指定先确认 | `05-UI自动化-Web/midscene-req-to-cases/` |
| [midscene-run-web-cases](05-UI自动化-Web/midscene-run-web-cases/SKILL.md) | Midscene 执行 Web 用例：Web 端已有 Midscene 用例，需要执行并收集结果时使用；桌面端用 midscene-run-desktop-cases，平台未指定先确认 | `05-UI自动化-Web/midscene-run-web-cases/` |
| [midscene-ui-test-report](05-UI自动化-Web/midscene-ui-test-report/SKILL.md) | Midscene Web 测试报告：Midscene 执行完，需要生成可读报告时 | `05-UI自动化-Web/midscene-ui-test-report/` |

## UI 自动化 · 06-UI自动化-移动端

### iOS 方案

| Skill | 干什么 | 路径 |
|---|---|---|
| [appium-ios-scheme](06-UI自动化-移动端/appium-ios-scheme/SKILL.md) | Appium 方案（iOS 端）：iOS App UI 自动化选 Appium 方案时使用；Android 用 appium-android-scheme，平台未指定先确认 | `06-UI自动化-移动端/appium-ios-scheme/` |
| [maestro-ios-scheme](06-UI自动化-移动端/maestro-ios-scheme/SKILL.md) | Maestro 方案（iOS 端）：iOS 冒烟/回归选 Maestro 方案时使用（子 Skill：maestro-flow-author 编写、maestro-run 执行、maestro-report 报告） | `06-UI自动化-移动端/maestro-ios-scheme/` |

### Maestro 子 Skill

| Skill | 干什么 | 路径 |
|---|---|---|
| [maestro-flow-author](06-UI自动化-移动端/maestro-flow-author/SKILL.md) | Maestro 流程编写：需要编写 Maestro YAML 流程时 | `06-UI自动化-移动端/maestro-flow-author/` |
| [maestro-run](06-UI自动化-移动端/maestro-run/SKILL.md) | Maestro 执行：已有 Maestro 流程，需要执行时 | `06-UI自动化-移动端/maestro-run/` |
| [maestro-report](06-UI自动化-移动端/maestro-report/SKILL.md) | Maestro 报告：Maestro 执行完，需要生成报告时 | `06-UI自动化-移动端/maestro-report/` |

### Android 方案与子 Skill

| Skill | 干什么 | 路径 |
|---|---|---|
| [appium-android-scheme](06-UI自动化-移动端/appium-android-scheme/SKILL.md) | Appium 方案（Android 端）：Android App UI 自动化选 Appium 方案时使用；iOS 用 appium-ios-scheme，平台未指定先确认 | `06-UI自动化-移动端/appium-android-scheme/` |
| [appium-android-capture-generate](06-UI自动化-移动端/appium-android-capture-generate/SKILL.md) | Appium Android 抓取生成：需要抓取 Android 页面结构并生成 Appium 用例时 | `06-UI自动化-移动端/appium-android-capture-generate/` |
| [appium-android-run-pytest](06-UI自动化-移动端/appium-android-run-pytest/SKILL.md) | Appium Android 执行（pytest）：已有 Android Appium 脚本，需要用 pytest 执行时 | `06-UI自动化-移动端/appium-android-run-pytest/` |
| [appium-android-analyze-report](06-UI自动化-移动端/appium-android-analyze-report/SKILL.md) | Appium Android 结果分析：Android 自动化执行完，需要分析结果并生成报告时 | `06-UI自动化-移动端/appium-android-analyze-report/` |

## UI 自动化 · 06b-UI自动化-其他端

### 小程序

| Skill | 干什么 | 路径 |
|---|---|---|
| [miniprogram-automator-scheme](06b-UI自动化-其他端/miniprogram-automator-scheme/SKILL.md) | Miniprogram-automator 方案（小程序）：微信小程序自动化选 Miniprogram-automator 时 | `06b-UI自动化-其他端/miniprogram-automator-scheme/` |

### Windows 桌面（Pywinauto）

| Skill | 干什么 | 路径 |
|---|---|---|
| [pywinauto-scheme](06b-UI自动化-其他端/pywinauto-scheme/SKILL.md) | Pywinauto 方案（Windows 桌面）：Windows 桌面应用自动化选 Pywinauto 时 | `06b-UI自动化-其他端/pywinauto-scheme/` |
| [pywinauto-capture-generate](06b-UI自动化-其他端/pywinauto-capture-generate/SKILL.md) | pywinauto-capture-generate：Windows 桌面应用需要抓取控件树并生成 Pywinauto 用例/脚本时 | `06b-UI自动化-其他端/pywinauto-capture-generate/` |
| [pywinauto-runner](06b-UI自动化-其他端/pywinauto-runner/SKILL.md) | pywinauto-runner：已有 Pywinauto 脚本，需要在 Windows 桌面批量执行时 | `06b-UI自动化-其他端/pywinauto-runner/` |
| [pywinauto-analyze-report](06b-UI自动化-其他端/pywinauto-analyze-report/SKILL.md) | pywinauto-analyze-report：Pywinauto 执行完，需要分析失败并生成报告时 | `06b-UI自动化-其他端/pywinauto-analyze-report/` |

### 桌面视觉（Midscene）

| Skill | 干什么 | 路径 |
|---|---|---|
| [midscene-js-skill-scheme-desktop](06b-UI自动化-其他端/midscene-js-skill-scheme-desktop/SKILL.md) | Midscene.js 方案（桌面端）：桌面端 UI 自动化选 Midscene.js 视觉方案时使用；Web 端用 midscene-js-skill-scheme-web，平台未指定先确认 | `06b-UI自动化-其他端/midscene-js-skill-scheme-desktop/` |
| [midscene-desktop-req-to-cases](06b-UI自动化-其他端/midscene-desktop-req-to-cases/SKILL.md) | midscene-desktop-req-to-cases：桌面端用 Midscene 方案，需要从需求生成可执行用例时使用；Web 端用 midscene-req-to-cases，平台未指定先确认 | `06b-UI自动化-其他端/midscene-desktop-req-to-cases/` |
| [midscene-run-desktop-cases](06b-UI自动化-其他端/midscene-run-desktop-cases/SKILL.md) | midscene-run-desktop-cases：桌面端已有 Midscene 用例，需要执行并出报告时使用；Web 端用 midscene-run-web-cases，平台未指定先确认 | `06b-UI自动化-其他端/midscene-run-desktop-cases/` |

### 鸿蒙

| Skill | 干什么 | 路径 |
|---|---|---|
| [hypium-hdc-scheme](06b-UI自动化-其他端/hypium-hdc-scheme/SKILL.md) | Hypium + HDC 方案（鸿蒙）：鸿蒙端自动化选 Hypium+HDC 时 | `06b-UI自动化-其他端/hypium-hdc-scheme/` |

## 性能测试 · 07-性能测试

### 需求与计划

| Skill | 干什么 | 路径 |
|---|---|---|
| [clarify-perf-requirement](07-性能测试/clarify-perf-requirement/SKILL.md) | 澄清压测需求：压测前需求含糊，需要把指标与场景问清时 | `07-性能测试/clarify-perf-requirement/` |
| [generate-perf-plan](07-性能测试/generate-perf-plan/SKILL.md) | 生成性能测试计划：已有澄清表，需要写性能测试计划时 | `07-性能测试/generate-perf-plan/` |

### 数据与环境准备

| Skill | 干什么 | 路径 |
|---|---|---|
| [perf-data-prep](07-性能测试/perf-data-prep/SKILL.md) | 性能测试数据准备：压测需要批量造数据时 | `07-性能测试/perf-data-prep/` |
| [perf-env-readiness](07-性能测试/perf-env-readiness/SKILL.md) | 压测环境与数据就绪校验：开压前需要检查环境与数据是否就绪时 | `07-性能测试/perf-env-readiness/` |

### 脚本、执行与分析

| Skill | 干什么 | 路径 |
|---|---|---|
| [perf-jmeter-script](07-性能测试/perf-jmeter-script/SKILL.md) | 生成压测 JMeter 脚本：正式性能压测需要 JMeter 脚本（阶梯加压、参数化、监控）时使用；接口功能串联用 generate-jmeter-script | `07-性能测试/perf-jmeter-script/` |
| [perf-result-analysis](07-性能测试/perf-result-analysis/SKILL.md) | 压测结果分析：压测跑完，需要分析 JTL/报告得出结论时 | `07-性能测试/perf-result-analysis/` |
| [perf-bottleneck-correlation](07-性能测试/perf-bottleneck-correlation/SKILL.md) | 性能指标关联定位瓶颈：需要结合监控定位性能瓶颈时 | `07-性能测试/perf-bottleneck-correlation/` |

## 执行与缺陷 · 08-执行回归与缺陷

### 代码变更与风险

| Skill | 干什么 | 路径 |
|---|---|---|
| [code-change-regression-list](08-执行回归与缺陷/code-change-regression-list/SKILL.md) | 识别代码改动生成回归清单：有代码变更（diff/PR），需要生成回归测试清单时 | `08-执行回归与缺陷/code-change-regression-list/` |
| [code-case-early-bug-check](08-执行回归与缺陷/code-case-early-bug-check/SKILL.md) | 对比代码与用例提前排查 Bug：提测前想用代码与用例对照提前发现问题时 | `08-执行回归与缺陷/code-case-early-bug-check/` |
| [scan-source-dev-risk](08-执行回归与缺陷/scan-source-dev-risk/SKILL.md) | 扫描源码排查并发风险：需要扫描源码找常见开发风险时 | `08-执行回归与缺陷/scan-source-dev-risk/` |

### 测试数据与文档生成

| Skill | 干什么 | 路径 |
|---|---|---|
| [test-data-generation](08-执行回归与缺陷/test-data-generation/SKILL.md) | 批量构造测试数据：功能测试需要批量造业务数据（非压测量级）时使用；压测数据用 perf-data-prep | `08-执行回归与缺陷/test-data-generation/` |
| [code-to-business-flowchart](08-执行回归与缺陷/code-to-business-flowchart/SKILL.md) | 基于代码库绘制业务流程图：需要把代码里的业务流程画成流程图时 | `08-执行回归与缺陷/code-to-business-flowchart/` |
| [playwright-operation-manual](08-执行回归与缺陷/playwright-operation-manual/SKILL.md) | 网站操作手册编写：需要用 Playwright 探索网站并编写操作手册时 | `08-执行回归与缺陷/playwright-operation-manual/` |

### 缺陷管理与质量统计

| Skill | 干什么 | 路径 |
|---|---|---|
| [submit-bug-tapd](08-执行回归与缺陷/submit-bug-tapd/SKILL.md) | 提交 Bug 到 TAPD：缺陷要提交到 TAPD 时 | `08-执行回归与缺陷/submit-bug-tapd/` |
| [submit-bug-zentao](08-执行回归与缺陷/submit-bug-zentao/SKILL.md) | 提交 Bug 到禅道：缺陷确认后要提交到禅道（建 Bug、填版本与指派）时 | `08-执行回归与缺陷/submit-bug-zentao/` |
| [submit-bug-jira](08-执行回归与缺陷/submit-bug-jira/SKILL.md) | 提交 Bug 到 Jira：缺陷要提交到 Jira 时 | `08-执行回归与缺陷/submit-bug-jira/` |
| [bug-statistics-analysis](08-执行回归与缺陷/bug-statistics-analysis/SKILL.md) | Bug 统计分析：需要统计分析一批 Bug 时 | `08-执行回归与缺陷/bug-statistics-analysis/` |

## 知识库 · 09-知识库检索

### 笔记检索

| Skill | 干什么 | 路径 |
|---|---|---|
| [obsidian-search](09-知识库检索/obsidian-search/SKILL.md) | Obsidian 知识库检索：需要在 Obsidian 笔记库里检索并引用内容时 | `09-知识库检索/obsidian-search/` |
| [notion-search-read](09-知识库检索/notion-search-read/SKILL.md) | Notion 检索与读取：需要在 Notion 里检索页面并整理时 | `09-知识库检索/notion-search-read/` |
