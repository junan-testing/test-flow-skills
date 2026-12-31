#!/usr/bin/env python3
"""Apply big/small category taxonomy: frontmatter metadata, grouped
category READMEs and CATALOG.md. Run after generate_skills.py."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# folder -> (big category, {subcategory: [slugs]})
TAXONOMY = {
 "01-需求输入与分析": ("需求与用例", {
   "原型读取": ["read-figma-prototype","read-lanhu-prototype","read-axure-prototype","read-modao-prototype"],
   "文档与代码读取": ["read-feishu-requirement","read-office-requirement","code-to-requirement-doc"],
   "需求分析与评审": ["requirement-analysis","requirement-review-test-view"]}),
 "02-用例生成与评审": ("需求与用例", {
   "测试点与用例生成": ["generate-test-points","generate-xmind-cases","generate-excel-cases","playwright-doc-to-cases"],
   "用例评审": ["test-case-review"]}),
 "03-接口测试": ("接口测试", {
   "读取与生成接口文档": ["read-swagger-api-doc","read-yapi-api-doc","code-to-api-doc","har-to-api-doc"],
   "生成接口用例与脚本": ["generate-api-cases-from-doc","generate-jmeter-script","generate-postman-collection"]}),
 "04-接口自动化": ("接口自动化", {
   "接口信息与图谱": ["scan-source-api-doc","api-graph-build"],
   "计划、生成、执行与诊断": ["api-test-plan","api-case-to-pytest","api-execute-allure-report","api-failure-analysis"]}),
 "05-UI自动化-Web": ("UI 自动化", {
   "Web 方案总览": ["playwright-test-cli","playwright-codegen-to-script","java-playwright-midscene","playwright-cli-midscene-scheme","playwright-cli-skills-scheme","browser-use-skills-scheme","midscene-js-skill-scheme-web"],
   "Playwright CLI 子 Skill": ["playwright-cli-docs-to-json","playwright-cli-run-steps","json-case-to-excel"],
   "Browser-use 子 Skill": ["browser-use","browser-use-case-runner"],
   "Midscene 子 Skill": ["midscene-req-to-cases","midscene-run-web-cases","midscene-ui-test-report"]}),
 "06-UI自动化-移动端": ("UI 自动化", {
   "iOS 方案": ["appium-ios-scheme","maestro-ios-scheme"],
   "Maestro 子 Skill": ["maestro-flow-author","maestro-run","maestro-report"],
   "Android 方案与子 Skill": ["appium-android-scheme","appium-android-capture-generate","appium-android-run-pytest","appium-android-analyze-report"]}),
 "06b-UI自动化-其他端": ("UI 自动化", {
   "小程序": ["miniprogram-automator-scheme"],
   "Windows 桌面（Pywinauto）": ["pywinauto-scheme","pywinauto-capture-generate","pywinauto-runner","pywinauto-analyze-report"],
   "桌面视觉（Midscene）": ["midscene-js-skill-scheme-desktop","midscene-desktop-req-to-cases","midscene-run-desktop-cases"],
   "鸿蒙": ["hypium-hdc-scheme"]}),
 "07-性能测试": ("性能测试", {
   "需求与计划": ["clarify-perf-requirement","generate-perf-plan"],
   "数据与环境准备": ["perf-data-prep","perf-env-readiness"],
   "脚本、执行与分析": ["perf-jmeter-script","perf-result-analysis","perf-bottleneck-correlation"]}),
 "08-执行回归与缺陷": ("执行与缺陷", {
   "代码变更与风险": ["code-change-regression-list","code-case-early-bug-check","scan-source-dev-risk"],
   "测试数据与文档生成": ["test-data-generation","code-to-business-flowchart","playwright-operation-manual"],
   "缺陷管理与质量统计": ["submit-bug-tapd","submit-bug-zentao","submit-bug-jira","bug-statistics-analysis"]}),
 "09-知识库检索": ("知识库", {
   "笔记检索": ["obsidian-search","notion-search-read"]}),
}

def parse(path):
    text = path.read_text(encoding="utf-8")
    title = re.search(r"^# (.+)$", text, re.M).group(1)
    desc = re.search(r"^description: (.+)$", text, re.M).group(1)
    return text, title, desc

def main():
    expected = sum(len(slugs) for _big, subs in TAXONOMY.values() for slugs in subs.values())
    catalog = ["# Skill 目录（CATALOG）", "",
        f"{expected} 个 Skill，按大分类 → 小分类排列。每个 Skill 一个文件夹，内含 `SKILL.md`。",
        "安装方法见 [README](README.md#快速开始)。", ""]
    total = 0
    for folder, (big, subs) in TAXONOMY.items():
        cat_dir = ROOT / folder
        index = [f"# {folder[3:]}", "", f"大分类：{big}。本目录按小分类分组，每条一句话说明干什么。", ""]
        catalog += [f"## {big} · {folder}", ""]
        for sub, slugs in subs.items():
            index += [f"## {sub}", "", "| Skill | 干什么 |", "|---|---|"]
            catalog += [f"### {sub}", "", "| Skill | 干什么 | 路径 |", "|---|---|---|"]
            for slug in slugs:
                path = cat_dir / slug / "SKILL.md"
                text, title, desc = parse(path)
                # frontmatter metadata + category line (idempotent)
                text = re.sub(r"\nmetadata:\n(?:  .+\n)+", "\n", text)
                text = text.replace("\n---\n\n# ", f"\nmetadata:\n  category: {big}\n  subcategory: {sub}\n---\n\n# ", 1)
                text = re.sub(r"- 分类：.+\n", "", text)
                text = text.replace("- 输入：", f"- 分类：{big} / {sub}\n- 输入：", 1)
                path.write_text(text, encoding="utf-8")
                short = desc[:-2] if desc.endswith("时使用") else desc
                index.append(f"| [{slug}]({slug}/SKILL.md)（{title}） | {short} |")
                catalog.append(f"| [{slug}]({folder}/{slug}/SKILL.md) | {title}：{short} | `{folder}/{slug}/` |")
                total += 1
            index.append("")
            catalog.append("")
        (cat_dir / "README.md").write_text("\n".join(index), encoding="utf-8")
    (ROOT / "CATALOG.md").write_text("\n".join(catalog), encoding="utf-8")
    print(f"taxonomy applied: {total} skills")
    assert total == expected, (total, expected)

if __name__ == "__main__":
    main()
