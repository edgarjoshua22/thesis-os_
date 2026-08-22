---
name: final-revision
description: Work through final defense feedback — the last set of panel comments before the manuscript is signed and submitted. Captures every comment with attribution, dispositions each one, drives the revision of the full manuscript, produces the compliance matrix the panel signs off against, and runs the submission gate. Use after a final defense or oral examination, or when post-defense revisions need completing before signatures.
---

# Final revision

The last gate. The panel has heard the defense, the outcome is decided, and what remains is a
list of revisions that stand between the student and signatures.

The mood here is different from the proposal stage. The student is exhausted, the result is
already known, and the temptation is to do the minimum. That temptation is a trap for one
reason: **the approval page is signed against the revised manuscript, and a panellist who does
not find their comment addressed can withhold a signature.** Signatures have a queue, the queue
has a deadline, and the deadline is usually clearance.

## Capture

Get every comment, attributed, verbatim, and immediately — memory of a defense decays fast and
the student has just been through two hours of concentrated stress.

For each: what was said, who said it, and whether it was a required revision or an observation.
Ask specifically for anything the chair summarised at the end; that summary is normally the
authoritative list.

Chase the written comment sheets. Most panels produce them and most students forget to collect
them. If a panellist gave comments verbally only, the student should confirm their
understanding in writing before revising — a two-line message asking "I understood your comment
as X, is that right?" prevents an entire wasted revision cycle.

Record each into `findings.jsonl` with `source: panel-final`, `stage: final-defense`, the
panellist's name in `raised_by`, and `disposition: null`.

## What can and cannot still change

Be honest with the student about this, because it determines every disposition.

**Cannot change:** the data. The study is over. A comment that would require re-running the
trial cannot be implemented, and pretending otherwise wastes weeks.

**Can change, and must:** how the data are presented, interpreted, bounded, and concluded from.
A comment that a claim overreaches is almost always implementable, because the fix is narrowing
the claim rather than getting more data.

**Can change:** analysis of existing data, additional descriptive statistics, additional
figures from data already collected, restructured discussion, expanded limitations, formatting.

So when a comment cannot be implemented as stated, the disposition is rarely `declined`. It is
usually `addressed-differently`: the concern was valid, the data cannot answer it, and the
manuscript now says so explicitly in the limitations and bounds every affected claim. Panels
accept this readily — it is what they were asking for.

Invoke `stats-advisor` and `data-integrity` where a comment touches what the data can support.
The replacement wording they produce is usually the whole fix.

## Revise the full manuscript

Every chapter is in scope now, and comments interact. A narrowed conclusion in Chapter 5 needs
the abstract updated, the objectives checked, and any claim in Chapter 4 that reached further
brought into line. Invoke `revision-execute` for the mechanical work and check the traceability
with a cohesion pass.

Watch for the two failures that come up repeatedly at this stage:

**A caveat added in one place only.** If a comment says a claim overreaches, the caveat belongs
at every location the claim appears, not solely in the limitations section. A limitations
section that concedes what the body still asserts is not a concession.

**The abstract left behind.** It is written early, revised last, and frequently still carries
the old, wider claim after Chapter 5 has been narrowed. Check it explicitly against the revised
conclusions every time.

## The compliance matrix

Build it from `templates/COMPLIANCE_MATRIX.md` and write it to
`revisions/final-compliance-matrix.md`.

This is the document that circulates with the manuscript for signatures. Panellists find their
own comment, read across the row, and decide. Make each row verifiable in thirty seconds: the
comment as they said it, what changed, and the exact section where it now lives.

For anything not implemented as asked, put the justification in the row itself, not in a
footnote. A panellist reading a `declined` row should find the reason without having to look
elsewhere, and the reason should be one they can accept.

## Then the gate

Run `/preflight`. It blocks while any academe comment lacks a disposition, and that is
deliberate — an undispositioned panel comment at this stage is an unsigned approval page
waiting to happen.

Then work the submission checklist from the profile, and front-load the items with lead time.
These are what actually delay graduation:

- Wet signatures obtained from every signatory, in the order the department requires, and
  scanned into the electronic copy.
- Updatable fields refreshed in the word processor before printing. An unrefreshed table of
  contents in a bound manuscript is not recoverable.
- Binding, cover, and spine to specification. Binderies have queues.
- Any certification or clearance the profile requires.
- Library or repository routing, which is usually not something the student does directly.

Tell them the sequence and the lead times together. A student who learns about the bindery
queue two days before clearance closes has a problem no revision skill can solve.

## Close it out

When the gate passes and the matrix is complete, say so plainly and without adding further
suggestions. The work is finished. Archive the ledger, the matrix, and the final manuscript
version, and commit.

Then tell them to write the acknowledgment themselves. It is the one page of a thesis that
should not be assisted, and it is the page they will reread in ten years.
