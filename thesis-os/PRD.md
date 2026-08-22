# Thesis OS — Product Requirements Document

**An agentic operating system for writing, reviewing, and defending a thesis.**

| | |
|---|---|
| **Version** | 0.3 — v1.1.0 as built |
| **Date** | 22 August 2026 |
| **Author** | Edgar Joshua D. Hernandez |
| **Distribution** | Public GitHub repository, installable as a Claude Code plugin |
| **Ships as** | 26 skills · 17 agents (11 council seats) · 19 commands · 4 school profiles |

---

## 1. Summary

Thesis OS packages a thesis workflow that has already been run end-to-end and survived an oral
defense. It is not a theory. Between April and July 2026 a UPLB CEAT BSEE thesis went from a
scored reference list to a successfully defended manuscript through a repeatable loop: a
multi-member AI council reviewed the manuscript, a triage step turned the findings into a
prioritized fix list, an edit pass applied what could be applied mechanically, and the cycle
repeated. That loop ran nine times across manuscript versions V6 through V16. Around it sat a
formatting-compliance auditor built on the school's own guidelines, a source-verification
discipline, an adviser-comment translator, and a defense package with a timing map and a
rehearsed question drill.

This document specifies how that pipeline became a plugin anyone can install with one command
and point at their own thesis, in their own discipline, under their own school's rules — and
how the front of the pipeline was extended so a student who does not yet have a topic can start
from nothing.

**One-line pitch:** install it, describe your thesis once, and you get a standing examination
panel, a formatting enforcer, a citation verifier, a statistics referee, and a defense coach —
all of which remember what they told you last time.

---

## 2. Evidence base

Every requirement traces to something that actually happened.

| Artifact | What it proves |
|---|---|
| `thesis-ai-council.skill` | Parallel isolated reviewer agents with disjoint mandates, a shared severity scale, and a mandatory "quote the passage" rule |
| `council_run_1..9.md` | Nine full review cycles; the format is stable and the findings are specific and actionable |
| `THESIS_COUNCIL_REPORT_V6.md` | Tier-1/2/3 triage plus a commendations section and a recommended action sequence |
| `edit_run_7_summary.md` | Per-finding application log distinguishing *applied*, *partial*, and *author action required* |
| `task_state.json` | The state ledger — and its failure mode |
| `CEAT_Formatting_Compliance_Check.md` | A profile-driven audit separating CRITICAL / MODERATE / MINOR / COMPLIANT |
| `Adviser_Revisions_FigureTable_Discussions.md` | Vague adviser feedback converted into located, exact-insertion-text edits with sources named |
| `Figure-Table-Callout-Changes.md` | A single-purpose global consistency pass, shown as from/into diffs |
| `Defense_Script_18min_25slides.docx` | Slide content separated from spoken script, a timing map, ten rehearsed panel questions, delivery doctrine |
| `MASTER THESIS ROADMAP` | A 28-session phased plan with model routing and per-session prompts |
| `THESIS CONTEXT BLOCK` | The single canonical spec block re-injected into every session |

---

## 3. Problem statement

Seven walls, in the order a student hits them.

**No topic, or the wrong one.** A student picks something they cannot execute with the
equipment, access, and months they actually have, and finds out in Chapter 4. Or they pick a
topic on an invented premise and lose it at the first adviser meeting.

**Writing before understanding.** Drafting starts before the literature is read, producing a
review chapter that summarises papers one at a time and never says anything.

**Context evaporates.** Every session starts blind. One wrong specification propagates: in the
source project a component maximum overstated by twenty-six percent survived into three
separate locations and multiple review cycles.

**Review is unstructured.** "Check my thesis" produces a wandering critique that misses whole
classes of problem. A real panel does not wander.

**Nothing remembers.** Findings are re-litigated every cycle; items only the student can
resolve disappear. In the source project a critical item opened at run 7 was still open at run
9, and the state file had stopped being updated while work continued.

