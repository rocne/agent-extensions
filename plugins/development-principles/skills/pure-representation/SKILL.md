---
name: pure-representation
description: Represent modules, data, and concepts by their pure, elegant form, never by convenience. Use when designing types, schemas, APIs, module boundaries, state, or naming; when a shape is chosen because it is easy to serialize, query, render, or patch; or when special cases accumulate around a representation.
metadata:
  agent-extensions.tags: principle, pervasive
  agent-extensions.hook: session-start
---

# Pure Representation

A representation is a claim about what a thing is. Choose the claim that is true, then make convenience layers adapt to it. Never let convenience choose the claim.

## Rule

Modules, data, and concepts are represented in their pure and elegant form. Not the form that is easiest to store, send, render, test, or patch today.

## Tests

- Name test: the name says what it is, not how it is used. `CardInstance`, not `TradeRow`.
- Invariant test: illegal states are unrepresentable, or rejected at one boundary. If every caller must remember a rule, the representation is wrong.
- Special-case test: a new case should fit the form or change the form. It should not add a flag, a nullable field, or an `if` at every use site.
- Removal test: delete the convenience layer (cache, DTO, view model, denormalized copy). The core still makes sense alone.
- Symmetry test: operations that are inverses in the domain are inverses in the code. Mint and void, offer and withdraw, heard and owned stay distinct tracks if they are distinct facts.
- Time test: facts that happened are immutable events. Current state is a projection. Do not overwrite history to make a query easy.

## Smells of convenience representation

- Boolean flags encoding a state machine.
- Nullable fields encoding variants.
- One type serving storage, wire, domain, and UI because mapping felt like work.
- Denormalized copies with no single owner and no rebuild path.
- Stringly typed enums, units, ids, or dates.
- A module boundary drawn around a framework, a table, or a screen instead of a concept.
- Convenience methods on a core type that only one caller needs.
- Comments explaining why the shape does not mean what it looks like.

## Practice

1. State the concept in one sentence without naming technology.
2. List its invariants. Encode them in the type, schema, or module boundary.
3. Put convenience at the edge: adapters, projections, DTOs, caches. Mark them derived and rebuildable.
4. When convenience fights purity, purity wins in the core and convenience pays the mapping cost at the edge.
5. If the pure form is genuinely unclear, say so and record the open question. Do not silently ship the convenient form as if it were the concept.

## Relationship to neighboring principles

Deep modules hide complexity behind a simple interface. Single ownership gives each fact one owner. Intentional placement puts code where it belongs. Pure representation decides what the thing is before any of those apply.
