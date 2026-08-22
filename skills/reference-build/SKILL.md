---
name: reference-build
description: Assemble and repair a reference list in the profile's citation style — single correct ordering, complete entries, hanging indents, DOI form, orphan and missing-entry detection. Use when a student needs their reference list built, sorted, formatted, or checked, when in-text citations do not match the list, or as the final step before manuscript assembly.
---

# Reference build

The reference list is checked by every panel and is where sloppiness is most visible.

Style comes from the active profile's `citation_style`. Never assume APA.

## Build

1. **Collect the true citation set.** Extract every in-text citation from the manuscript. That
   set, not the student's collected library, defines what belongs in the list.

2. **Diff both ways, and report before doing anything else.**
   - Citations with no entry — the manuscript is incomplete until each is written.
   - Entries never cited — orphans. Remove them, or find where they belong. Do not leave
     them; an orphan reference reads as padding.

3. **Build each entry** from verified metadata, in the profile's style. Never reconstruct an
   entry from memory of what the paper probably was.

4. **Order once, correctly.** Alphabetical by first author surname for author-date styles;
   citation order for numeric styles. Check the result is a *single* sequence — two
   concatenated alphabetical runs is the classic copy-paste artefact and it is instantly
   visible to anyone scanning the list.

5. **Apply the mechanics** the profile specifies: hanging indent, spacing, alignment,
   italicisation, DOI form, page ranges, issue numbers, retrieval dates where required.

## Checks worth running every time

- Identifier form consistent and current, not a legacy resolver prefix or a bare number.
- Author name capitalisation consistent for particles and prefixes across every entry by the
  same author.
- Multi-work-same-author-same-year suffixes present and matching the in-text citations.
- Unpublished and grey material carrying the descriptor the style requires.
- Web sources carrying retrieval dates where the style requires them.
- Every entry retrievable, not just well-formed.

## Missing information

Every style has templates for missing author, date, title, or source. Use the style's own
template. Never invent a date, an author, or a venue to complete an entry — an entry marked
"n.d." is correct; an entry with a guessed year is a fabrication.

## Output

The formatted list, plus a change log: what was added, removed, reordered, or corrected, and
what could not be completed and why. Write unresolved items into `findings.jsonl` as
author-action.