**Formatting is a separate discipline.** School guidelines run to dozens of pages of rules
students discover a week before submission.

**The defense is an afterthought.** The manuscript gets months; the twenty minutes that decide
the grade get a weekend.

---

## 4. Users

**Primary — the thesis writer.** Undergraduate or master's, any discipline, working alone with
a hard deadline. Assumed able to install a plugin and use git, but not a developer — and
explicitly not assumed to be comfortable in a terminal, which is why the dashboard exists.

**Secondary — the adviser.** Benefits from the disclosure record and from receiving a
manuscript that has already passed a mechanical sweep. The adviser-revision memo is written to
be shown to them.

**Tertiary — the cohort.** One student contributes their department's profile and the next
batch inherits it.

---

## 5. Goals and non-goals

### Goals

- G1 — Take a student from no topic to a defended thesis without leaving the system.
- G2 — Turn a proven one-off pipeline into something installable in one command, in any discipline.
- G3 — Give the student a standing multi-seat panel producing specific, quoted, severity-ranked findings.
- G4 — Never lose a finding. Track every issue from the run that opened it to the version that closed it.
- G5 — Enforce the school's own rules mechanically, before a human reads for compliance.
- G6 — Verify that every citation exists *and* supports the claim attached to it.
- G7 — Catch statistical and experimental-design overreach before the panel does.
- G8 — Make the student's own direction outrank the system's.
- G9 — Produce a defense package as a first-class deliverable.
- G10 — Stay affordable and resumable.
- G11 — Know when to stop, and say so.
- G12 — Be usable without a terminal.

### Non-goals

**Not a ghostwriter.** No invented data, results, or sources; no results chapter without data.

**Not an AI-detection evasion tool.** The prose editor makes academic writing read like
competent academic writing. It is not documented, configured, or marketed as anything else, and
that capability will not be added.

**Not a citation manager, a statistics package, or a substitute for an adviser.**

### Integrity policy

`POLICY.md` ships in the repository. The stance is **documented, not enforced**: institutional
rules override everything; `/thesis-init` records the institution's policy in the profile;
`/preflight` generates a disclosure appendix; drafting skills require the student's own data,
verified sources, and outline as inputs by design.

---

## 6. Design principles

**P1 — The profile is the only school-specific thing.** No skill or agent hardcodes a rule.

**P2 — Every rule cites its source.** An unsourced rule is advisory and never fails a
manuscript. The person writing a profile is a student transcribing a manual at 2 a.m.

**P3 — Findings are objects, not prose.** Reports are rendered from findings; findings are not
extracted from reports.

**P4 — Cheap deterministic work before expensive reasoning.** A mechanical sweeper runs first.

**P5 — Seats are isolated and disjoint.** Each has an explicit mandate and an explicit list of
what is not its job.

**P6 — Quote or it did not happen.** The single strongest defense against manufactured issues.

**P7 — The author outranks the council.** Recorded directives supersede findings about
judgement. They do not make factual errors correct.

**P8 — Never overwrite the author's work.** Every edit writes a new version, validates the
output opens with its media intact, and keeps the previous one.

**P9 — Say what it will cost** before spawning anything.

**P10 — Declare the stop.** Defense-readiness is defined explicitly, and convergence is one of
its conditions.

---

## 7. Architecture

```
thesis-os/
├── .claude-plugin/  marketplace.json · plugin.json
├── skills/          26 skills
├── agents/          17 agents — 11 council seats + 6 support/variants
├── commands/        19 slash commands
├── profiles/        schema · uplb-ceat-7th · generic-apa7 · generic-ieee · _template
├── templates/       THESIS_CONTEXT · THESIS_STATE · DIRECTIVES · findings schema
│                    · AI_USE_APPENDIX · dashboard.html
├── scripts/lint.py  structural lint, run in CI
├── POLICY.md  README.md  CONTRIBUTING.md  PRD.md  LICENSE
```

