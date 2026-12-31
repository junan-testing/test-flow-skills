# UI自动化-移动端

大分类：UI 自动化。本目录按小分类分组，每条一句话说明干什么。

## iOS 方案

| Skill | 干什么 |
|---|---|
| [appium-ios-scheme](appium-ios-scheme/SKILL.md)（Appium 方案（iOS 端）） | iOS App UI 自动化选 Appium 方案时使用；Android 用 appium-android-scheme，平台未指定先确认 |
| [maestro-ios-scheme](maestro-ios-scheme/SKILL.md)（Maestro 方案（iOS 端）） | iOS 冒烟/回归选 Maestro 方案时使用（子 Skill：maestro-flow-author 编写、maestro-run 执行、maestro-report 报告） |

## Maestro 子 Skill

| Skill | 干什么 |
|---|---|
| [maestro-flow-author](maestro-flow-author/SKILL.md)（Maestro 流程编写） | 需要编写 Maestro YAML 流程时 |
| [maestro-run](maestro-run/SKILL.md)（Maestro 执行） | 已有 Maestro 流程，需要执行时 |
| [maestro-report](maestro-report/SKILL.md)（Maestro 报告） | Maestro 执行完，需要生成报告时 |

## Android 方案与子 Skill

| Skill | 干什么 |
|---|---|
| [appium-android-scheme](appium-android-scheme/SKILL.md)（Appium 方案（Android 端）） | Android App UI 自动化选 Appium 方案时使用；iOS 用 appium-ios-scheme，平台未指定先确认 |
| [appium-android-capture-generate](appium-android-capture-generate/SKILL.md)（Appium Android 抓取生成） | 需要抓取 Android 页面结构并生成 Appium 用例时 |
| [appium-android-run-pytest](appium-android-run-pytest/SKILL.md)（Appium Android 执行（pytest）） | 已有 Android Appium 脚本，需要用 pytest 执行时 |
| [appium-android-analyze-report](appium-android-analyze-report/SKILL.md)（Appium Android 结果分析） | Android 自动化执行完，需要分析结果并生成报告时 |
