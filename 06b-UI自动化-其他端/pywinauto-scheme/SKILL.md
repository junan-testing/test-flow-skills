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

1. 先用 inspect 类工具确认控件树与定位方式
2. 操作与断言分开，等待控件状态而非固定 sleep
3. 失败保存窗口截图与控件树

## 护栏

- 桌面环境差异大，脚本标注适用系统与应用版本。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库。
- 产物先给人评审，再执行、提交或入库；执行类动作（压测、提单、造数）先确认范围与上限。
- 保留来源引用（文档章节、代码位置、页面、抓包样本），让结论可追溯。

## 验收自查

- 输出是否完整覆盖：Pywinauto 脚本 + 执行记录（子 Skill 串联）？
- 每条结论是否有来源引用，推测是否与事实分开标注？
- 待确认项是否单独列出，并写清需要谁确认什么？
- 是否有敏感信息（账号、Token、真实个人信息）混入产物？有则脱敏后重出。

## 示例说法

> 用 Pywinauto 落地桌面端冒烟
