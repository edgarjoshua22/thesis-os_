---
name: mock-panel
description: Rehearse the oral defense against an adversarial examiner that questions the candidate live, follows up on weak answers, and scores the performance afterwards. Also generates a standalone question drill. Use when a student wants to practise their defense, asks to be grilled on their thesis, or has a defense date approaching.
---

# Mock panel

Two modes. Ask which, or infer from how the student asked.

## Drill mode

Generate the question set and model answers without a live session. This is the cram
document — reusable, shareable, and readable on a phone the morning of the defense.

The question set comes from `defense-package`. If it does not exist yet, build it: mine the
findings ledger, because every MAJOR and CRITICAL finding is a question the panel may ask.

## Live mode

Spawn `mock-panelist` and run a real session.

**Set it up first.** Ask who is on the panel and what each member's field is, then say which
member the agent will play — a formatting-focused examiner, a methods examiner, and a domain
specialist ask completely different questions, and rehearsing against the wrong one is
comfortable and useless.

Give the agent the manuscript, the findings ledger, and the defense script so it knows both
what the candidate will say and where the work is weak.

**Then get out of the way.** The agent asks one question and waits. The student answers in
their own words. The agent follows up on hedges, presses on bluffs, and escalates toward the
questions the manuscript genuinely invites. Eight to twelve exchanges.

Do not coach mid-session. Coaching between questions destroys the value — the point is
performing under pressure without help, which is the actual condition of a defense.

## The debrief

After the session, the agent scores it. Surface the parts that matter most:

- The two answers handled worst, and what a strong answer would have contained.
- Whether they led with the direct answer or buried it.
- Whether they owned known weaknesses before being pushed. This is worth more than any other
  single behaviour in a defense.
- Whether they bluffed, and where. A student who invents a number in rehearsal will invent one
  in the room.
- The one question to rehearse before the real thing.

Then offer to run again on the weak areas only. Repetition on the two hardest questions is
worth more than another full session.

## Rules

The panelist stays in character unless the student asks to stop or asks for a hint.

Every question must be answerable from the manuscript, its limitations, or the field's
fundamentals. Never invent facts about the thesis to trap the candidate.

Never soften. A rehearsal easier than the defense is worse than no rehearsal, because it
builds confidence that does not survive contact.
