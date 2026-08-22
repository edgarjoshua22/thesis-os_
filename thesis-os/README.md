# Thesis OS

**An agentic operating system for writing, reviewing, and defending a thesis.**

Install it, describe your thesis once, and you get a standing examination panel, a formatting
enforcer that knows your school's rules, a citation verifier, a statistics referee, and a
defense coach — all of which remember what they told you last time.

## Who this is for

Any thesis, in any discipline, at any institution. Undergraduate or master's. Engineering,
social science, life science, humanities — the review panel swaps in a domain specialist to
match, and every formatting and citation rule comes from a school profile you pick or write.
It works whether you have a topic already or are starting from nothing.

It was built by working backwards from one completed engineering thesis that went from a
scored reference list to a successful oral defense in four months. That thesis is the testbed,
not the subject: every component here exists because something in that project needed it, or
because something in that project went wrong. Nothing about coffee, Peltier modules, or one
Philippine university is baked into the system — that is what the profile architecture is for.

---

## Install

```
/plugin marketplace add <your-github-username>/thesis-os
/plugin install thesis-os
```

Then:

```
/thesis-init
```

Works in Claude Code and in the Claude desktop app. If you would rather not type commands at
all, run `/dashboard` — it gives you a page with buttons that copy the commands for you, and
in the desktop app you can just say what you want in plain words.

---

## What it does

**Starts you from nothing.** `/thesis-init` asks your degree, what you are interested in, what
equipment and access you actually have, and how long you have. Then it goes and reads real
literature and comes back with four to six candidate topics — each with a working title, the
papers that establish the gap, what you would physically do, what it costs, and the single most
likely way it fails. It also asks whether you are writing a proposal or a full study, because
that changes everything downstream.

**Teaches you your own topic before you write about it.** `topic-primer` builds a domain map,
what the field already knows, the methods it uses, the numbers it considers normal, and where
your thesis actually enters the conversation. Students who skip this write a Chapter 2 they
throw away.

**Reviews like a panel, not like a chatbot.** `/council` convenes ten independent specialists —
formatting, research gaps, citations, detail precision, cohesion, research validity,
methodology, statistics, ethics, and a domain validator matched to your discipline. They run in
parallel, isolated from each other, and every finding must quote the passage that prompted it.
Then an adviser agent synthesizes them into one ordered plan.

**Never loses a finding.** Every issue gets a stable ID and a status, tracked from the run that
opened it to the version that closed it, in a git-tracked ledger. Items only you can resolve
are queued separately with their age in review cycles, because those are the ones that vanish.

**Tells you when to stop.** A defense-readiness gate with six conditions, one of which is that
the last two review runs opened no new critical problems. A falling total finding count while
new classes of problem keep appearing means the review has not finished — and that is exactly
the trap this system was built to close.

**Enforces your school's rules, not a generic template.** Every formatting, citation, and
submission rule lives in one swappable profile file. Ships with a complete UPLB CEAT 7th
Edition profile, generic APA 7, generic IEEE, and a template for yours.

**Verifies every citation twice.** Once that the source exists, and once that it actually says
what your sentence claims it says. The second check is the one nobody runs, and it is the one
that catches a paper cited as a review of one field when it is a single-system study of
another.

**Catches statistical overreach before your panel does.** A dedicated statistics seat
reconstructs your data structure and checks whether the test you declared is even defined on
it. When it is not — and for undergraduate work it frequently is not — it writes the
defensible descriptive alternative instead of just saying no.

**Translates vague adviser comments into located edits.** "The technical discussion is thin"
becomes a memo listing every place it applies, with the exact paragraph to insert, written in
your voice, using only sources already in your reference list.

**Tracks what the academe actually said.** Three revision containers matching the checkpoints
your programme grades you at: `/consultation` for the running adviser feedback between
defenses, `/proposal-revision` for the panel comments that gate data collection, and
`/final-revision` for the ones that stand between you and signatures. Every comment is recorded
verbatim with who raised it, and every comment gets a disposition — implemented, partial,
addressed differently, declined with justification, or blocked. Each stage produces the
compliance matrix your panel reads at resubmission, with each row verifiable in thirty seconds.
Nothing can be submitted while a comment sits undecided.

**Takes any school's rules from a PDF.** Point `/add-school` at your department's handbook,
formatting manual, distributed template, or an approved sample manuscript, and it builds the
profile — walking the schema rather than the document, tagging every rule with the section it
came from, and telling you plainly what it could not find.

**Prepares the defense properly.** Slide content separated from a spoken script, a timing map
that fits your allotted minutes, and a question drill mined from your own manuscript's
weaknesses — every critical finding you fixed or accepted is a question the panel may ask. Then
`/mock-panel` puts you in front of an examiner who follows up when you hedge.

---

## Commands

