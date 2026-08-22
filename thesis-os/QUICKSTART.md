# Quickstart

Everything below assumes you have Claude Code or the Claude desktop app. Nothing else.

---

## 1. Install

```
/plugin marketplace add edgarjoshua22/thesis-os_
/plugin install thesis-os
```

That is the whole installation. You now have 15 new commands.

---

## 2. Set up your thesis

```
/thesis-init
```

It will ask you things, in this order, and each answer shapes the next question.

**Your degree, your institution, and how long you have.** Also whether a topic has already
been approved. If it has, most of the next stage is skipped.

**What you can actually do.** Equipment and lab access, budget you can personally spend,
whether you can recruit participants, whether ethics review is required and how long it takes
at your school, what skills you already have. These questions eliminate more candidate topics
than your interests do, which is exactly why they come first.

**What you are interested in.** Two or three areas, and what specifically draws you to each.
It will push past your first answer — "renewable energy" is not a topic.

**Proposal or full study.** This changes which reviewers convene, which tense your methodology
is written in, and what counts as ready. Get it right here and you will not rewrite every verb
later.

Then it goes and reads real literature and comes back with four to six candidate topics. Each
one has a working title, the papers that establish the gap, what you would physically do, what
it costs, how long it takes, and the single most likely way it fails. It also tells you which
one it would pick and which one looks attractive but is a trap.

Pick one. It sharpens the title with you.

**Your school's formatting rules.** Pick a profile, or point `/add-school` at your
department's handbook, manual, template, or an approved sample manuscript and it will build one
for you. It also asks what your institution's policy on
AI assistance is, and records it.

Then it creates your working folder and starts a git repository in it.

---

## 3. Understand your topic before you write about it

```
Give me a primer on my topic
```

You get a domain map, what the field already knows, the methods it uses, what counts as a
normal number for everything you will measure, the actual argument in the literature and where
your thesis enters it, and a ranked reading list with the five you must read in full.

This is not manuscript text. It is you becoming able to write the manuscript. Students who
skip this write a Chapter 2 they throw away.

---

## 4. Check your sources

```
/sources gap        what your literature covers, what it does not, what to go find
/sources verify     every citation resolved, and checked against the claim it supports
```

The second one is the check nobody runs. It confirms the paper exists *and* that it actually
says what your sentence says it says. A source cited as a review of one field when it is a
single-system study of another is the kind of thing panels find in thirty seconds.

---

## 5. Write

```
/draft 2.3
/draft Chapter 1 background
```

It shows you the outline before writing the prose, so you can redirect early. Every claim
carries a citation from your verified list or a reference to your own data. Figures and tables
get their discussion paragraph written as part of the section, not bolted on later.

Then it asks what you think. When you answer:

```
/feedback make section 2.3 shorter and lead with the mechanism
/feedback I'm keeping the proof-of-concept framing, stop raising it
```

**Your direction outranks the review panel.** A decision you record becomes a directive, and
council findings that contradict it get marked superseded and dropped from your action plan.
It will not argue with you twice.

The one limit: a directive cannot make a factual error correct. An equation that does not
balance, a citation to a source that says something else, an analysis undefined on your data,
two numbers that contradict each other, a missing reference entry, or an ethics obligation
stays open. You can still submit — it is your thesis and your name — but the ledger will not
pretend the problem was solved.

---

## 6. Check your data before you write results

```
/data-check
```

Run this **before** drafting a results chapter. It builds the table of everything your
methodology promised against what you actually delivered, reconstructs how many independent
observations you really have, checks whether your reported precision is finer than your
instrument can resolve, and tells you what your data can and cannot support.

For everything it cannot support, it names the narrower claim it can. That is what turns bad
news into a plan.

---

## 7. Convene the panel

```
/council quick               3 reviewers, cheap, run it between edits
/council standard            7 reviewers, your normal cycle
/council full                all 11, before a defense
/council full --scope ch4    one chapter at a time
```

Eleven specialists: formatting, research gaps, citations, detail precision, cohesion, research
validity, methodology, statistics, ethics, a domain validator matched to your discipline, and
an adviser who synthesizes them all.

