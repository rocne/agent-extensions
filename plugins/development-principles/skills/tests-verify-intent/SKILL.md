---
name: tests-verify-intent
description: >-
  Use when writing, editing, or reviewing tests, fixtures, or test harnesses.
metadata:
  agent-extensions.tags: principle, event
---

# Tests verify intent — never the code

- **Assertions come from the design and requirements**, never contrived to pass
  against whatever the code currently does. The code is the thing *under* test;
  it is never the source of what the test asserts. A test written green against
  the implementation launders bugs into contracts.
- **The suite evolves with every change.** New behavior ships with its test in
  the same change. The suite is never a one-shot afterthought. (Some behavior has
  no applicable test by nature — that's acceptable; every *other* applicable kind
  of test still applies.)
- **Testing hazards, hard-won — a test that doesn't bite is worse than none:**
  - **A skipping test passes without checking anything.** A required check must
    actually run; never soften a missing prerequisite into a skip.
  - **Coverage of a code path is not coverage of its inputs.** The line ran; the
    input that breaks it never did.
  - **A fixture can check nothing at all.** Prove a test bites by mutating the
    code and watching it go red — a test that stays green against broken code
    asserts nothing.
  - **Ask what your fixture/harness format structurally *cannot* express.** Whole
    classes of bug hide in the scenarios the test setup can't even represent.
  - **When something executable can settle it, that wins.** If the spec or a
    reference implementation can actually be run, its real behavior beats the
    written description whenever the two disagree.
