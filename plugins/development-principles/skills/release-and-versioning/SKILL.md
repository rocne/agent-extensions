---
name: release-and-versioning
description: >-
  Use when setting up releases, choosing a version number, writing a commit or
  merge title that release automation will read, or making a breaking change.
metadata:
  agent-extensions.tags: principle, event
---

# Release & versioning

- **Machine-readable titles drive the release.** When merging collapses a branch
  into a single commit on the main branch (git's squash-merge, or the equivalent)
  and uses the merge title (git's pull-request title, or the equivalent) as that
  commit's subject, release automation reads that subject to compute the version
  bump and the changelog entry. Use a structured, machine-readable title
  format (for example, Conventional Commits). A malformed or mis-typed title
  silently drops the change from the release — so the format has to be
  *enforced*, not left to habit. The reliable way to enforce it is an automated
  check on the title (this is what the `ci-is-the-gate` skill is about); if no
  such check exists yet, adding one is part of doing this properly.
- **The version is derived, not chosen** — computed from the *kinds* of change
  since the last release (a fix, a feature, a breaking change), not hand-picked.
- **Pre-1.0: break cleanly.** Before the first stable release, breaking changes
  land with no aliases, shims, or deprecation cycles — just marked as breaking so
  the changelog carries the callout. Compatibility machinery for a tool with no
  external users is pure cost. Crossing to 1.0 is a **deliberate act**, guarded
  so ordinary work can't drift across it; the stance is re-examined *at* 1.0.
