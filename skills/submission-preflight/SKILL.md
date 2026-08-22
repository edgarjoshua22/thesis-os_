---
name: submission-preflight
description: Final gate before submitting a thesis — checks the readiness criteria, open critical findings, author-action queue, placeholders, citation completeness, profile submission requirements, and generates the AI-use disclosure appendix. Use before submitting a manuscript, before requesting a defense date, or when a student asks whether their thesis is ready.
---

# Submission preflight

The last check. It answers one question honestly: is this ready.

## The gate

| Condition | Source |
|---|---|
| Zero open CRITICAL findings | `findings.jsonl` |
| Zero open CRITICAL author-action items | `findings.jsonl` |
| Zero placeholders, bracketed instructions, or unfilled figures and tables | `mechanical-sweeper` |
| Every citation resolves to a complete entry; every entry cited | `source-verify`, `reference-build` |
| Compliance sweep returns no CRITICAL items | `format-compliance` |
| Last two council runs opened no new CRITICAL findings | `findings.jsonl` |

Every condition reported with its evidence. **Never report the gate as met when it is not**,
and never soften a failure into a suggestion. A student who submits on a false pass finds out
in front of their panel.

That last condition is the one students argue with, and it is the one that matters most. A
review cycle that is still discovering new classes of critical problem is telling you the
manuscript has not been fully examined yet, whatever the total count is doing. Booking a
defense date on a falling total while new classes keep appearing is exactly the mistake this
system exists to prevent.

## Profile submission requirements

From the profile's `## Submission` section: file formats, naming convention, who submits to
whom, deadlines relative to the defense, binding, cover and spine specification, and required
signatures. List each as a checklist item with its status, and flag the ones with lead time —
binding, signatures, and library processing take days that students routinely fail to budget.

## Manual steps

The things no tool can do, listed explicitly:

- Updatable fields refreshed in the word processor before printing.
- Wet signatures obtained and scanned into the electronic copy.
- Any certification or clearance the profile requires.
- Personal sections written by the student: the biographical sketch and the acknowledgment are
  theirs to write and nobody else's.
- A final read of the printed copy. Print reveals layout errors that never show on screen.

## AI-use disclosure

Generate `AI_USE_APPENDIX.md` from the template, filled from the session history: which skills
touched which sections, and what they did.

Report the institution's AI policy as recorded in the profile. If it is "not recorded" or
"not checked", say so and say to check before submitting — it is a five-minute question that
can otherwise end badly.

The appendix is the student's to edit and sign. Whether it is submitted is between them and
their department; `POLICY.md` states the position.

## Output

The gate verdict, first and unambiguous. Then each failing condition with what it needs. Then
the submission checklist, the manual steps, and the lead-time warnings.

If the gate is met, say so plainly, with no hedging and no additional suggestions. The student
has done the work and is entitled to a clean answer.