```
   INTAKE ──► LITERATURE ──► DRAFT ──► DATA ──► COUNCIL ──► TRIAGE ──► FIX
     │            │            ▲                   │           │        │
     │            │            └──── FEEDBACK ◄────┴───────────┘        │
     │            │                (author directives outrank findings)  │
     ▼            ▼                                                      ▼
  profile     verified sources                              COMPLIANCE ─► ASSEMBLE
     │                                                                    │
     └────────────► THESIS_CONTEXT.md ──── injected everywhere            ▼
                                                              DEFENSE ─► PREFLIGHT

              findings.jsonl + THESIS_STATE.md + DIRECTIVES.md   (git-tracked)
                                    │
                                    ▼
                            dashboard.html  (the non-terminal view)
```

---

## 8. The lifecycle

| # | Phase | Command | What happens |
|---|---|---|---|
| 0 | **Intake** | `/thesis-init` | Degree, interests, and real constraints; literature-grounded topic and title candidates; proposal or full study; school profile; institutional AI policy; scaffolded folder and ledger |
| 1 | **Literature** | `topic-primer` · `/sources gap` · `/sources verify` | Domain map, what the field knows, its methods, its normal numbers, the defensible gap; coverage analysis; every citation resolved and claim-checked |
| 2 | **Draft** | `/draft <section>` · `/feedback` | Section drafting from verified sources and the student's own material, with figure and table discussion written in, not bolted on; the student's feedback becomes recorded directives |
| 3 | **Data** | `/data-check` | Declared-versus-executed audit, baseline check, resolution floors, reconstructed data structure, what the data can and cannot support |
| 4 | **Review** | `/council [tier] [--scope]` | Isolated seats in parallel, severity-labeled and quoted, then adviser synthesis |
| 5 | **Triage & fix** | `/triage` · `/fix` | Findings get stable IDs; duplicates, recurrences, regressions, and late-arriving classes detected; directives applied; mechanical fixes executed and logged |
| 6 | **Compliance & assembly** | `/compliance` · `/assemble` | Rule-by-rule profile sweep; front matter built; document assembled with media preserved and validated |
| 7 | **Defense** | `/defense-prep` · `/mock-panel` | Deck content and script with a timing map; questions mined from the findings ledger; live adversarial rehearsal with a scored debrief |
| 8 | **Close out** | `/preflight` | Readiness gate, submission checklist, lead-time warnings, disclosure appendix |

`/status` and `/dashboard` work at any point.

---

## 9. Components

### 9.1 Skills (22)

| Phase | Skills |
|---|---|
| Intake | `thesis-intake` · `school-profile` |
| Literature | `topic-primer` · `source-gap-analysis` · `source-verify` · `reference-build` |
| Draft | `chapter-draft` · `figure-table-discussion` · `academic-prose` · `feedback-loop` |
| Data | `data-integrity` · `stats-advisor` |
| Review | `thesis-council` · `council-triage` · `revision-execute` |
| Assembly | `format-compliance` · `manuscript-assemble` |
| Defense | `defense-package` · `mock-panel` |
| Academe | `consultation-revision` · `proposal-revision` · `final-revision` |
| Support | `adviser-translate` · `guideline-ingest` · `submission-preflight` · `thesis-dashboard` |

### 9.2 Council seats (11) and support agents (6)

Seats 1–9 are fixed. Seat 10 is chosen by the profile's `discipline_family`.

