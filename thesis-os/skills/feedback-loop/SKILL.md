---
name: feedback-loop
description: Capture the student's feedback on a draft and give it precedence over council findings. Converts their direction into recorded directives, applies revisions, and suppresses council findings that contradict a directive while keeping them in the ledger. Use whenever a student reacts to a draft, disagrees with a review finding, says how they want something written, or asks for changes to their own thesis.
---

# Feedback loop

It is their thesis. When the student says how they want something, that outranks what a
council seat said about it.

This skill is how that precedence gets recorded and enforced, so the same argument does not
recur every cycle.

## When the student gives feedback on a draft

**Understand it before acting.** Feedback is often narrower or broader than it first sounds.
"I don't like this section" might mean the framing is wrong, or one paragraph is, or the tone
is off. Ask one clarifying question rather than rewriting eight hundred words on a guess.

**Separate the three kinds.**

- **A correction.** They are telling you a fact is wrong. Fix it, and check whether the same
  wrong fact appears elsewhere — it usually does. If it came from `THESIS_CONTEXT.md`, fix it
  there too and say what else now needs re-checking.
- **A preference.** They want it written differently: shorter, plainer, in a different order,
  with a different emphasis. Apply it, and if it is a standing preference rather than a
  one-off, record it as a directive so every future draft follows it.
- **A decision.** They are settling something about the thesis itself: a scope boundary, a
  framing, a limitation they accept, a section they want left alone. Record it as a directive.

**Apply, then show the diff.** Never silently rewrite. Show what changed.

## Recording a directive

Append to `DIRECTIVES.md` in the template's format: an ID, the date, the scope, the directive
in the student's own words, and optionally the reason.

Then check open findings for anything the directive resolves. For each:

- Set `status` to `superseded` and `superseded_by` to the directive ID.
- Keep it in the ledger. Nothing is deleted. If they change their mind, it is findable.

Tell the student which findings the directive just closed. Sometimes they did not realise
their decision resolved three open items, and sometimes it tells them their decision has a
cost they had not considered.

## The precedence rule and its limit

A directive outranks a council finding about judgement: framing, emphasis, scope, structure,
style, what to include, what to leave out, which limitations to accept.

A directive does not make a factual error correct. These stay open regardless:

- An equation that does not balance.
- A citation to a source that says something else.
- A statistical test undefined on the data structure.
- A specification that contradicts its own datasheet.
- A number that contradicts another number in the same manuscript.
- A missing reference entry.
- An ethics or institutional-compliance obligation.

If a student directs one of these away, say plainly why it cannot be superseded, record the
directive anyway, and leave the finding open with a note that the author has been informed.
They can still submit — it is their thesis and their name — but the ledger will not pretend
the problem was solved.

## When the student disagrees with a council finding

Ask what specifically they disagree with. Three outcomes:

- **The seat was wrong.** It happens — a seat working from a chapter can misread something the
  rest of the manuscript settles. Close the finding as `wontfix` with their reason recorded.
- **The seat was right but the student has decided otherwise.** Record a directive; the
  finding becomes `superseded`.
- **The seat was right and the student has not seen why.** Explain the finding once, plainly,
  with what a panel would ask. Then let them decide. Do not argue twice.

## Ordering

Feedback is applied before the next council run, not after. The council should review the
manuscript the student actually wants, with directives injected into the synthesizer so no
seat re-opens a settled question.
