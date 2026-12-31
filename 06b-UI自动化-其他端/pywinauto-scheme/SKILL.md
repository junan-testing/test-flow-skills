---
name: pywinauto-scheme
description: Windows 桌面应用自动化选 Pywinauto 时使用
metadata:
  category: UI 自动化
  subcategory: Windows 桌面（Pywinauto）
---

# Pywinauto 方案（Windows 桌面）

- 分类：UI 自动化 / Windows 桌面（Pywinauto）
- 输入：桌面应用、用例说明
- 输出：Pywinauto 脚本 + 执行记录（子 Skill 串联）

## 怎么做

1. 先定 backend：UIA 优先（WPF/UWP 必须 UIA），老控件试 win32；确认管理员权限/UAC、DPI、多显示器与锁屏
2. 先用 Inspect.exe / Accessibility Insights 确认控件树与定位方式
3. 操作与断言分开，等待控件状态而非固定 sleep
4. 失败保存窗口截图与控件树
5. 串联子 Skill：pywinauto-capture-generate → pywinauto-runner → pywinauto-analyze-report

## 护栏

- 桌面环境差异大，脚本标注适用系统与应用版本。选型：Windows 桌面原生控件选它；自绘界面控件抓不到时考虑视觉方案。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 截图、页面源码、日志、请求响应在保存或分享前脱敏；手机号、订单号、账号标识、Token 不进产物。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库；产物含敏感信息先脱敏。

## 验收自查

- 输出逐项对得上：Pywinauto 脚本 + 执行记录（子 Skill 串联），缺项逐条说明原因。
- 待确认项单独列出，并写清需要谁确认什么。
- 产物无敏感信息混入；有则脱敏后重出。

## 失败与降级

- 输入缺失、权限不足或工具不可用：停下说明缺什么和下一步，不用猜测补齐；无法完成的步骤标「未执行」。

## 示例说法

> 用 Pywinauto 落地桌面端冒烟
