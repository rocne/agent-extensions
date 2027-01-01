---
name: ci-is-the-gate
description: >-
  Use when setting up or changing CI/CD, release pipelines, or build/publish
  automation, or when migrating or deleting anything.
metadata:
  agent-extensions.tags: principle, event
---

# Develop with CI/CD — the pipeline is the gate

- **Green CI on the PR, on real runners, across every shipped platform, is the
  done-gate.** Local runs (driving the real artifact) *supplement* verification;
  they never substitute for it. "It worked once on my machine" is not evidence.
- **Wire the pipeline early** and exercise it from day one via dry-run/snapshot
  modes that need no secrets — don't assemble release machinery at the end.
- **Dependency edges must gate what they actually gate.** Testing, publishing,
  and releasing are different concerns; secrets gate publishing, not wiring.
  Gating CI wiring behind product completeness is backwards.
- **Deletion is the last step.** In any migration, nothing is deleted until its
  replacement is live and verified green. Order it **build → wire → verify →
  then delete**, so every intermediate state is at least as good as the start and
  the deletion is a no-risk cleanup, never a leap.
