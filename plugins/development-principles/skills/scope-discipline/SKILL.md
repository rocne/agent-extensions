---
name: scope-discipline
description: >-
  Scope discipline — build only what the task needs, leave open questions open,
  and prefer reversible, door-opening choices.
metadata:
  agent-extensions.tags: principle, pervasive
  agent-extensions.hook: session-start
---

# Scope discipline — build only what the task needs

- No unrequested refactors, abstractions, or features. **Don't design for
  hypothetical future requirements.** Do the simplest thing that works well.
- **Validate at the boundaries**, not everywhere uniformly.
- **Leave open questions open.** A deliberately-unresolved decision is designed
  *so it can be decided later* — it is not closed as a side effect of being
  thorough. Record it where open questions live.
- **When it's an either-or with no clear winner, lean hard toward the option
  that keeps doors open.** Reversibility and optionality are not tie-breakers of
  last resort — they usually decide. A walk-back-able choice can be revisited for
  free; one that forecloses options cannot. Prefer the path that preserves the
  most future freedom, and only pay to close a door when the closing itself buys
  something real.
- **"Not now" is four different things** — say which, because conflating them
  loses information a future implementer needs:
  1. **Deferred** — committed, just later.
  2. **Speculative** — may become real, may never; genuine uncertainty about
     whether it belongs at all.
  3. **Hard-excluded** — a permanent constraint, not a schedule.
  4. **Spun out** — it belongs, but as its *own* project or effort, not inside
     this one. It leaves the current scope because it graduates into a separate
     thing, not because it was judged unworthy — a distinction worth keeping in
     the record.
- **Hold the long-term shape loosely.** Keep the future path open with cheap
  early choices, but don't build for it today.
