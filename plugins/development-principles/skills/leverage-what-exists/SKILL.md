---
name: leverage-what-exists
description: >-
  Use before building anything non-trivial from scratch — to first check whether
  a maintained library, tool, or built-in language feature already solves the
  problem, instead of assuming you have to build it. Also when adding a
  dependency, following or breaking an ecosystem convention, or deciding whether
  to pull shared code out into one place.
metadata:
  agent-extensions.tags: principle, event
---

# Leverage what already exists

Defer maintenance outward; don't reinvent.

- **Check before you build.** Before writing anything non-trivial, look for an
  existing solution — a maintained library, a tool, a built-in language or
  ecosystem feature. You can't prefer a library you never checked for; the point
  is to compare against what *actually* exists, not only what you happen to
  already know about.
- **Prefer tried-and-true, actively-maintained third-party libraries over
  building it yourself** — but avoid abandoned libraries near end-of-life.
- **Follow the established conventions** of the language and its ecosystem, even
  the unintuitive ones. The house style is the community's style first.
- **Wait for the third case.** Don't pull code into a shared abstraction or
  library until a genuine third use appears. Sharing too early couples things
  that only looked alike.
