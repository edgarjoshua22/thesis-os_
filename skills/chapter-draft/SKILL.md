---
name: chapter-draft
description: Draft a thesis section against the active school profile, using only verified sources and the student's own material, in the tense and voice the document type requires. Use when a student asks to write, draft, or expand a chapter, section, or subsection of their thesis. Requires a filled THESIS_CONTEXT, a verified reference list, and — for any results section — real data.
---

# Chapter draft

This skill drafts from material that already exists: the student's context block, their
verified sources, their outline, and their data. It does not invent any of those.

## Preconditions — check before writing anything

- `THESIS_CONTEXT.md` filled for the parts this section depends on.
- The active profile loaded. Format, tense, heading levels, and citation style come from it.
- For any section carrying citations: those sources verified by `source-verify`. Drafting from
  unverified sources means writing sentences that may have to be deleted.
- For any results or discussion section: the actual data present in `data/`. **Do not draft a
  results section without data.** If asked to, say plainly what is missing and offer to draft
  the surrounding structure with the numbers left as explicit gaps.
- For a proposal: methodology in future tense. For a full study: past tense. This comes from
  `document_type` and getting it wrong means a rewrite of every verb later.

## How to write

**Argument first, prose second.** Before writing, state the section's job in one sentence and
outline the claims it makes in order. Show the student the outline and let them redirect
before you write eight hundred words in the wrong direction.

**Every claim carries its support.** A factual assertion needs a citation from the verified
list or a reference to the study's own data. If a claim has neither, either find support or
do not make the claim. Never write a plausible sentence and leave the citation for later —
that is how uncited assertions reach a panel.

**Cite what the source actually says.** `source-verify` records which claims each source
supports and how narrowly. Respect the narrowing. A source that compared two conditions
cannot justify a value between them without the extrapolation being named as one.

**Mechanism, not narration.** A discussion section says why a result came out that way, not
what happened in what order. "The settling time exceeded target because the measured dead
time alone consumed most of the budget" is discussion. "The system was switched on and
reached setpoint after some time" is narration, and it draws the comment that the chapter
reads as a lab report.

**Bound the claims.** Never let a section conclude more than the design can support. If the
student's data cannot demonstrate what the objective promised, write the narrower true claim
and flag the gap — `data-integrity` and the validity seat will find it anyway, and finding it
now costs less.

**Figures and tables come with their discussion.** Any figure or table introduced in this
section gets an explicit callout naming it and an interpretive paragraph beneath it, written
as part of this section. Invoke `figure-table-discussion` rather than leaving them bare. Bare
captions are the single most common adviser complaint.

## After writing

1. Run `academic-prose` on the draft.
2. Write it to `drafts/` as its own file — one file per section, never straight into the
   manuscript.
3. Show it to the student and ask for feedback. Their direction outranks yours; route their
   response through `feedback-loop`.

## What this skill will not do

Write a results chapter from invented data. Write a review of literature from sources that
were never verified. Write conclusions the data cannot support. Fabricate a citation to
complete a sentence.

If asked for any of these, say which input is missing and what would unblock it. That answer
is more useful than a draft that has to be thrown away.
