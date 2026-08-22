# findings.jsonl — schema

One JSON object per line. Append-mostly: a finding is updated in place only to change its
`status`, `closed_*` fields, and `recurrences`. Nothing is ever deleted.

The file is git-tracked. Its history is the record of how the manuscript got better.

```json
{
  "id": "F-0042",
  "opened_run": 3,
  "opened_version": "v13",
  "seat": "statistics-judge",
  "severity": "CRITICAL",
  "theme": "research-conclusions",
  "location": "Ch.4 §4.6.2, Table 4-11",
  "quote": "one-way ANOVA (a = 0.05) was applied to the mass-loss data",
  "finding": "n = 1 per cell leaves zero error degrees of freedom; the F-test is undefined.",
  "action": "Replace inferential language with descriptive comparison and effect sizes.",
  "owner": "os",
  "status": "open",
  "closed_run": null,
  "closed_version": null,
  "recurrences": [3, 5, 7],
  "superseded_by": null,
  "source": "council",
  "raised_by": null,
  "stage": null,
  "disposition": null
}
```

## Fields

| Field | Meaning |
|---|---|
| `id` | Stable, never reused. `F-0001` upward. |
| `opened_run` | Council run number that first opened it. |
| `opened_version` | Manuscript version it was found in. |
| `seat` | Which agent found it. |
| `severity` | `CRITICAL` · `MAJOR` · `MINOR` · `NOTE` |
| `theme` | Grouping key for reports: `formatting`, `front-matter`, `citations`, `data-integrity`, `research-conclusions`, `methodology`, `engineering`, `statistics`, `ethics`, `cohesion`, `prose` |
| `location` | Where in the manuscript. As specific as the seat could make it. |
| `quote` | The exact passage. **Required.** A finding with no quote is not a finding. |
| `finding` | What is wrong, in one to three sentences. |
| `action` | The specific change that resolves it. |
| `owner` | `os` — mechanically applicable. `author` — needs data, a decision, or a human act. |
| `status` | See below. |
| `closed_run` / `closed_version` | Set when status becomes `fixed`. |
| `recurrences` | Run numbers in which this finding was re-observed while open. A long list means it keeps being missed. |
| `superseded_by` | Directive ID, when an author directive resolves it. |
| `source` | Where the finding came from: `council` · `sweeper` · `compliance` · `verifier` · `adviser` · `panel-proposal` · `panel-final`. The last three are academe feedback and outrank everything except factual reality. |
| `raised_by` | Name and role of the person who raised it, for academe feedback. Panels remember who said what. |
| `stage` | `consultation` · `proposal-defense` · `final-defense`, for academe feedback. |
| `disposition` | Required for academe feedback before resubmission: `implemented` · `partial` · `addressed-differently` · `declined` · `further-work`. Each non-`implemented` disposition needs a written justification in `action`. |

## Status values

| Status | Meaning |
|---|---|
| `open` | Live. Counts against the readiness gate at CRITICAL. |
| `author-action` | Live, and only the author can resolve it. Counts against the gate at CRITICAL. Surfaced in every `/status` with its age. |
| `fixed` | Resolved and verified in a named version. |
| `deferred` | Consciously postponed. Does not count against the gate at MINOR or MAJOR; a deferred CRITICAL still blocks. |
| `wontfix` | Rejected with a reason. |
| `regressed` | Was `fixed`, then re-observed. Treated as `open` and reported loudly — a regression means an edit undid an earlier fix. |
| `superseded` | Resolved by an author directive. Kept for the record. |

## Precedence

When two things conflict, this is the order:

1. **Factual reality.** An equation that does not balance, a citation to a source that says
   something else, an analysis undefined on the data, two numbers that contradict each other, a
   missing reference entry, an ethics obligation. Nothing overrides these. They stay open.
2. **Academe feedback** — `source` of `adviser`, `panel-proposal`, or `panel-final`. These
   cannot be closed by an author directive and cannot be dismissed by a council seat. They must
   each receive a `disposition`. Declining one is a legitimate disposition; ignoring one is not.
3. **Author directives.** The student's recorded decisions supersede council findings about
   judgement — framing, scope, emphasis, structure, style.
4. **Council findings.** Everything the review panel produced.

A council finding that contradicts an adviser or panel comment is closed as `superseded`, with
the comment's ID recorded. The person grading the thesis outranks the reviewer simulating them.

## Invariants the tooling maintains

1. No finding is deleted.
2. `quote` is non-empty for every finding at MAJOR or above.
3. A finding re-observed while `open` appends to `recurrences`; it does not create a new ID.
4. A finding re-observed while `fixed` flips to `regressed` and keeps its ID.
5. `THESIS_STATE.md` is rendered from this file and never edited by hand.
6. No academe finding may reach `fixed` without a `disposition`.
7. `/preflight` blocks while any academe finding at any severity lacks a `disposition`.
