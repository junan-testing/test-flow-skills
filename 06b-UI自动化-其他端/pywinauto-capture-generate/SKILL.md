---
name: pywinauto-capture-generate
description: Windows 桌面应用需要抓取控件树并生成 Pywinauto 用例/脚本时使用
metadata:
  category: UI 自动化
  subcategory: Windows 桌面（Pywinauto）
---

# pywinauto-capture-generate

- 分类：UI 自动化 / Windows 桌面（Pywinauto）
- 输入：桌面应用、用例说明、目标窗口/流程范围
- 输出：控件清单（定位方式）+ Pywinauto 脚本骨架 + 用例表

## 怎么做

1. 启动应用并定位目标窗口，dump 控件树（类型、标题、AutomationId、层级）
2. 按主流程挑关键控件，定位优先 AutomationId，其次标题+控件类型，避免坐标定位
3. 生成脚本骨架：启动、操作、断言分开，等待控件状态而非固定 sleep
4. 标注无稳定定位的控件，给出替代方案（图像/坐标）并说明风险

## 护栏

- 控件树抓取只在测试机进行；脚本标注适用应用版本与系统版本。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 截图、页面源码、日志、请求响应在保存或分享前脱敏；手机号、订单号、账号标识、Token 不进产物。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库；产物含敏感信息先脱敏。

## 验收自查

- 控件清单含类型/标题/AutomationId/层级；定位器优先 AutomationId。
- 脚本骨架语法检查通过；未运行标注未执行。
- 无稳定定位控件给出替代方案与风险。

## 失败与降级

- 生成工具不可用或模板缺失：明确标注未生成/仅交文本，不用文本冒充文件；校验失败先修复再交付。

## 示例说法

> 抓取这个桌面应用的控件并生成 Pywinauto 脚本
