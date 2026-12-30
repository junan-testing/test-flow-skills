#!/usr/bin/env python3
"""Install skills from this repo into an agent skills directory.

Examples:
  python3 tools/install.py --list
  python3 tools/install.py --skill har-to-api-doc --dest ~/.claude/skills
  python3 tools/install.py --category 03-接口测试 --dest ~/.claude/skills
  python3 tools/install.py --all --dest ~/.agents/skills
Skills are copied flat (one folder per skill) as most agents expect
<skills-dir>/<skill-name>/SKILL.md.
"""
import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def all_skills():
    return sorted(p.parent for p in ROOT.glob("*/*/SKILL.md"))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--list", action="store_true", help="list categories and skills")
    ap.add_argument("--skill", action="append", default=[], help="skill folder name (repeatable)")
    ap.add_argument("--category", action="append", default=[], help="category folder name (repeatable)")
    ap.add_argument("--all", action="store_true", help="install every skill")
    ap.add_argument("--dest", help="target skills directory, e.g. ~/.claude/skills")
    ap.add_argument("--force", action="store_true", help="overwrite existing skill folders")
    args = ap.parse_args()

    skills = all_skills()
    if args.list:
        current = None
        for s in skills:
            if s.parent.name != current:
                current = s.parent.name
                print(f"\n{current}")
            print(f"  {s.name}")
        print(f"\n{len(skills)} skills")
        return 0

    chosen = []
    if args.all:
        chosen = skills
    chosen += [s for s in skills if s.name in args.skill]
    chosen += [s for s in skills if s.parent.name in args.category]
    chosen = sorted(set(chosen))
    if not chosen:
        print("nothing selected: use --list, --skill, --category or --all", file=sys.stderr)
        return 2
    if not args.dest:
        print("--dest is required when installing", file=sys.stderr)
        return 2
    dest = Path(args.dest).expanduser()
    dest.mkdir(parents=True, exist_ok=True)
    names = [s.name for s in chosen]
    dupes = {n for n in names if names.count(n) > 1}
    if dupes:
        print(f"duplicate skill names selected: {sorted(dupes)}", file=sys.stderr)
        return 2
    for s in chosen:
        target = dest / s.name
        if target.exists():
            if not args.force:
                print(f"skip (exists, use --force): {target}")
                continue
            shutil.rmtree(target)
        shutil.copytree(s, target)
        print(f"installed {s.parent.name}/{s.name} -> {target}")
    print("done. Restart your agent so it re-reads the skill list.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
