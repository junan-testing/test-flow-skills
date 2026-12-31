# 性能测试

大分类：性能测试。本目录按小分类分组，每条一句话说明干什么。

## 需求与计划

| Skill | 干什么 |
|---|---|
| [clarify-perf-requirement](clarify-perf-requirement/SKILL.md)（澄清压测需求） | 压测前需求含糊，需要把指标与场景问清时 |
| [generate-perf-plan](generate-perf-plan/SKILL.md)（生成性能测试计划） | 已有澄清表，需要写性能测试计划时 |

## 数据与环境准备

| Skill | 干什么 |
|---|---|
| [perf-data-prep](perf-data-prep/SKILL.md)（性能测试数据准备） | 压测需要批量造数据时 |
| [perf-env-readiness](perf-env-readiness/SKILL.md)（压测环境与数据就绪校验） | 开压前需要检查环境与数据是否就绪时 |

## 脚本、执行与分析

| Skill | 干什么 |
|---|---|
| [perf-jmeter-script](perf-jmeter-script/SKILL.md)（生成压测 JMeter 脚本） | 正式性能压测需要 JMeter 脚本（阶梯加压、参数化、监控）时使用；接口功能串联用 generate-jmeter-script |
| [perf-result-analysis](perf-result-analysis/SKILL.md)（压测结果分析） | 压测跑完，需要分析 JTL/报告得出结论时 |
| [perf-bottleneck-correlation](perf-bottleneck-correlation/SKILL.md)（性能指标关联定位瓶颈） | 需要结合监控定位性能瓶颈时 |
