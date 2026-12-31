---
name: maestro-flow-author
description: 需要编写 Maestro YAML 流程时使用
metadata:
  category: UI 自动化
  subcategory: Maestro 子 Skill
---

# Maestro 流程编写

- 分类：UI 自动化 / Maestro 子 Skill
- 输入：冒烟流程说明、App 信息
- 输出：Maestro YAML 流程文件

## 怎么做

1. 写最小 YAML：appId、launchApp、tapOn/inputText/assertVisible/takeScreenshot
2. 定位优先 testID，其次文案；凭据用 ${ENV} 环境变量
3. 一条流程只验一个主路径，保持短小；本地先跑通一条再批量生成
4. 确认设备/模拟器与 Maestro 运行前提（Java 版本按实际版本核实）

## 护栏

- 文案定位为主；流程里不写真实账号密码。
- 不编造未提供的信息；读不到、没确认的写“待确认”，并说明需要什么才能确认。
- 截图、页面源码、日志、请求响应在保存或分享前脱敏；手机号、订单号、账号标识、Token 不进产物。
- 账号、Token、密码只走环境变量或工具自身配置，绝不写进 Skill、脚本和仓库；产物含敏感信息先脱敏。

## 验收自查

- YAML 可被 Maestro 解析；appId/launchApp/步骤/断言齐全。
- 凭据用环境变量；文案定位风险已标注。
- 本地冒烟运行结果已记录或明确未跑。

## 失败与降级

- 生成工具不可用或模板缺失：明确标注未生成/仅交文本，不用文本冒充文件；校验失败先修复再交付。

## 示例说法

> 写一条 Maestro 登录冒烟流程
