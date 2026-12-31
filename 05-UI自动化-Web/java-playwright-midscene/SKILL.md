---
name: java-playwright-midscene
description: 团队是 Java 栈、Web 自动化想用 Playwright+Midscene 时使用；先验证 Java 侧调用链
metadata:
  category: UI 自动化
  subcategory: Web 方案总览
---

# Java Playwright CLI + Midscene 方案

- 分类：UI 自动化 / Web 方案总览
- 输入：UI 用例、Java 项目结构
- 输出：Java 自动化脚本 + 运行说明

## 怎么做

1. 确认 JDK、构建工具与依赖版本
2. 定位与断言分工：确定性部分用 Playwright，视觉判断用 Midscene
3. 用例独立、报告接入现有 CI 方式
4. 第一步先用一条用例验证 Java 侧调用 Midscene 的链路通不通，不通就降级为 JS 侧执行、Java 只管用例与报告

## 护栏

- 先小范围试点验证稳定性，再推广到全量用例。选型：仅 Java 栈团队考虑；集成链路先验证，不通别硬上。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 截图、页面源码、日志、请求响应在保存或分享前脱敏；手机号、订单号、账号标识、Token 不进产物。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库；产物含敏感信息先脱敏。

## 验收自查

- 输出逐项对得上：Java 自动化脚本 + 运行说明，缺项逐条说明原因。
- 待确认项单独列出，并写清需要谁确认什么。
- 产物无敏感信息混入；有则脱敏后重出。

## 失败与降级

- 输入缺失、权限不足或工具不可用：停下说明缺什么和下一步，不用猜测补齐；无法完成的步骤标「未执行」。

## 示例说法

> 用 Java Playwright+Midscene 落地冒烟用例
