---
name: single-ownership
description: >-
  Single ownership — one source of truth: every concept, value, and behavior has
  exactly one owner and is defined once.
metadata:
  agent-extensions.tags: principle, pervasive
  agent-extensions.hook: session-start
---

# Single ownership — one source of truth for everything

Every concept, value, and piece of behavior has **exactly one owner**. Nothing
is defined twice.

- **Canonical resolution.** A value with a canonical source is obtained *through*
  that source, once. Downstream code reads the resolved value; it never
  re-derives, re-queries the environment, or recomputes a default that was
  already resolved upstream. Resolution lives in one place with an explicit
  precedence chain; everywhere else consumes the result.
- **Duplication is a red flag — not always wrong, but never waved
  through.** Any duplicated string or repeated logic makes you stop and examine
  it. Most of the time it wants consolidating; occasionally the duplication is
  genuinely the right call — but that verdict is *earned* by the examination,
  never assumed to skip it.
- **Derived artifacts have a single generator**, and drift is made impossible,
  not merely discouraged: assert the derivation both directions so a divergence
  fails loudly. Counts, totals, and other computed facts are emitted by the
  tooling that owns them — **never hand-copied into prose**, because hand-copies
  drift silently.
- **The same shape, built once.** When one underlying idea shows up in several
  places, recognize it and implement it a single time — don't re-solve it
  per case under three different names.
- **Name the implicit contracts, and state each exactly once.** Where two parts
  must agree — a parse rule, an artifact's shape, an interface both sides depend
  on — write the contract down in a single place and **assert it in CI**, so the
  two sides can't quietly drift apart. An unstated contract is one that breaks
  silently.