| # | Seat | Mandate |
|---|---|---|
| 1 | `format-auditor` | Profile compliance: typography, headings, front matter, tables, figures, equations, pagination, units, citation format |
| 2 | `gap-analyst` | Research gaps, unsupported claims, structural completeness, logical breaks, absolute gap claims |
| 3 | `citation-auditor` | Source credibility, recency, claim relevance, format, coverage, orphans and missing entries |
| 4 | `detail-scrutiny` | Every number, spec, equation, table entry, figure label, variable, unit; cross-section contradictions |
| 5 | `cohesion-inspector` | Objective→method→result→conclusion traceability, literature-to-design linkage, terminology, tense, abstract fidelity |
| 6 | `validity-judge` | Whether the design can answer its question; controls, confounds, baseline, duration, replication, conclusion scope |
| 7 | `methodology-inspector` | Rigor and reproducibility; declared versus executed protocol |
| 8 | `statistics-judge` ★ | Whether the data structure supports the declared test; degrees of freedom, power, resolution floors, exploratory inflation |
| 9 | `ethics-reviewer` ★ | Human and animal subjects, consent, review status, data protection, safety, conflicts, disclosure |
| 10 | `domain-validator-{stem,social,life}` | Discipline-matched technical validation |
| 11 | `adviser-synthesizer` | Consolidation, deduplication, tiering, sequencing, convergence signal, commendations |

★ New. Neither existed in the original council; both correspond to critical findings that first
surfaced at run 9.

Support: `mechanical-sweeper` (deterministic pre-pass), `source-verifier` (DOI plus claim
support), `title-scout` (literature-grounded topic proposals), `mock-panelist` (live
adversarial examiner).

### 9.3 Commands (19)

`/thesis-init` · `/add-school` · `/status` · `/dashboard` · `/sources` · `/draft` ·
`/data-check` · `/council` · `/triage` · `/fix` · `/feedback` · `/consultation` ·
`/proposal-revision` · `/final-revision` · `/compliance` · `/assemble` · `/defense-prep` ·
`/mock-panel` · `/preflight`

### 9.4 The academe track

The council simulates a panel. It does not replace the checkpoints a programme actually grades
against, and those checkpoints have different stakes, different participants, and different
required outputs.

| Stage | Participants | What it gates | Output |
|---|---|---|---|
| Consultation | Adviser | Nothing formally; shapes everything | Running log, located edit memos |
| Proposal defense | Panel of 3–5 | Whether data collection may begin | Revised proposal chapters, compliance matrix |
| Final defense | Panel of 3–5 | Signatures, and therefore graduation | Revised full manuscript, compliance matrix |

Comments from these stages enter the same ledger with `source` of `adviser`, `panel-proposal`,
or `panel-final`, attributed to the person who raised them, and each requires a `disposition`
before it can close: `implemented`, `partial`, `addressed-differently`, `declined`, or
`further-work`. Declining is a legitimate disposition; leaving one blank is not, and
`/preflight` blocks while any comment is undecided.

---

## 10. State model

Three files in the student's own git-tracked thesis folder.

**`findings.jsonl`** — one object per finding: stable ID, opening run and version, seat,
severity, theme, location, the quoted passage, the finding, the action, owner (`os` or
`author`), status, closing run and version, recurrence list, and supersession reference.

Status: `open` · `author-action` · `fixed` · `deferred` · `wontfix` · `regressed` ·
`superseded`.

Invariants: nothing is deleted; a quote is required at MAJOR and above; a re-observed open
finding appends a recurrence rather than creating a duplicate; a re-observed fixed finding
flips to `regressed` and keeps its ID.

**`THESIS_STATE.md`** — rendered from the ledger, never hand-edited.

**`DIRECTIVES.md`** — the author's recorded decisions. These supersede council findings about
judgement. They cannot supersede an unbalanced equation, a citation to a source that says
something else, an analysis undefined on the data, a contradiction between two numbers, a
missing reference entry, or an ethics obligation.

### Precedence

1. **Factual reality** — an unbalanced equation, a citation to a source that says something
   else, an analysis undefined on the data, contradictory numbers, a missing reference entry,
   an ethics obligation. Nothing overrides these.
2. **Academe feedback** — adviser and panel comments. Cannot be closed by an author directive
   or dismissed by a council seat; each requires a disposition.
3. **Author directives** — the student's recorded decisions, over council findings about
   judgement.
4. **Council findings.**

The person signing the approval page outranks the reviewer simulating them.

### Defense-readiness gate

