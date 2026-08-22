---
name: manuscript-assemble
description: Build the complete manuscript — front matter, chapters, references, appendices — into a single document formatted to the active school profile, preserving embedded media and validating the output. Use when a student asks to assemble, compile, build, or export their full thesis, or to regenerate front matter such as the table of contents and lists of tables and figures.
---

# Manuscript assemble

Read the `docx` skill before building a Word document; read the `pdf` skill before producing a
PDF. This skill decides what goes where and in what form; those skills handle the mechanics.

## Preflight — check before building

- Every citation verified. If `source-verify` has unresolved entries, mismatches, or citations
  with no reference entry, **report the block and name them.** The student can override with a
  directive, but the override is recorded.
- No placeholders. Run `mechanical-sweeper` and refuse to build a "final" while placeholders
  remain — say which and where.
- The profile loaded.
- Every drafted section present in `drafts/`.

## Order

From the profile's `## Preliminary pages` and `## Body structure` sections. Never from a
remembered convention — the order differs between institutions and getting it wrong is a
visible error on page one.

## Front matter

Build each page to the profile's specification. The recurring traps:

**Title page.** Every required element, in the required position, in the required case and
weight. The author's name in full, spelled identically here, on the cover, on the approval
page, in the abstract, and in the biographical sketch. Resolve every template alternative to
the actual document type. Leave nothing bracketed.

**Approval page.** Committee names spelled correctly and in the required form, designations
correct, signature lines equal in length, the introductory paragraph in the required case and
weight with the document type resolved. Wet signatures are scanned in later by the student;
leave the space and say so.

**Table of contents and lists.** Generate from the actual headings and captions rather than
maintaining them by hand. If the output format uses updatable fields, generate the field and
tell the student explicitly that they must update it in their word processor before printing —
an unupdated field in a submitted manuscript is a common and avoidable embarrassment.

**Abstract.** Word limit, single paragraph, required header block sequence, adviser line
spacing, no citations. Check the word count and report it.

**Acronyms.** Include only if the profile's threshold is met. Include acronyms, not equation
variables — a symbol defined in a `where:` block is not an abbreviation.

## Body

Chapters in profile order, each starting on a new page. Heading levels formatted per profile.
Tables, figures, and equations formatted and numbered per profile, with their discussion
paragraphs in place.

## Pagination

The part most likely to go wrong. Preliminary and body numeral styles and positions per
profile, and suppressed numbers on every page the profile names. Suppression usually requires
a section break before each chapter with a different-first-page setting — a single continuous
section cannot do it, which is why it is almost always wrong.

## Appendices

Divider pages, lettering, label prefixes on every appendix table and figure, and each appendix
starting on a new page. Check that in-body cross-references use the prefixed form too.

## Output and validation

Write to `manuscript/v<NN>.<ext>`. Never overwrite an existing version.

Validate before handing it over: the file opens, the media inventory matches, the page count
is plausible, and the front-matter lists agree with the body. If validation fails, say so and
do not present the file as finished.

## Report

Version written, what was included, front matter regenerated, anything that could not be
completed and why, and the required manual steps — field updates, signature scanning, binding.
