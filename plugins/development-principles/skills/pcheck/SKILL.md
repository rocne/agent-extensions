---
name: pcheck
description: Check a change against every development principle. Use in review, before merge, or when asked whether work follows the principles.
---

# Pcheck

Evaluate the change against every principle, not the ones that come to mind.

1. Enumerate principles per the principles skill. No hardcoded list.
2. Read each principle skill in full before judging. Skimming descriptions is not a check.
3. For each principle give one verdict: pass, finding, or not applicable with reason.
4. Findings cite principle by name, file and line, and the smallest fix. Convenience representation, duplicated ownership, and unproven claims are findings, not style nits.
5. A principle with no verdict is a failed check. Report the count checked.
6. Reviewer runs pcheck independently of the author. Author self-pcheck is evidence, not verification.

Enumerate principles with the selector script located per the principles
skill, relative to the plugin root. Do not maintain a list in this file.
