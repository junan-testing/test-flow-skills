#!/usr/bin/env python3
"""Validate every SKILL.md: frontmatter, required sections, no secrets."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = ["## 怎么做", "## 护栏", "## 验收自查", "## 示例说法"]
SECRET = re.compile(r"(?i)(password|passwd|token|secret|api[_-]?key)\s*[:=]\s*\S+")
errors = []
skills = sorted(ROOT.glob("*/*/SKILL.md"))
for path in skills:
    text = path.read_text(encoding="utf-8")
    rel = path.relative_to(ROOT)
    m = re.match(r"---\nname: ([a-z0-9-]+)\ndescription: (.+)\nmetadata:\n  category: (.+)\n  subcategory: (.+)\n---", text)
    if not m:
        errors.append(f"{rel}: frontmatter 缺失或格式不对")
        continue
    if m.group(1) != path.parent.name:
        errors.append(f"{rel}: name 与文件夹名不一致")
    for section in REQUIRED:
        if section not in text:
            errors.append(f"{rel}: 缺少 {section}")
    if SECRET.search(text):
        errors.append(f"{rel}: 疑似写了凭据")
print(f"checked {len(skills)} skills")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print("all ok")
