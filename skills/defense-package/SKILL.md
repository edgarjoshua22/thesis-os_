---
name: defense-package
description: Build the complete oral defense package — slide content separated from a spoken script, a timing map that fits the allotted minutes, anticipated panel questions mined from the manuscript's own weaknesses with model answers, and delivery doctrine. Use when a student is preparing to defend, needs a defense deck or script, asks what the panel will ask, or has a defense date.
---

# Defense package

The manuscript gets months. The twenty minutes that decide the grade get a weekend. This skill
fixes that ratio.

Read the `pptx` skill before generating slides. The document this skill produces is the
primary artefact; the deck is built from it.

## Inputs

The assembled manuscript, `THESIS_CONTEXT.md`, the open and closed findings, and from the
student: how long they have, how many slides are expected, and who is on the panel and what
each member's field is.

## Structure

Separate two things on every slide, and never merge them:

- **ON THE SLIDE** — exactly what goes on the slide. Short lines. Visual over text.
- **SAY** — the spoken script, written for the mouth, not the eye. Numbers written the way
  they are spoken.

A script that duplicates the slide produces a candidate who reads their slides, which panels
punish.

## Timing map

Every slide gets a time. Section dividers get about ten seconds. The total must land inside
the allotted time with a little slack.

The allocation that works, and it is not the one students choose:

- Introduction, through scope and limitations: under two minutes. The panel wants the method
  and the results, and background is where nervous candidates burn their time.
- Literature: brief, and framed entirely as what it establishes and what gap it leaves.
- Methodology: substantial. This is where the engineering or design judgement shows.
- Results: the largest share.
- Summary and conclusions against the objectives: substantial, and explicit. Panels grade
  against objectives, so say "that covers Objective 1" as each one closes.

Name the two slides most likely to overrun, and say to trim there rather than in the results.

## Anticipated questions — mine them from the findings

This is the part that works, and it works because the questions are not guessed. The open and
closed findings *are* the question list. Every MAJOR and CRITICAL finding, whether fixed or
accepted as a limitation, is a question the panel may ask.

Generate eight to twelve, drawn from:

- Every design choice with a weak or extrapolated justification. "Why this value and not the
  obvious one?"
- Every acceptance criterion not met. "Isn't that a failure?"
- Every limitation of the design. "With that sample size, can you claim this?"
- Every unvalidated proxy. "How is that measurement valid?"
- Every conclusion bounded by a caveat. "What can you actually claim?"
- Every deviation between the declared and executed method. "Why didn't you do what you said?"
- One question testing whether the candidate understands a concept they used throughout.

Write each answer to the pattern: **direct answer first, reason second, and the honest
limitation third.** Panels reward the answer up front. An answer that starts with three
sentences of context and never arrives reads as evasion.

Where the honest answer is "I do not know", write "I do not know, and here is how I would find
out". That is a strong answer. Inventing a number is the worst thing a candidate can do.

## Delivery doctrine

Include it, and be specific:

- Own the weaknesses first. Naming the missed target and the small sample before being asked
  disarms the hardest questions and buys credibility for everything else.
- Point, do not read. For each figure: state the axes and the one thing it proves, then stop.
- Signpost by objective.
- Open slowly. The first twenty seconds set the panel's impression.
- Report findings directly. Drop the verbal filler; in a technical defense it reads as padding.
- A two-second silence between slides reads as confidence.
- Prepare backup slides after the closing slide: raw tables, wiring or protocol diagrams, full
  derivations, the complete reference list. Being able to answer with a slide is worth more
  than any rehearsed sentence.
- Land the plane. End on the contribution sentence, then a clear close, then stop talking.

## Output

Write `defense/defense-script.md` — slides, script, timing, questions, doctrine. Deliver it as
a document. Then build the deck from it with the `pptx` skill.

Offer `mock-panel` next. The script is the study material; the rehearsal is what makes it stick.
