---
name: unified-io
description: >-
  Use when designing or building a program's input/output surface — CLI flags,
  stdout/stderr, logging, diagnostics, error reporting, machine-readable output,
  quiet or color modes.
metadata:
  agent-extensions.tags: principle, event
---

# Unified, consistent, ergonomic I/O

All input flows through **one interface**; all output through **one owner**, in
one consistent style. The surface a user touches should feel like one hand made
it.

- One component owns the output streams. Everything else *returns data* —
  diagnostics and warnings included — and lets the owner render it.
- This is what makes cross-cutting concerns (machine-readable output, quiet
  mode, color, stripping) **structural** instead of bolted on after the fact.
- **Ergonomic consistency is a first-class goal**, not a finishing polish: the
  same flag means the same thing everywhere, output and errors share one shape,
  and behavior is predictable across the whole surface. Excellent and consistent
  beats minimal.
- **Surface every problem at once.** When input carries several errors, collect
  them and report them in a single pass, so the fixer addresses everything
  together instead of rerunning to discover the next one. (Short-circuit only to
  suppress cascades from a single root — don't pile "not a number" and "must be
  positive" onto the same field.)
