---
name: format-compliance
description: Sweep a manuscript against the active school profile and report every deviation as CRITICAL, MODERATE, MINOR, or COMPLIANT — margins, fonts, headings, front matter, tables, figures, equations, pagination, units, citations, appendices, and submission requirements. Use when a student asks whether their manuscript follows their school's format, before any submission, or as the cheap first pass before a full council run.
---

# Format compliance

Deterministic, profile-driven, and cheap. Run it often. Panels reject on formatting, and
formatting is the one class of problem that can be fully resolved before anyone reads a word
of the argument.

## Method

Work from the profile section by section, not from the manuscript front to back. For each
rule, search the manuscript for violations of that specific rule.

This ordering matters. A linear read catches the first three instances of a systematic error
and misses the other thirty-seven. A rule-driven sweep finds all forty and reports them as one
item with a count, which is also how they get fixed — with one operation.

Spawn `mechanical-sweeper` for the enumerable categories: placeholders, numbering sequences,
cross-reference integrity, citation-to-entry matching, unit spacing, caption case, front-matter
list agreement, duplication, and residual future tense.

Then work the rules the sweeper cannot check: page setup, heading level formatting, front-page
contents and wording, table and figure structure, equation layout, pagination behaviour
including suppressed page numbers, appendix labelling, and submission requirements.

## Severity

| Severity | Meaning |
|---|---|
| CRITICAL | The manuscript will be rejected or sent back. Wrong page setup, missing required pages, template placeholder text left in a signature page, missing required contents on a title page. |
| MODERATE | A panel will notice and comment. Numbering inconsistency, missing hanging indents, subsection order deviating from the preferred sequence, page numbers not suppressed where required. |
| MINOR | Polish. Caption spacing, heading case, a missing table rule. |
| COMPLIANT | Confirmed correct. **Report these too.** |

Report what is compliant. A student who has just read thirty findings needs to know the
document is structurally sound, and it tells them where not to spend effort.

A rule marked `[preferred]` in the profile never exceeds MODERATE. A rule with no
`[source: ...]` tag never exceeds MINOR, and the report says the rule was unsourced.

## Categories that are wrong most often

Check these specifically; they account for most of what gets sent back:

- **Template residue on the title and approval pages.** Unchosen slash alternatives, bracketed
  instructions, an author name missing its middle name, a name spelled differently on three
  pages, a signatory name with a typo.
- **Suppressed page numbers.** Almost always missed, because it needs section breaks rather
  than a setting. Every chapter-opening page and the title and approval pages.
- **Reference list mechanics.** Hanging indent, single alphabetical sequence, alignment.
- **Appendix label prefixes.** Where the profile requires "Appendix Table A-1", finding
  "Table A-1" throughout is one global fix that also has to reach every cross-reference.
- **Unit and dimension notation.** Systematic and global.
- **Front-matter lists disagreeing with the body.** Different numbering separators, stale
  captions from an earlier draft, entries for tables that no longer exist.
- **Caption case.** Sentence versus title case, applied inconsistently between the captions
  and the front-matter lists.

## Output

Grouped by severity, then by category, with the exact rule, its source tag, the count, one
representative quote, and the fix. Mark each `owner: os` or `owner: author`.

Write findings into `findings.jsonl` under theme `formatting` or `front-matter`. Then re-render
`THESIS_STATE.md`.

## Linting a profile

`--lint-profile <slug>` checks the profile itself rather than a manuscript: unsourced rules,
internal conflicts, empty sections, missing `discipline_family`, and rules contradicting the
declared citation style. When a manuscript repeatedly fails on a rule the student insists is
wrong, lint the profile — the profile is usually what is wrong.
