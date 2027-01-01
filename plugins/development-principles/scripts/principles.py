#!/usr/bin/env python3
"""Select development-principle skills by tag. No hardcoded list.

Tags live in SKILL.md frontmatter:
  metadata:
    agent-extensions.tags: principle, pervasive
    agent-extensions.hook: session-start   (pervasive loading, existing)

Usage: principles.py [tag ...]   default tag: principle
Prints name, tags, first description sentence per selected skill.
"""
import pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent / "skills"
want = set(sys.argv[1:]) or {"principle"}
for skill in sorted(root.glob("*/SKILL.md")):
    text = skill.read_text()
    fm = text.split("---", 2)[1] if text.startswith("---") else ""
    tags = set()
    m = re.search(r"agent-extensions\.tags:\s*(.+)", fm)
    if m:
        tags = {t.strip() for t in m.group(1).split(",")}
    if "agent-extensions.hook: session-start" in fm:
        tags.add("pervasive")
    if not want <= tags:
        continue
    name = re.search(r"^name:\s*(.+)", fm, re.M)
    desc = re.search(r"^description:\s*>?-?\s*\n?\s*(.+)", fm, re.M)
    print(f"{name.group(1).strip() if name else skill.parent.name}\t{','.join(sorted(tags))}\t{desc.group(1).strip() if desc else ''}")
