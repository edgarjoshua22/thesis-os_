---
name: revision-execute
description: Apply mechanically-resolvable findings to the manuscript, version it safely, verify the output opens with all embedded media intact, and log what was applied versus what still needs the author. Use after triage to work through the fix queue, or when a student asks to apply council recommendations to their document.
---

# Revision execute

Applies what can be applied. Everything else goes back to the author with the reason.

## Safety first — this is not optional

Document round-trips corrupt files. It happened in the project this system was built from; a
file named "(Repaired)" is still sitting in that folder.

Every run:

1. **Work on a copy.** Never edit the current manuscript in place.
2. **Inventory embedded media before editing** — count and checksum every image, chart, and
   object.
3. **Write to a new version file.** `manuscript/v05.docx`, never overwriting `v04`.
4. **Validate after writing.** The file is a well-formed archive, the document part parses,
   and the media inventory matches the pre-edit inventory exactly.
5. **If validation fails, discard the output and report.** Do not hand the student a file that
   may be corrupt. Fall back to producing an edit list they apply by hand.
6. **Keep every previous version.** Storage is cheap; a lost manuscript is not.

## What to apply

Only findings with `owner: os`. In this order, because order reduces conflicts:

**Global mechanical passes first** — one operation each, across the whole document. Unit
spacing. Range and dimension notation. Label separators. Terminology normalisation. Caption
case. Tense conversion. Doing these first means later local edits are made against already-
correct text.

**Then structural fixes** — section numbering, cross-reference alignment, list regeneration,
reference list re-sorting, hanging indents.

**Then local text edits** — one finding at a time, each recorded.

**Then insertions** — discussion paragraphs, callouts, deviation statements, caveats. These
come last because they are the most likely to need the student's judgement, and because
inserting text shifts everything below it.

## Claim-level caveats

Some findings require a caveat at every location a claim appears, not one paragraph in the
limitations section. A confound acknowledged once while comparative claims proceed elsewhere
as if it did not exist has not been acknowledged.

When a finding says a caveat must be enforced at the claim level: find every location the
claim appears, insert the caveat at each, and list every location in the log. If you cannot
find them all with confidence, say so and hand the remainder to the author.

## What not to apply

- Anything with `owner: author`.
- Anything requiring data the student has not produced.
- Anything that changes a technical claim, a number, or a conclusion. Draft the replacement,
  show it, and let them decide. This is their thesis and their name.
- Anything superseded by a directive.
- Anything you are not confident you can apply without breaking the document.

For each, write it to the author-action queue with what specifically is needed.

## The log

Write `council/edit_run_<N>.md`:

- Input version, output version, council run applied.
- A table of every finding: ID, status (applied, partial, skipped), and what was done.
- Everything requiring author action, with what is needed and how old the item is.
- Media inventory before and after.
- Output file size and validation result.

Update `findings.jsonl`: applied findings become `fixed` with the closing version recorded.
Partial ones stay open with a note.

Commit.

## After

Tell the student what changed, what still needs them, and what to run next. If author-action
items are blocking, say which, and say that another council run will not resolve them —
running the council again on a document with three unresolved author items produces three
recurrences and no progress.
