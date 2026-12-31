#!/usr/bin/env python3
"""Validate every SKILL.md: frontmatter, taxonomy, sections, self-containment, no secrets."""
import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = ["## 怎么做", "## 护栏", "## 验收自查", "## 失败与降级", "## 示例说法"]
SECRET = re.compile(r"(?i)(password|passwd|token|secret|api[_-]?key)\s*[:=]\s*\S+")
PLACEHOLDER = re.compile(r"见下|（示例）|按流程设计功能|名称已编写|TODO|TBD")
errors = []
skills = sorted(ROOT.glob("*/*/SKILL.md"))

spec = importlib.util.spec_from_file_location("taxonomy", ROOT / "tools" / "apply_taxonomy.py")
taxonomy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(taxonomy)
expected = {}
for folder, (_big, subs) in taxonomy.TAXONOMY.items():
    for sub, slugs in subs.items():
        for slug in slugs:
            expected[slug] = (folder, _big, sub)

if len(skills) != len(expected):
    errors.append(f"skill 数量不一致: files={len(skills)} taxonomy={len(expected)}")

descriptions = {}
for path in skills:
    text = path.read_text(encoding="utf-8")
    rel = path.relative_to(ROOT)
    m = re.match(
        r"---\nname: ([a-z0-9-]+)\ndescription: (.+)\nmetadata:\n  category: (.+)\n  subcategory: (.+)\n---",
        text,
    )
    if not m:
        errors.append(f"{rel}: frontmatter 缺失或格式不对")
        continue
    name, desc, category, subcategory = m.groups()
    if name != path.parent.name:
        errors.append(f"{rel}: name 与文件夹名不一致")
    if name not in expected:
        errors.append(f"{rel}: 未出现在 TAXONOMY")
    else:
        folder, big, sub = expected[name]
        if path.parent.parent.name != folder:
            errors.append(f"{rel}: 分类目录不匹配 {folder}")
        if (category, subcategory) != (big, sub):
            errors.append(f"{rel}: metadata 不匹配 TAXONOMY ({category}/{subcategory} != {big}/{sub})")
    if desc in descriptions:
        errors.append(f"{rel}: description 与 {descriptions[desc]} 重复")
    descriptions[desc] = str(rel)
    for section in REQUIRED:
        if section not in text:
            errors.append(f"{rel}: 缺少 {section}")
    if "10-通用规范与模板/" in text:
        errors.append(f"{rel}: 仍引用安装后不可达的共享模板路径")
    if "本文件「输出模板」段" in text and "## 输出模板" not in text:
        errors.append(f"{rel}: 提到输出模板但没有内联模板")
    if PLACEHOLDER.search(text):
        errors.append(f"{rel}: 残留占位/模板文案")
    if SECRET.search(text):
        errors.append(f"{rel}: 疑似写了凭据")

catalog = ROOT / "CATALOG.md"
if catalog.exists():
    rows = re.findall(r"^\| \[", catalog.read_text(encoding="utf-8"), re.M)
    if len(rows) != len(skills):
        errors.append(f"CATALOG 行数不一致: catalog={len(rows)} files={len(skills)}")

for md in list(ROOT.glob("*.md")) + list(ROOT.glob("*/*.md")) + list(ROOT.glob("*/*/SKILL.md")):
    text = md.read_text(encoding="utf-8")
    for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
        target = target.strip().split("#", 1)[0]
        if not target or target.startswith(("http://", "https://", "mailto:", "data:")):
            continue
        if not (md.parent / target).resolve().exists():
            errors.append(f"{md.relative_to(ROOT)}: 断链 {target}")

print(f"checked {len(skills)} skills")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print("all ok")
