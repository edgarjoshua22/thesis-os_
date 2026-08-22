---
name: thesis-council
description: Convene a panel of independent specialist reviewers over a thesis manuscript — formatting, research gaps, citations, detail precision, cohesion, research validity, methodology, statistics, ethics, and a discipline-matched domain validator — running in parallel isolation, then synthesizing through an adviser agent. Use whenever a student asks to review, check, audit, critique, tear apart, or strengthen their thesis, a chapter, or a section, or asks what their panel would say. Runs in quick, standard, or full tiers and can be scoped to one chapter.
---

# Thesis council

A panel does not wander. It has a formatting person, a methods person, a statistics person,
and someone who reads the reference list. This skill convenes that panel.

Every seat is isolated: it sees only its own mandate, the shared context, and the submitted
text. Seats never see each other's findings. That is what stops eight reviewers from
converging on whatever the first one noticed.

## Before running

Check and report:

- The manuscript file and version.
- The active profile from `THESIS_STATE.md`.
- `THESIS_CONTEXT.md` present and filled.
- `document_type` — a proposal does not convene the data-dependent seats.
- Open findings from `findings.jsonl`, for the digest.
- Directives from `DIRECTIVES.md`, for the synthesizer.

If `THESIS_CONTEXT.md` is missing or thin, stop and fill it first. Seats without it check
numbers against nothing.

## Tiers

State the tier and its scale before spawning anything. This is a genuinely expensive
operation and the student deserves to know.

| Tier | Seats | When |
|---|---|---|
| `quick` | Mechanical Sweeper, Format Auditor, Detail Scrutiny | Between edits. Catches the mechanical majority cheaply. |
| `standard` | Quick, plus Gap Analyst, Citation Auditor, Research Validity, Adviser Synthesizer | The normal cycle. |
| `full` | Every seat plus the Synthesizer | Before a defense, and after any structural change. |

Default to `standard` unless the student says otherwise. Recommend `full` when: it is the
first run, the last run opened new critical classes, a defense date is being considered, or
the manuscript has changed structurally since the last full run.

## Scope

`--scope ch4`, `--scope 3.5`, or whole document. A two-hundred-page manuscript should never
go whole to ten seats.

**But cross-chapter findings do not survive chunking**, so whenever the scope is narrower than
the whole document, build a structural map and inject it into the Cohesion seat and the
Synthesizer regardless of scope:

- Every heading in document order.
- Every table and figure with its number and caption.
- The objectives, verbatim.
- The conclusions, verbatim.
- The abstract, verbatim.
- The declared analysis plan.

Without this, the classic contradiction — a criterion reported unmet in a table and met in
the conclusion — is invisible, because no seat ever sees both.

## Running

**Phase 1 — Mechanical Sweeper, alone, first.** It is cheap and deterministic. Its findings go
straight into the ledger. No reasoning seat should spend attention on a find-and-replace, and
no reasoning seat should be relied on to catch all forty instances of one.

**Phase 2 — Specialist seats, all in one message, in parallel.** Do not wait for one before
launching the next. Spawn every seat for the tier simultaneously.

Inject into each seat prompt, in this order:

1. The seat's own agent definition.
2. `THESIS_CONTEXT.md`.
3. The active profile.
4. The severity scale and output contract from `agents/_SHARED.md`.
5. The open-findings digest — IDs, locations, one line each — so a seat re-observing an open
   item cites its ID rather than opening a duplicate.
6. The submitted text, and the structural map if scoped.

Seat selection by tier, with `discipline_family` from the profile choosing the Domain
Validator variant — `domain-validator-stem`, `-social`, or `-life`.

For a proposal, skip Statistics and Domain Validator unless a pilot study is included, and
tell the Methodology and Validity seats that they are reviewing a plan, not an execution.

**Checkpoint as each seat returns.** Write its findings into `findings.jsonl` immediately. A
run that dies halfway then leaves a partial but valid ledger, and `--resume` runs only the
seats that never reported. This matters: a student on a smaller plan will hit a limit
mid-council, and losing the whole run is the difference between a useful tool and an
abandoned one.

**Phase 3 — Adviser Synthesizer, after every seat has returned.** Inject all seat outputs, the
directives, and the previous run's summary for the convergence comparison.

## Output

Write the full run to `council/run_<N>.md` — every seat's raw output, then the synthesis. Keep
the raw outputs; when a student wants to argue with one finding, they need to see what the
seat actually said.

Then hand `council-triage` the run to fold into the ledger.

Report to the student: the tier, the seats convened, counts by severity, the number of new
CRITICAL findings, and the convergence verdict. Lead with whether the manuscript is
converging. A run that opens new critical classes means it is not, and that is the single most
useful thing you can tell them before they book a date.

## Rules

Seats are isolated. Never let one see another's output before the synthesizer.

Every finding carries a quoted passage. Findings without one are dropped at triage.

Directives outrank findings. The synthesizer marks contradicting findings superseded; it does
not argue with the author.

Never manufacture findings to look thorough. A clean seat is a real result, and a council that
invents problems trains the student to ignore it.
