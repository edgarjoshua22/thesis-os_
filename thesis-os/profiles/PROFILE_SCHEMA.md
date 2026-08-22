# School profile schema

A profile is one markdown file with YAML front matter. It is the **only** place a
school-specific rule may live. No skill and no agent in this plugin hardcodes a formatting,
citation, or submission rule — they all read the active profile.

Profiles live in `profiles/`. The active profile is named in the student's `THESIS_STATE.md`.

## The rule that makes profiles trustworthy

**Every rule carries a `[source: ...]` tag naming the section of the official guideline
document it comes from.** A rule with no source tag is `unverified`: the compliance auditor and
the format seat report it at NOTE severity and say the rule was unsourced. They never fail a
manuscript on an unsourced rule.

This exists because the person writing the profile is usually a student transcribing their own
department's guidelines, and a confidently enforced wrong rule is worse than no rule.

## Front matter

```yaml
---
profile: <slug>                    # unique, kebab-case
institution: <full name>
department: <optional>
document_types: [thesis, dissertation, proposal, ...]
guideline_document: "<exact title and date of the official document>"
guideline_url: <optional>
citation_style: <APA 7 | IEEE | MLA 9 | Chicago 17 | Vancouver | ...>
discipline_family: stem | social | life | humanities
  # selects which Domain Validator seat the council convenes
language: <en | ...>
ai_policy: "<the institution's stated policy on AI assistance, recorded verbatim at init,
             or the string 'not recorded'>"
completeness: reference | partial | draft
  # reference = every section filled and sourced; partial = usable with gaps;
  # draft = contributed but unreviewed
---
```

## Body sections

All sections are optional. A missing section means "no rule recorded" — the auditor reports
nothing rather than guessing. Every line follows the form:

    - <rule key>: <value>   [source: <section reference>]

### `## Page`
paper, margins, font family, font size, font colour, line spacing, paragraph alignment,
first-line indent, binding allowance.

### `## Headings`
One entry per level. For each: alignment, case, weight, italics, numbering scheme, page
placement, and the vertical gap above and below.

### `## Preliminary pages`
The required pages in required order, plus per-page rules: title page contents and positions,
approval page signatory blocks and wording, abstract word limit and header block, list-page
column layout.

### `## Body structure`
The required chapter list in required order, the required subsections of each, and the
new-page-per-chapter rule.

### `## Tables`
Border rules, title position and case, label format, numbering scheme, units in headings,
decimal consistency, footnote and source placement, continued and landscape handling, and the
vertical spacing when placed inline.

### `## Figures`
Caption position and case, label format, numbering scheme, note and source lines, alignment,
and inline spacing.

### `## Equations`
Label format and placement, the term-definition block, alignment, and inline spacing.

### `## Pagination`
Numeral style and position for preliminary and body pages, and which pages carry suppressed
("imaginary") numbers.

### `## Units and numbers`
The unit system, value-unit spacing, symbol case, decimal and grouping conventions, range
notation, dimension notation, and any non-SI units permitted.

### `## Citations`
Style name and edition, in-text form, reference list ordering and indent, DOI form, and any
local deviation from the base style.

### `## Appendices`
Lettering or numbering, label prefixes, divider pages, and title format.

### `## Submission`
File formats, naming convention, who submits to whom, deadlines relative to defense, binding
and cover specification, and required signatures.

### `## Local quirks`
Anything that does not fit above. Panels have habits that are not in any document; record them
here and mark them `[source: departmental practice]`, which counts as unverified.

## Contributing a profile

1. Copy `_template.md`.
2. Fill only what your official guideline document actually states, and tag each rule.
3. Run `/compliance --lint-profile <slug>` to check for unsourced rules and internal conflicts.
4. Set `completeness: draft` and open a pull request. A profile is more useful contributed
   incomplete than kept private and perfect.
