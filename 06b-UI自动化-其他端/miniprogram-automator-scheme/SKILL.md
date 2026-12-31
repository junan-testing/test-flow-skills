---
name: miniprogram-automator-scheme
description: 微信小程序自动化选 Miniprogram-automator 时使用
metadata:
  category: UI 自动化
  subcategory: 小程序
---

# Miniprogram-automator 方案（小程序）

- 分类：UI 自动化 / 小程序
- 输入：小程序项目、UI 用例
- 输出：小程序自动化脚本 + 执行记录

## 怎么做

1. 确认开发者工具登录且有项目权限，开启 设置→安全设置→服务端口；确认基础库版本
2. 安装 miniprogram-automator；按平台配置 cliPath，使用 automator.launch({projectPath, cliPath}) 或 connect()
3. 页面与元素定位按小程序组件结构；主流程断言写页面数据与可见文案
4. 真机能力边界先说明，wx API 需 mock 的单独列；失败保存截图与控制台日志

## 护栏

- 真机与开发者工具结果分开报；授权弹窗单独处理。选型：微信小程序官方 automator 路线；真机能力有限，先确认覆盖范围。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 截图、页面源码、日志、请求响应在保存或分享前脱敏；手机号、订单号、账号标识、Token 不进产物。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库；产物含敏感信息先脱敏。

## 验收自查

- 开发者工具服务端口、基础库版本、项目权限检查记录。
- 脚本/用例覆盖主流程；真机与开发者工具结果分开。
- 失败有截图与控制台日志。

## 失败与降级

- 输入缺失、权限不足或工具不可用：停下说明缺什么和下一步，不用猜测补齐；无法完成的步骤标「未执行」。

## 示例说法

> 用 Miniprogram-automator 落地小程序冒烟
