---
name: consultation-revision
description: Capture and work through adviser consultation feedback — the informal, frequent, between-defenses comments that shape the manuscript day to day. Records each comment, locates every place it applies, drafts the exact revision, tracks it to closure, and builds a running record of what the adviser asked for and what was done. Use after any consultation, meeting, or written comment from an adviser, or when a student says their adviser told them something.
---

# Consultation revision

The lowest-ceremony and highest-frequency of the three revision stages, and the one where most
of the real shaping happens. Your adviser says four things in twenty minutes, three of them are
vague, and two weeks later nobody remembers whether the second one was done.

This is the container for that.

## What makes consultation feedback different

It is **informal** — often a sentence in a meeting, a margin note, a message. It is
**frequent** — this cycle runs many times. It is **usually vague** — "the discussion is thin"
is a real comment and a correct one, and it does not say where. And it is **binding in
practice**: your adviser signs your approval page.

So the work is mostly translation and tracking, not argument.

## Capture

Take the feedback in whatever form it arrives — typed notes, a photo of an annotated page, a
forwarded message, or the student recounting the meeting from memory.

Ask for what is missing and worth having: who said it, when, and whether it was framed as a
requirement or a suggestion. Advisers signal that difference clearly in person and it vanishes
in notes.

Record each comment **verbatim**. Do not tidy the wording. Six weeks later the exact phrasing
is what lets the student confirm they addressed what was actually said.

Write each into `findings.jsonl` with `source: adviser`, `stage: consultation`, the adviser's
name in `raised_by`, and `disposition: null`.

## Translate

Vague comments are the norm, and turning one into located edits is the job. Invoke
`adviser-translate`, which exists for exactly this: it finds every location the comment applies
to, drafts the exact insertion or replacement text in the student's own voice using only
sources already in the manuscript, and says which locations need nothing.

That last part matters. Advisers make blanket comments from a partial read. If a chapter
already does what was asked, say so with the evidence — that is a legitimate, respectful
response, and it stops the student damaging work that was already good.

## Apply and track

Apply what is mechanical via `revision-execute`. Draft what needs judgement and show it.

Every comment gets a `disposition` before it closes:

- `implemented` — done as asked.
- `partial` — done in part; say which part and why the rest was not.
- `addressed-differently` — the concern was right, the proposed fix was not the best one. Say
  what you did instead and why it answers the same concern.
- `declined` — with a reason the adviser can accept. This is legitimate and advisers respect a
  reasoned disagreement far more than silent non-compliance, but the reason must be written
  down.
- `further-work` — blocked. Say what is blocking it.

Council findings that contradict an adviser comment are closed as `superseded`. The person
signing the approval page outranks the reviewer simulating them.

## The running record

Maintain `revisions/consultation-log.md` — every consultation in date order, what was raised,
what was done, and what is still open.

This is more useful than it sounds. It gives the student the answer to "did I do what you
asked last time?" without relying on memory, it surfaces a comment raised three consultations
running and never resolved, and at the end it is the evidence that the adviser's guidance
shaped the work — which is a thing advisers notice and appreciate.

## Before the next consultation

Offer to prepare the student:

- Everything from last time and its disposition, so they can lead with it.
- Comments where they need a decision, phrased as a specific question rather than a general
  one. "Should I bound the humidity claim to days one through eleven, or report the exceedance
  and keep the full range?" gets an answer. "What should I do about the humidity data?" gets
  another meeting.
- Anything the council has flagged as CRITICAL that the adviser has not yet seen. Better it
  comes from the student than from a panel.
