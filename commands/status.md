---
description: Where the thesis stands — readiness gate, open findings, author-action queue, convergence
argument-hint: ""
---

Read `findings.jsonl`, `DIRECTIVES.md`, `THESIS_CONTEXT.md`, and the manuscript folder.
Re-render `THESIS_STATE.md` from the ledger — never read it as the source of truth, since it
is a rendered file and can drift.

Report, in this order:

1. The readiness gate, condition by condition, with the number that decides each.
2. Open CRITICAL findings.
3. The author-action queue with the age of every item in review cycles. Call out anything
   older than two cycles by name — these are the items that disappear.
4. Convergence: new CRITICAL findings opened per run. Say plainly whether the manuscript is
   converging.
5. The two or three commands that make sense right now, and why.

Verify the ledger against the manuscript rather than trusting it. If the ledger says findings
are open but the manuscript no longer contains them, or the reverse, say the ledger has
drifted and offer to re-triage.

Finish by rebuilding the dashboard with `thesis-dashboard`.