| Command | What it does |
|---|---|
| `/thesis-init` | Topic, title, proposal or full study, school profile, working folder |
| `/add-school` | Build a formatting profile from your school's own handbook |
| `/status` | Where you stand: gate, findings, author queue, convergence |
| `/dashboard` | Visual control panel — progress, findings, copy-ready commands |
| `/sources gap\|verify\|build` | Coverage analysis · citation verification · reference list |
| `/draft <section>` | Draft a section from verified sources and your own material |
| `/data-check` | What your data can actually support, before you write results |
| `/council [tier] [--scope]` | Convene the review panel |
| `/triage` | Fold a council run into the ledger |
| `/fix` | Apply the mechanical findings, safely versioned |
| `/feedback <what you want>` | Record your direction — it outranks the council |
| `/compliance` | Sweep against your school profile |
| `/assemble` | Build the full manuscript |
| `/defense-prep` | Deck, script, timing, question drill |
| `/mock-panel` | Rehearse against an examiner who pushes back |
| `/consultation` | Capture adviser feedback and work it to closure |
| `/proposal-revision` | Proposal defense comments — the gate before data collection |
| `/final-revision` | Final defense comments, then the submission gate |
| `/preflight` | Final gate before submitting |

---

## Cost

`/council` spawns many agents at once. It is the expensive operation here, and pretending
otherwise would waste your plan limits. Three tiers:

| Tier | Seats | Use it |
|---|---|---|
| `quick` | 3 | Between edits. Catches the mechanical majority cheaply. |
| `standard` | 7 | Your normal cycle. |
| `full` | 11 | First run, before a defense, after a structural change. |

Scope it with `--scope ch4` so a two-hundred-page manuscript never goes whole to eleven
reviewers. Every seat checkpoints as it returns, so if you hit a limit mid-run, `--resume`
finishes it instead of starting over.

Start with `quick` and a single chapter. Run `full` when it matters.

---

## Your school's rules

A profile is one markdown file holding every institution-specific rule, and it is the only
place such a rule is allowed to live. Nothing in this plugin hardcodes a margin, a caption
format, or a citation style.

Every rule carries a `[source: ...]` tag naming the section of your official guideline document
it came from. **A rule with no source tag never fails your manuscript** — it is reported as
advisory. This exists because the person writing a profile is usually a student transcribing
their own department's manual at 2 a.m., and a confidently enforced wrong rule is worse than no
rule at all.

Shipped: `uplb-ceat-7th` (complete, sourced to every article), `generic-apa7`, `generic-ieee`,
and `_template.md`.

**Yours is missing? Point it at your handbook.** `/add-school path/to/your-handbook.pdf` builds
the profile for you. Or copy the template and fill it in by hand. Either way, run
`/compliance --lint-profile` and open a pull request. Set `completeness: draft` — an
incomplete contributed profile is far more useful than a perfect private one, and the next
student in your department will not have to do this again.

---

## Where your work lives

```
your-thesis/
├── THESIS_CONTEXT.md      the canonical description of your study
├── THESIS_STATE.md        rendered ledger — never hand-edit
├── DIRECTIVES.md          your decisions; these outrank the council
├── findings.jsonl         every issue, forever
├── dashboard.html         the visual panel
├── sources/  data/  drafts/  manuscript/  defense/  council/
```

Git-tracked. Every manuscript version is kept; nothing is overwritten.

---

## Honesty

**This is not a ghostwriter.** It will not invent data, results, or sources, and it will not
draft a results chapter without real data. Those are design constraints of the skills, not
compliance theatre — a thesis built on invented material collapses at the defense, with your
name on it.

**It is not an AI-detection evasion tool.** The prose editor exists to make academic writing
read like competent academic writing. It is not documented or configured as anything else, and
that capability will not be added.

**Your institution's rules override everything here.** Policies on AI assistance differ, and
some prohibit it. `/thesis-init` asks for yours and records it. `/preflight` generates a
disclosure appendix. Read [POLICY.md](POLICY.md) before you start. Checking your department's
rule is a five-minute question that can otherwise end very badly.

---

## Origin

Built from *Design and Development of a Peltier-Based Multi-Parameter Control System for the
Preservation of Brazil Santos Medium-Roast Arabica Coffee* — UPLB College of Engineering and
Agro-Industrial Technology, Department of Electrical Engineering, defended July 2026.

That project ran nine review cycles across sixteen manuscript versions. It worked. It also
had four documented failure modes, and each one is a feature here: the state ledger froze while
work continued, so state is now a git-tracked append-only ledger; entire classes of critical
problem were first found on the ninth cycle, so statistics and ethics are now permanent seats
and a convergence condition gates the defense; cost was unbounded, so runs are tiered and
resumable; and one source was actively misrepresented in the manuscript, so citations are now
verified for claim support and not merely for existence.

See [QUICKSTART.md](QUICKSTART.md) for a step-by-step walkthrough, and [PRD.md](PRD.md) for the full design, including the vulnerability register.

MIT licensed. Contributions welcome, profiles most of all.
