---
name: proposal-revision
description: Work through proposal defense feedback — the formal panel comments that decide whether a student may proceed to data collection. Captures every comment with attribution, dispositions each one, drives the revision of the proposal chapters, and produces the compliance matrix the panel expects at resubmission. Use after a proposal defense, title defense, or prospectus hearing, or when panel comments on a proposal need addressing.
---

# Proposal revision

The first formal gate. A panel of three to five people has read the proposal, and what they say
decides whether the student may start collecting data.

This stage has a property the others do not: **the comments are cheap to act on now and
expensive later.** A panel that questions the sample size is offering to save the student from
discovering the problem in Chapter 4. A panel that questions the setpoint justification is
offering to save them from being asked the same question at the final defense with no
opportunity left to fix it.

Treat every comment as a gift with an expiry date.

## Capture

Get every comment, attributed. Panels remember what they said, and different members care
about different things — the one who asked about statistical power will ask again.

For each: the comment verbatim, who raised it, and whether it was framed as a condition of
approval or as advice. Programmes differ, but conditions must be met before proceeding and
advice need not be, and conflating them either wastes weeks or fails a gate.

Ask for the panel's written comment sheets if they exist, and for the student's own notes if
they do not. Ask what was said that is not on any sheet — the most important comment in a
proposal defense is often an offhand one.

Record each into `findings.jsonl` with `source: panel-proposal`, `stage: proposal-defense`, the
panellist's name in `raised_by`, and `disposition: null`.

## Triage against what the study can still change

Sort the comments by what they touch, because that determines cost:

- **Design comments** — sample size, controls, duration, what is measured, the comparison. Act
  on these first and completely. After data collection begins they become permanent
  limitations, and at the final defense they become the questions with no good answer.
- **Scope comments** — what is in, what is out, what the objectives promise. Cheap now.
  Resolve them before writing another word.
- **Framing comments** — the gap statement, the justification for choices, the literature
  positioning. Moderate cost, and they compound if left.
- **Presentation comments** — formatting, structure, clarity. Cheapest. Do them, but not first.

Say this ordering out loud to the student. The instinct after a defense is to fix the
comfortable comments and defer the uncomfortable ones, and the uncomfortable ones are the
design comments.

## The hard conversations

Some proposal comments require conceding something. When a panel says the design cannot support
the claim, invoke `stats-advisor` and `data-integrity` before responding — often the honest move
is to narrow the objective now, which is far better than defending an unreachable one for eight
months.

When a comment would require resources the student does not have, that is a legitimate
`declined` or `partial` disposition, but the justification has to name the constraint honestly
and propose what the study will do instead. Panels accept constraints; they do not accept
silence.

## Revise

Drive the revision of the proposal chapters — typically introduction, literature, and
methodology. Keep methodology in future tense; this is still a proposal, and `document_type`
should say so.

Where a design comment changes what the study will do, update `THESIS_CONTEXT.md` first, then
the manuscript. The context block is what every future session reads; if it still describes the
old design, the old design comes back.

Then run `/council standard` on the revised chapters. A proposal that has just been reworked
usually acquires new internal contradictions.

## The compliance matrix

Build it from `templates/COMPLIANCE_MATRIX.md`. Every comment gets a row: the comment as given,
who raised it, the disposition, what changed, and where it is now with a section number.

Write it to `revisions/proposal-compliance-matrix.md`.

Most programmes require this at resubmission. The ones that do not still expect the student to
answer "what did you do about my comment?" for any comment, from memory, in the room. The
matrix is how they can.

Panellists read the matrix looking for their own comment first. Make each row specific enough
that they can verify it in thirty seconds.

## Gate

Before declaring the proposal revision complete:

- Every comment has a disposition. None is blank.
- Every non-`implemented` disposition has a written justification.
- Every condition of approval is `implemented` or has explicit panel agreement to something
  else.
- `THESIS_CONTEXT.md` reflects the revised design.
- A council run on the revised chapters has opened no new CRITICAL findings.

Then tell the student plainly whether they are clear to begin data collection. That is the
question this stage exists to answer.