- Zero open CRITICAL findings
- Every adviser and panel comment carries a disposition
- Zero open CRITICAL author-action items
- Zero placeholders or unfilled figures and tables
- Every citation resolves to an entry; every entry cited
- Compliance sweep returns no CRITICAL items
- **The last two council runs opened no new CRITICAL findings**

The last condition is the one that would have changed the source project's history. It forces
the loop to demonstrate convergence rather than assume it.

---

## 11. Cost model

| Tier | Seats |
|---|---|
| `quick` | Mechanical Sweeper · Format Auditor · Detail Scrutiny |
| `standard` | Quick plus Gap Analyst · Citation Auditor · Validity Judge · Synthesizer |
| `full` | All ten specialists plus the Synthesizer |

Scope is chapter-addressable. Seats needing a whole-document view — Cohesion and the
Synthesizer — always receive a generated structural map even in chunked mode, so cross-chapter
contradictions stay visible. Each seat checkpoints to the ledger as it returns; `--resume` runs
only the seats that never reported.

---

## 12. The interface

`/dashboard` builds a self-contained HTML control panel from the live state files: the
readiness verdict as the headline, the eight phases with the current one marked and each
explained in one plain sentence, findings filterable by severity and status, the author-action
queue with each item's age in cycles, a convergence chart with a plain-language verdict, the
school-profile picker as a dropdown, and the two or three commands that make sense right now
with copy buttons and cost notes.

**Stated limitation, on the page itself:** a web page cannot execute Claude Code commands. The
dashboard shows state and hands over copy-ready commands. In the desktop app, plain words reach
the same skills.

It is a snapshot. `/status` rebuilds it, and the page carries its generation timestamp.

---

## 13. Vulnerability register

The four the owner ruled on, plus fourteen found while reading the project history and
reviewing the built artifact.

| # | Vulnerability | Evidence | Mitigation |
|---|---|---|---|
| V1 | State ledger drifts from reality | `task_state.json` froze at run 9 with criticals open while V16 shipped | Git-tracked append-only ledger; state rendered, never hand-written; `/status` verifies against the manuscript |
| V2 | Council finds new critical classes late | Ethics, thermal conflation, and twelve missing references all first appeared at run 9 | Statistics and Ethics as permanent seats; deterministic sweeper first; convergence gates readiness |
| V3 | Unbounded cost | Nine full-council runs on a full manuscript | Tiers, chapter scoping, per-seat checkpointing, `--resume` |
| V4 | Fabricated or misapplied citations | A source cited as a review of one field was a single-system study of another | Two-part verification: existence *and* claim support; failures block assembly |
| V5 | A wrong profile enforced confidently | Students transcribe their own guidelines | Every rule cites its source; unsourced rules are advisory; `--lint-profile`; CI lint |
| V6 | Document round-trip corruption | A "(Repaired)" file exists in the source project folder | Never edit in place; media checksums before and after; validate the output opens; keep N−1 |
| V7 | Correlated blind spots across seats | All seats share a base model; isolated is not independent | Disjoint mandates with explicit exclusions; a deterministic non-model sweeper; mandatory quoting; cross-run regression detection |
| V8 | Endless polish, no stopping rule | ~30 minor items per run, nine runs | Explicit gate; `deferred` as a first-class status; the OS states when to stop |
| V9 | Author-action items evaporate | An item opened at run 7 was still open at run 9 | Blocking input to `/preflight`; age in cycles shown everywhere; items over two cycles called out by name |
| V10 | Chunked review hides cross-chapter contradictions | A criterion reported unmet in a table and met in the conclusion | Structural map injected into cohesion and synthesis seats regardless of scope |
| V11 | Prompt injection via sources | The OS reads user PDFs and web pages | Source content is data; embedded instructions are reported, never followed |
| V12 | The OS helps the student overreach | Conclusions exceeded what the data could support | `data-integrity` runs before results drafting; Statistics and Validity are mandatory at `full`; every "cannot support" comes with the narrower claim that can |
| V13 | Context block is a single point of failure | A wrong specification propagated to three locations | Spec sourcing required in `THESIS_CONTEXT.md`; drift re-check when it changes |
| V14 | Plan limits kill a run mid-council | Realistic on smaller plans | Per-seat checkpointing; `--resume`; `quick` tier |
| V15 | Institutional AI rules vary and may prohibit this | Universal | `POLICY.md`; policy recorded at init; disclosure appendix at preflight |
| V16 | A topic proposed on an invented gap | New risk introduced by the intake phase | `title-scout` must evidence every gap with real retrievable literature, or mark the topic unverified |
| V17 | Author precedence used to wave away real errors | New risk introduced by the feedback loop | Directives supersede judgement only; an explicit list of six categories they cannot supersede, enforced at triage and reported |
| V19 | A guideline document is misread and the wrong rules enforced confidently | New risk introduced by `/add-school` | Every extracted rule tagged with its source section; rules inferred from a template or exemplar tagged as inferred; unreadable pages reported separately from silent sections; unsourced rules stay advisory |
| V20 | A panel comment is quietly dropped | The most consequential failure at the final stage — it costs a signature | Academe comments cannot be closed without a disposition; `/preflight` blocks on any undecided one; the compliance matrix has a row per comment, never a merged row |
| V18 | The dashboard goes stale or is mistaken for a control surface | New risk introduced by the UI | Generation timestamp on the page; rebuilt by `/status`; an on-page statement that it cannot execute commands |

