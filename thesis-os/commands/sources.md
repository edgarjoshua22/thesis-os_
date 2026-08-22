---
description: Analyse reference coverage, verify every citation, or rebuild the reference list
argument-hint: "gap | verify | build"
---

Arguments: $ARGUMENTS

- `gap` — invoke `source-gap-analysis`. Which domains the study depends on, how well each is
  covered, and what still needs finding.
- `verify` — invoke `source-verify`. Resolve every citation and confirm each source supports
  the claim attached to it.
- `build` — invoke `reference-build`. Assemble, order, and format the reference list.

With no argument, run `gap` then `verify`, and report both.

Never invent a source to fill a gap. Describe the search that would find one.
