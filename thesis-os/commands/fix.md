---
description: Apply the mechanically-resolvable findings to the manuscript, safely versioned
argument-hint: "[finding IDs, or blank for all applicable]"
---

Invoke the `revision-execute` skill for: $ARGUMENTS

Safety is not optional: work on a copy, inventory embedded media before editing, write to a
new version file, validate the output opens with its media intact, and keep every previous
version. If validation fails, discard the output and produce an edit list instead.

Apply only findings with `owner: os`. Anything that changes a technical claim, a number, or a
conclusion gets drafted and shown, not applied.

Order matters: global mechanical passes, then structural fixes, then local edits, then
insertions.

Log everything to `council/edit_run_<N>.md` and commit.
