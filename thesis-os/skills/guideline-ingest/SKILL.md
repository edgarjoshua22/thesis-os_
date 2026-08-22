---
name: guideline-ingest
description: Build a school formatting profile automatically from an uploaded guideline document — a departmental handbook PDF, a formatting manual, a Word template, a sample approved manuscript, or photographs of a printed handbook. Extracts every rule, tags each with the section it came from, reports what it could not find, and generates a linted profile. Use when a student's institution is not in the profile list, when they upload their school's formatting rules, or when a department reissues its guidelines.
---

# Guideline ingest

The profile architecture only pays off if adding a new school is easy. This skill turns "here
is my department's handbook" into a working profile in one pass.

Read the `pdf` skill before opening a PDF and the `docx` skill before opening a Word document.

## What you can ingest

| Input | How to treat it |
|---|---|
| Official formatting manual (PDF or Word) | The best case. Every rule sourced to a real section number. |
| Departmental handbook chapter | Same, but check whether it defers to a larger institutional manual — chase that first. |
| A Word or LaTeX template the department distributes | Rules are implied by the file, not stated. Measure them, then mark every rule `[source: inferred from departmental template]`. |
| An approved sample manuscript | Weakest source. Measure it, mark every rule `[source: inferred from departmental exemplar]`, and tell the student these are inferences a panel could contradict. |
| Photographs or scans of a printed handbook | Fine. Read them, but say which pages were illegible rather than guessing at what they said. |
| A style name only ("we use APA 7") | Not a profile. Start from `generic-apa7` and ask what the department adds on top — every department adds something. |

## Method

**1. Establish what the document actually governs.** Some manuals cover the whole manuscript;
some cover only citations and defer page layout elsewhere. Some cover several document types
with different rules for each. Read the scope statement before extracting anything, and ask the
student which document type applies to them.

**2. Walk the schema, not the document.** Open `profiles/PROFILE_SCHEMA.md` and work through its
sections in order — page, headings, preliminary pages, body structure, tables, figures,
equations, pagination, units and numbers, citations, appendices, submission. For each, search
the source document for the governing rule.

Working schema-first rather than reading front-to-back is what produces a complete profile.
Reading the document linearly produces a profile shaped like the document, with silent holes
everywhere the document happened not to mention something.

**3. Tag every rule with its source.** Section number, article, page — whatever the document
provides. This is not optional. A rule with no source tag is advisory and will never fail a
manuscript, which is the correct and safe behaviour.

**4. Separate mandatory from recommended.** Most manuals distinguish "shall" and "must" from
"should" and "preferred". Tag the recommended ones `[preferred]` — the compliance auditor caps
those at MAJOR and never reports them as CRITICAL.

**5. Record what you could not find.** Explicitly, as a list. Sections you left empty because
the document is silent are a normal and expected outcome; sections you left empty because you
could not read the page are a different thing and the student needs to know which is which.

**6. Set the metadata.** `discipline_family` decides which domain reviewer the council convenes,
so ask if the document does not make it obvious. Set `completeness` honestly: `reference` only
if every schema section is filled and sourced, `partial` if usable with gaps, `draft`
otherwise.

**7. Ask for the AI policy.** Every ingest is a chance to record the institution's stated
position on AI assistance. Ask, record it verbatim, or record "not checked" and say to check.

**8. Lint it.** Run `/compliance --lint-profile <slug>` and fix what it reports before handing
over.

## When the school needs more than a profile

Most do not. A profile covers page setup, headings, front matter, tables, figures, equations,
pagination, units, citations, appendices, and submission — which is nearly every rule any
manual states.

Generate an additional skill only when the school has a genuinely structural requirement the
schema cannot express. Real examples: a mandated chapter that does not exist elsewhere and has
its own internal rules; a required certification or clearance page with a prescribed approval
workflow; a discipline-specific reporting standard the department enforces; a bilingual
abstract with different rules per language.

When that happens, write it as a focused skill named `<slug>-<thing>` — for example
`uplb-ceat-appendices` — that the profile references under `## Local quirks`. Keep it narrow.
A school-specific skill that duplicates what the profile already says is maintenance debt.

## Capturing the unwritten rules

Ask the student directly: what do the panels in your department actually insist on that is not
in this document? Every department has habits no manual records — a discussion paragraph under
every figure, a particular callout phrasing, a preferred chapter title, a table style the
manual permits but the panel dislikes.

Record these under `## Local quirks` tagged `[source: departmental practice]`. They count as
unsourced, so they are advisory, but they are often the difference between a manuscript that is
technically compliant and one the panel accepts without comment.

## Output

Write `profiles/<slug>.md`. Then report:

- Which schema sections were filled, and from which part of the source document.
- Which were left empty because the document is silent.
- Which were left empty because the source was unreadable.
- Every rule marked inferred rather than stated, and why that matters.
- The lint result.

Offer to make it the student's active profile, and encourage them to contribute it back so the
next student in their department does not repeat this.
