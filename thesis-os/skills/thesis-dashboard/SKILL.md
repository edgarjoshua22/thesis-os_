---
name: thesis-dashboard
description: Build a visual control panel for the thesis — a self-contained HTML page showing phase progress, the readiness gate, findings by severity, the author-action queue, the school-profile picker, and one-click-copy commands for every next step, in plain language for people who do not want to live in a terminal. Use when a student asks for a dashboard, a UI, an overview, or a simpler way to see where their thesis stands, and offer it at the end of thesis-init.
---

# Thesis dashboard

Not everyone is comfortable in a terminal, and nobody enjoys reading a JSONL file. This builds
a page a student can actually look at.

## Be honest about what it is

A web page cannot run Claude Code commands. Say this plainly the first time you produce the
dashboard, rather than letting the student discover it.

What the dashboard does:

- Shows exactly where the thesis stands, from live state files.
- Explains every phase in plain language, so the student knows what each step is for.
- Gives a copy button for every command, so running one is a copy and a paste rather than
  remembering syntax.
- Lets them see and switch the active school profile.
- Shows every finding, filterable, sortable, and readable.

What it does not do: execute anything. The student copies a command and pastes it into their
Claude session. In the desktop app they can also just say what they want in plain words —
"run the council on chapter 4" reaches the same skill as `/council standard --scope ch4`, and
the dashboard says so.

## Building it

Read `templates/dashboard.html`. It is a complete self-contained page that reads a JSON blob
embedded at build time.

1. Load `THESIS_STATE.md`, `findings.jsonl`, `DIRECTIVES.md`, `THESIS_CONTEXT.md`, and the
   list of available profiles.
2. Build the data object: identity, phase, version, profile, gate conditions with status,
   findings array, author-action queue with ages, directives, version history, and the
   convergence series.
3. Inject it into the template at the `__THESIS_DATA__` marker.
4. Write to `dashboard.html` in the thesis folder.
5. Deliver it, and publish it as an Artifact if that tool is available in the session so it has
   a stable URL they can reopen from any device. Republishing to the same path keeps the same
   URL, so the dashboard updates in place rather than accumulating copies.

## What it must show

**Where am I.** The eight phases, with the current one marked and each described in one plain
sentence. A student three weeks in should be able to look at this and know what comes next
without reading documentation.

**Am I ready.** The readiness gate, condition by condition, pass or fail, with the number that
decides it. This is the headline; put it at the top.

**What is wrong.** Findings, filterable by severity, theme, status, and seat. Each shows its
location, the quoted passage, what is wrong, and what to do. Sorted with CRITICAL first.

**What only I can fix.** The author-action queue, separately and prominently, with the age of
each item in cycles. These are the items that disappear, and age is what makes them visible.

**Is it getting better.** The convergence series: new CRITICAL findings opened per run. A
simple bar per run. If it is not trending to zero, the page says so in words.

**Which rules am I being held to.** The profile picker as a dropdown listing every profile in
`profiles/`, with the active one selected, showing its institution, citation style, and
discipline family. Changing the selection does not switch the profile by itself — it produces
the command to do it, which the student copies. Include the option that their school is not
listed, which produces the command to build a profile.

**What do I do next.** Given the phase and the gate, the two or three commands that actually
make sense right now, each with a copy button and a sentence saying what it does and roughly
what it costs.

## Design

Follow `artifact-design` guidance when publishing as an Artifact. Beyond that:

- The gate verdict is the largest thing on the page. Everything else is detail.
- Severity colour must survive both light and dark themes, and must not be the only channel
  carrying the information — label it too.
- Tables scroll inside their own container. The page body never scrolls sideways.
- No external requests. Everything inline.
- Readable on a phone. Students check this in transit.

## Refreshing

The dashboard is a snapshot. Rebuild it after every council run, every triage, and every fix
pass. `/status` rebuilds it as its last step. Say when it was generated, on the page.
