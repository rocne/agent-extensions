---
name: principles
description: List the development principles. Use when asked what the principles are, to enumerate them, or before a principles check.
---

# Principles

Enumerate, never recall from memory. The list is derived:

1. Read every `SKILL.md` under the development-principles skills directory.
2. For each, take `name` and the first sentence of `description`.
3. Classify: pervasive if frontmatter carries `agent-extensions.hook: session-start`, else event-anchored.
4. Present name, class, one-line claim. Count them. If README count disagrees, flag it.

## Locating the selector

Programmatic, relative to self. This skill file lives at
<plugin>/skills/principles/SKILL.md. The selector is
<plugin>/scripts/principles.py, two directories up from this file.
Run it with tag arguments, for example principles.py principle pervasive.
If the harness does not reveal this file path, search installed skills
directories for a pure-representation/SKILL.md sibling, then resolve
../../scripts/principles.py from it. Never hardcode an install path.
