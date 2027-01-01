---
name: deep-modules
description: >-
  Use when designing a module, class, interface, API, or public surface and
  deciding what to expose versus hide.
metadata:
  agent-extensions.tags: principle, event
---

# Deep modules

Prefer a **narrow public interface over substantial hidden complexity**. The
hard machinery lives behind a small, stable surface; callers see little and
depend on less. A wide interface that leaks its internals is the anti-pattern.
