---
name: council-triage
description: Fold a council run into the findings ledger — assign stable IDs, deduplicate across seats and against open findings, detect regressions and late-arriving critical classes, apply author-directive supersession, and re-render the state file and readiness gate. Use immediately after any council run, or when the ledger and the manuscript have drifted apart.
---

# Council triage

The council produces prose. The ledger holds objects. This skill is the conversion, and it is
where the system's memory actually lives.

## Steps

**1. Parse every finding.** From each seat's output, extract severity, location, quote,
finding, action, and owner. Drop anything at MAJOR or above with no quoted passage — the quote
rule is what keeps the council honest, and a finding that skipped it is not reportable.

**2. Match against open findings.** For each parsed finding, look for an existing one at the
same location describing the same defect. Wording will differ; the defect is what matters.

- Match against an `open` or `author-action` finding: append this run to `recurrences`. Do not
  create a new ID. A long recurrence list is a signal in itself — it means the item keeps
  being reported and never fixed.
- Match against a `fixed` finding: set status to `regressed` and keep the ID. Report
  regressions loudly and separately. A regression means an edit undid an earlier fix, which
  usually means the edit was applied to the wrong version.
- No match: assign the next `F-####` and open it.

**3. Deduplicate across seats.** Several seats finding the same defect from different angles
is one finding, recorded once, listing every seat that flagged it. The multiplicity is
evidence of severity — record it in the finding, do not record it as three findings.

**4. Apply directives.** For each open finding, check `DIRECTIVES.md`. Where a directive
covers it, set `status: superseded` and `superseded_by`. Apply the limit: a directive cannot
supersede a factual error, a broken citation, an undefined analysis, a contradiction between
two numbers, a missing reference entry, or an ethics obligation. Those stay open, and say so.

**5. Classify ownership.** `os` if the fix is mechanical and needs no new information.
`author` if it needs data, a decision, a measurement, or a human act. Ownership decides
whether `revision-execute` can touch it, and misclassifying an author item as mechanical means
it silently never gets done.

**6. Detect late-arriving classes.** Compare the themes of this run's new CRITICAL findings
against every previous run. A CRITICAL theme appearing for the first time after run 2 is
reported prominently: the review is still discovering whole classes of problem, so the
manuscript is not converging, whatever the total count is doing.

**7. Re-render.** Rewrite `THESIS_STATE.md` from the ledger. Recompute the readiness gate.
Rebuild the author-action queue with the age of every item in cycles, and call out anything
older than two.

**8. Commit.** Commit the ledger, the state file, and the run file with a message naming the
run number and the counts.

## Report

Lead with the three convergence numbers: closed, recurred, newly opened at CRITICAL. Then
regressions, then the author-action queue with ages, then the readiness gate, then the tiered
action plan.

If the gate is met, say so plainly. That is a real result and the student has earned hearing
it without hedging.

If new critical classes appeared, say that the manuscript is not converging and that a defense
date is premature. Say it directly. The whole reason this system tracks convergence is that
the alternative is a student who feels productive across nine review cycles and does not
notice that the ninth one found as many new problems as the first.
