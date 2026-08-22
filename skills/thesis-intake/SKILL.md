---
name: thesis-intake
description: Start a thesis from nothing. Walks a student from their degree programme and interests to a shortlist of real, literature-grounded topics and working titles, settles whether they are writing a proposal or a full study, picks a school formatting profile, and scaffolds the working folder and state ledger. Use when someone says they need a thesis topic, does not know what to write about, is starting their thesis, wants title suggestions, asks what to research, or runs /thesis-init. Always the first skill in the pipeline.
---

# Thesis intake

Getting the start right saves months. A student who picks a topic they cannot execute, or
writes a title that promises more than their data can deliver, discovers it in Chapter 4 when
it is too late to change. This skill front-loads that pain.

Run it as a conversation, not a form. Ask in stages, and let each answer shape the next
question.

## Stage 1 — Who are you and what are you allowed to do

Ask, using `AskUserQuestion` where the options are enumerable:

- Degree programme and major, and the institution.
- Year, and how long until the manuscript is due.
- Whether the department has already approved a topic, or this is open.
- What they are *required* to produce: does the programme demand a built artefact, an
  experiment, a survey, a simulation, a design study, or is any of these acceptable?

Then ask the constraint questions, because they eliminate more candidate topics than
interest does:

- Equipment and laboratory access they actually have.
- Budget they can personally spend.
- Whether they can recruit participants, and whether ethics review is required and how long
  it takes at their institution.
- Skills they already have versus skills they would have to learn.
- Whether they are working alone or in a group.

## Stage 2 — What are you interested in

Ask for topics and subtopics, and push past the first answer. "Renewable energy" is not a
topic; "whether a low-cost sensor array can predict this specific failure mode in that
specific system" is. Get two or three interest areas and, for each, what specifically draws
them to it. Ask what they would enjoy spending eight months on, because they will be.

Ask the negative question too: what do they not want to do? A student who hates statistics
should not choose a survey study.

## Stage 3 — Proposal or full study

Ask directly, with `AskUserQuestion`:

- **Proposal.** Chapters 1 to 3 with future-tense methodology, no results. The council runs
  without the data seats; the readiness gate drops the results-completeness conditions.
- **Full study.** All chapters with real data. Everything runs.

Record the answer in `THESIS_CONTEXT.md` under `document_type`. It changes which council
seats convene, which tense the drafting and compliance skills enforce, and what the readiness
gate checks. Getting it wrong means the compliance auditor flags every future-tense verb in a
proposal as an error.

## Stage 4 — Find real topics

Spawn the `title-scout` agent with the degree, interests, and every constraint from stage 1.

Its hard rule is yours: **every gap claimed must be evidenced by literature that actually
exists.** Never let a topic reach the student on the strength of an invented gap. A topic
built on a fabricated premise collapses at the first adviser meeting, with the student's name
on it.

Present the candidates as a comparison the student can actually judge: working title, the
one-sentence question, the papers that establish the gap, what they would physically do,
what it costs, how long it takes, and the single most likely way it fails.

Then give your own read: which one you would pick, which one looks attractive and is a trap,
and why. Let them choose. If none fit, go back to stage 2 with what you learned.

## Stage 5 — Sharpen the title

Once a direction is chosen, write the title properly. A defensible thesis title names the
thing studied, the population or context, and the outcome measured. Test it against three
questions: could this title describe fifty other studies; does it promise anything the study
will not deliver; would a panel member know what to expect from it. Offer two or three
phrasings and explain the trade-off in each.

Warn them that the title is not final until the adviser signs off, and that titles usually
narrow as the work proceeds — a title that promises less is easier to defend than one that
promises more.

## Stage 6 — Pick the formatting profile

List the profiles in `profiles/` and ask which applies. Present it as a choice, including
the option that theirs is not there yet.

If theirs is not there, do not guess. Invoke the `school-profile` skill to build one from
their department's actual guideline document. A profile with three sourced rules is more
useful than a profile with thirty guessed ones.

Ask for their institution's stated policy on AI assistance and record it verbatim in the
profile's `ai_policy` field. If they have not checked, record "not checked" and tell them to
check — it is a five-minute question to a department office that can otherwise end badly.

## Stage 7 — Scaffold

Create the working folder:

```
<thesis folder>/
├── THESIS_CONTEXT.md      from templates/, filled from this conversation
├── THESIS_STATE.md        from templates/
├── DIRECTIVES.md          from templates/
├── findings.jsonl         empty
├── sources/               PDFs and the reference list
├── data/                  raw data, never edited by the OS
├── drafts/                per-section markdown
├── manuscript/            assembled versions, one file per version, never overwritten
└── defense/               deck, script, question drill
```

Initialise a git repository in it and make the first commit. Tell them why: the ledger's
value is its history, and every version of the manuscript is recoverable.

Fill `THESIS_CONTEXT.md` as completely as this conversation allows. Leave what you do not
know blank rather than inventing it, and list the blanks for them.

## Stage 8 — Hand off

Tell them the next step is understanding their own topic, not writing it, and offer to run
`topic-primer`. A student who starts drafting Chapter 1 before reading the literature writes
a Chapter 1 they throw away.

Then run `thesis-dashboard` so they have somewhere to look that is not a terminal.

## Rules

Never invent a gap, a paper, or a specification.

Never let a student leave this skill with a topic whose feasibility you have not questioned
out loud.

If the department has already approved a topic, skip stages 2 and 4 entirely, confirm the
title, and go straight to the profile and the scaffold. Do not re-litigate a decision that
has been made.
