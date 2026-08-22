---
description: Draft a thesis section from verified sources and the student's own material
argument-hint: "<section, e.g. 2.3 or 'Chapter 1 background'>"
---

Invoke the `chapter-draft` skill for: $ARGUMENTS

Check the preconditions first and say which are missing rather than drafting around a gap:
a filled `THESIS_CONTEXT.md`, the active profile, verified sources for anything cited, and
real data for anything in a results chapter.

Show the outline before writing the prose.

After drafting, run `academic-prose`, write to `drafts/`, and ask the student for feedback.
Route their response through `feedback-loop` — their direction outranks the council's.