They run in parallel, isolated from each other, so eight reviewers do not converge on whatever
the first one noticed. Every finding must quote the passage that prompted it.

Then:

```
/triage    turn the run into tracked findings
/fix       apply everything that can be applied mechanically
```

Nothing is ever lost. Every issue gets an ID and a status, tracked from the run that opened it
to the version that closed it. Items only you can resolve are queued separately with their age
in review cycles, because those are the ones that disappear.

---

## 8. Look at where you are

```
/status       the ledger, in your terminal
/dashboard    a page you can actually look at
```

The dashboard is for the days you do not want to read a terminal. Readiness verdict at the
top, the eight phases with the current one marked, findings you can filter, the queue of things
only you can fix with each item's age, and a chart of whether the review is converging.

It cannot run commands — it hands you copy-ready ones. In the desktop app you can also just
say what you want in plain words.

---

## 9. Build it

```
/compliance    sweep against your school's rules, rule by rule
/assemble      front matter, chapters, references, appendices, into one document
```

Compliance reports what is correct as well as what is not. After thirty findings you need to
know the document is structurally sound.

---

## 10. Defend it

```
/defense-prep 18 minutes 25 slides
/mock-panel live
```

You get slide content separated from a spoken script, a time on every slide, and eight to
twelve anticipated questions — mined from your own findings ledger, because every critical
thing you fixed or accepted is something a panel may ask about.

Then `/mock-panel live` puts you in front of an examiner who asks one question, waits, and
follows up when you hedge. It does not coach you mid-session, because a defense does not. The
debrief tells you the two answers you handled worst, whether you led with the direct answer,
whether you owned your known weaknesses before being pushed, and whether you bluffed.

---

## 10b. The three revision checkpoints

These are the ones your programme actually grades you at, and each is its own container.

```
/consultation        after any adviser meeting or comment
/proposal-revision   after the proposal defense
/final-revision      after the final defense
```

Every comment is recorded **verbatim** with who raised it and when. Vague ones get located —
"the discussion is thin" becomes a list of every place it applies, with the exact paragraph to
insert. And every comment gets a **disposition** before it can close:

| Disposition | When |
|---|---|
| implemented | done as asked |
| partial | done in part; say which part and why |
| addressed differently | the concern was right, your fix was better; say why it answers the same thing |
| declined | with a reason they can accept — legitimate, but never blank |
| further work | blocked; say what is blocking it |

Each stage produces a **compliance matrix** — the document your panel reads at resubmission,
where they find their own comment and check across the row. `/preflight` will not pass while
any comment sits undecided, which is deliberate: an undispositioned panel comment is an
unsigned approval page waiting to happen.

Adviser and panel comments outrank both the review council and your own directives. The people
signing your approval page outrank the reviewers simulating them.

---

## 11. Before you submit

```
/preflight
```

Six conditions. It will not tell you that you are ready when you are not.

The condition students argue with is the last one: **the last two review runs must have opened
no new critical findings.** A falling total while new kinds of problem keep appearing means the
review has not finished. Booking a defense date on that is the exact mistake this system was
built to prevent.

---

## The whole thing in one screen

```
/thesis-init                 topic, title, profile, folder
/add-school <handbook>       your school's rules, from its own document
  → primer                   understand your field
/sources gap · verify        real, checked sources
/draft <section>             write
/feedback <what you want>    your call outranks the panel
/data-check                  what your data can support
/council standard            the panel reads it
/triage · /fix               nothing gets lost
/consultation                adviser feedback, tracked
/proposal-revision           the gate before data collection
/final-revision              the gate before signatures
/compliance · /assemble      built to your school's rules
/defense-prep · /mock-panel  rehearse
/preflight                   ready, or not
/status · /dashboard         anytime
```

---

## Before you start

Read [POLICY.md](POLICY.md). Your institution's rules on AI assistance override everything
here, and finding out what they are is a five-minute question to your department that can
otherwise end very badly.

Your research question, your design, your data, your conclusions, your biographical sketch,
your acknowledgment, and your defense are yours. This system will not write the last two, and
it should not.
