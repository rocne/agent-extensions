# development-principles

Rocne's standing development principles, packaged as **modular, cross-agent
skills** so each rule can be applied at the right moment.

The spine, in one breath: **everything has exactly one owner and a deliberate
home; every decision is principled, never arbitrary; lean on what already
exists; and prove it green in CI, not just on your machine.**

## How it works

The principles split into two groups by *how they load*:

- **Event-anchored** — each is a normal skill with a bespoke triggering
  `description`; it loads when its moment arrives (writing tests, opening a PR,
  designing a module, …).
- **Pervasive** — standing posture with no natural trigger. These are tagged
  in frontmatter and loaded every session by a hook.

| Group | Skills |
|---|---|
| Event | `intentional-placement`, `unified-io`, `deep-modules`, `leverage-what-exists`, `branch-and-pr-hygiene`, `release-and-versioning`, `ci-is-the-gate`, `tests-verify-intent` |
| Pervasive | `single-ownership`, `engineer-above-scale`, `scope-discipline`, `principled-decisions`, `surface-ambiguity`, `evidence-discipline`, `pure-representation` |

### The hook dispatcher

`hooks/dispatch.sh` is a generic, POSIX-`sh` dispatcher. On a hook event it reads
the event name from the payload, finds every skill whose frontmatter carries

```yaml
metadata:
  agent-extensions.hook: <event>
```

and injects a directive telling the agent to load and apply those skills. It has
**no hardcoded list** — the tagged skills *are* the list, derived each run.
Adding a pervasive principle is a one-line frontmatter tag; nothing else changes.

Currently the only value in use is `session-start`, wired in `hooks/hooks.json`.
The value is a hook-event name, so routing a skill to another injecting event
(e.g. `user-prompt-submit`) is a change to its value alone — provided the
dispatcher is also wired to that event.

## Cross-agent notes

The skills follow the Agent Skills open standard, so they load in Claude Code,
Codex CLI, and other conforming tools. The hook contract (JSON on stdin,
`hookSpecificOutput.additionalContext` back) is shared too, but wiring differs:

- **Claude Code** — the plugin auto-wires the hook via `hooks/hooks.json`.
- **Codex CLI** — hooks are registered in `~/.codex/config.toml` behind
  `[features] codex_hooks = true`, a one-time manual step per machine. Tracked as
  a pain point in issue #1.

## Provenance

See [`references/provenance.md`](references/provenance.md) for where these
principles came from, how they were collected, and what was deliberately left
out.

## Listing and checking

Skills carry `agent-extensions.tags` frontmatter (`principle`, plus `pervasive` or `event`). `scripts/principles.py [tag ...]` selects by tag, no hardcoded list, no counts to maintain. The `principles` skill runs it. The `pcheck` skill evaluates a change against every principle, verdict per principle cited by name. Review consumes pcheck.
