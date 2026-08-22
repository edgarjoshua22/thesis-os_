---
name: adviser-translate
description: Turn vague adviser or panel comments into a located, actionable revision memo — every place the comment applies, the exact insertion or replacement text, and the sources each one relies on, written in the manuscript's own voice. Use when an adviser gives feedback like "the discussion is thin" or "this needs more technical depth", when panel comments must be addressed, or when a student does not know what a comment means in practice.
---

# Adviser translate

Advisers give comments like "technical discussion severely lacking in all of the paper" and
"all figures and tables should have discussion underneath". Both are correct, neither says
where, and a student staring at a hundred-and-forty-page manuscript does not know where to
start.

This skill converts a comment into a memo of exact, located edits. It was the single
highest-leverage artefact in the project this system came from.

## Method

**1. Interpret the comment precisely, and check it against the manuscript.** "Chapter 4 should
be discussion, not narration" might be entirely right, partly right, or already satisfied.
Read before agreeing. If the manuscript already does what the comment asks in one chapter and
not another, say so — that is far more useful than a blanket rewrite, and it tells the adviser
you read their comment carefully.

**2. Find every location it applies to.** This is the work. A comment about figures applies to
every figure, and the ones that need attention are usually not where the student expects — the
results chapter is normally fine because the author was thinking about the data, and the
literature and methodology chapters are where the bare captions are.

Report as a located inventory: chapter, section, what is currently there, and what is missing.

**3. Draft the exact text.** For each location, write the actual paragraph or replacement.
Not a description of what to write — the text itself, ready to paste.

Three hard constraints:

- **Use only facts already in the manuscript or sources already in the reference list.** Never
  introduce a new source or a new claim while addressing a comment about presentation. Check
  each source you name is actually in the reference list, and say so in the memo.
- **Write in the manuscript's own voice.** Read the student's strongest existing passages and
  match the register, sentence length, and structure. Follow their conventions, including
  their punctuation habits. Their adviser knows how they write, and a paragraph in a different
  voice is more conspicuous than the gap it filled.
- **Say where each insertion goes.** Chapter, section, and what it sits between, following the
  profile's spacing rules.

**4. Say what needs nothing.** Where the comment does not apply, say so with the evidence.
Advisers make blanket comments from a partial read; showing that a chapter already does what
was asked is a legitimate and often correct response, and it saves the student from damaging
work that was already good.

**5. Say what you cannot resolve.** Some comments need data, a decision, or a conversation.
Name those separately with the specific question to bring back to the adviser.

## Output

Write `drafts/adviser-revision-memo-<date>.md`:

- A summary of findings, read first: what each comment maps to and where the real work is.
- Part A: additions, with location, current state, exact insertion text, and sources.
- Part B: replacements, as from/into pairs so the change is visible.
- Part C: locations that need nothing, with why.
- Part D: items needing the adviser or the student.

Run everything through `academic-prose` before writing the memo.

This memo is also what the student shows the adviser. Written well, it demonstrates that every
comment was taken seriously and located precisely, which is worth something on its own.