### Known limitations of the artifact itself

Stated plainly, because a register that only lists solved problems is marketing.

- **Gates are conventions, not code.** A skill saying assembly is blocked while citations are
  unverified is an instruction the model follows, not an enforced constraint. It is a strong
  convention. It is not a lock.
- **No behavioural eval suite.** Nothing yet tests that the council actually finds seeded
  defects in a fixture manuscript. `scripts/lint.py` checks structure only. This is the largest
  gap in v1 and the first thing v1.1 should close.
- **Twenty-two skills is a wide trigger surface.** Overlapping descriptions can route a request
  to the wrong skill. Descriptions were written to be disjoint; this needs real-use validation.
- **The ledger is model-written.** Malformed JSON or a duplicated ID is possible. A validator
  for `findings.jsonl` belongs in v1.1.
- **Model routing is declared per agent** and assumes those models are available. Behaviour on
  a plan without access to the strongest model is untested.
- **Only one profile is complete.** The UPLB CEAT profile is sourced to every article. The
  generic profiles are partial by design, and every other institution is a contribution away.

---

## 14. Success metrics

| Metric | Target |
|---|---|
| Install to first council run | Under 10 minutes |
| Council cycles to readiness gate | ≤ 4 (source project needed 9) |
| New CRITICAL classes appearing after cycle 2 | 0 |
| Findings lost between cycles | 0 |
| Unverified citations at `/assemble` | 0 |
| Compliance CRITICALs at `/preflight` | 0 |
| Profiles contributed by users within 6 months | ≥ 5 |

---

## 15. Roadmap

**v1.0 — shipped.** All nine phases. 22 skills, 17 agents, 15 commands, 4 profiles, the state
model, the dashboard, `POLICY.md`, structural lint in CI.

**v1.1 — shipped.** The academe track: `/consultation`, `/proposal-revision`, `/final-revision`,
compliance matrices, dispositions, and the precedence hierarchy. `/add-school` builds a profile
from any school's own guideline document.

**v1.2.** A behavioural eval suite: a fixture manuscript with seeded defects of each class, and
a check that each seat finds its own. A `findings.jsonl` validator. `/council --diff` reporting
only what changed since the last run. Two more discipline profiles.

**v2.0.** Profile contribution flow with rule-coverage reporting. Multi-author thesis support.
An adviser-facing review export. An optional Zotero/Mendeley bridge.

---

*Prepared from the completed and successfully defended thesis project of Edgar Joshua D.
Hernandez, UPLB CEAT Department of Electrical Engineering, July 2026.*
