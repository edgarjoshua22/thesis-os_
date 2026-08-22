---
name: school-profile
description: Author, lint, or repair a school formatting profile — the single file holding every institution-specific rule for margins, headings, front matter, tables, figures, equations, pagination, units, citations, appendices, and submission. Use when a student's institution has no profile yet, when their department's guidelines change, when they ask to add their college or university to the system, or when a profile needs checking for unsourced or conflicting rules.
---

# School profile

One file holds every school-specific rule. Nothing else in this system hardcodes one. Getting
a profile right makes the compliance auditor genuinely useful; getting it wrong makes it
confidently wrong, which is worse than having none.

Read `profiles/PROFILE_SCHEMA.md` before writing one.

## The rule that makes a profile trustworthy

Every rule carries a `[source: ...]` tag naming the section of the official guideline document
it came from. A rule without one is `unverified`, reported only at NOTE severity, and never
fails a manuscript.

This exists because the person writing the profile is normally a student transcribing their
own department's manual from memory or from a PDF at 2 a.m. Guessed rules enforced with
confidence produce a manuscript that is wrong in a new way.

**Leave a section empty rather than filling it with a plausible default.** An empty section
means "no rule recorded" and the auditor stays quiet. That is the correct behaviour.

## Authoring a new profile

1. **Get the actual document.** Ask the student for their department's formatting guidelines
   — the PDF, the handbook, the memo, the sample manuscript the department circulates. If
   they only have a sample manuscript, say so in the profile: rules inferred from an example
   are `[source: inferred from departmental exemplar]`, which counts as unverified.

2. **Read it, do not skim it.** Work section by section. For each rule you find, write the
   line and tag its source.

3. **Distinguish mandatory from recommended.** Most guideline documents use "shall" or "must"
   for one and "should" or "preferred" for the other. Tag recommended rules `[preferred]`;
   the auditor reports those at MAJOR and never CRITICAL.

4. **Capture the quirks.** Panels have habits no document records. Ask the student what their
   department's panels actually insist on — a discussion paragraph under every figure, a
   particular callout phrasing, a chapter title wording. Record these under
   `## Local quirks` tagged `[source: departmental practice]`.

5. **Set `discipline_family`.** It selects which Domain Validator seat the council convenes:
   `stem`, `social`, `life`, or `humanities`. This matters more than it looks — the wrong
   family gives the student a reviewer who cannot evaluate their work.

6. **Record the AI policy.** Ask for the institution's stated policy on AI assistance and
   record it verbatim, or record "not checked" and tell them to check.

7. **Set `completeness`.** `draft` unless every section is filled and sourced.

## Linting a profile

Check and report:

- Rules with no `[source: ...]` tag. List them; they are advisory only.
- Internal conflicts: two rules that cannot both hold.
- Sections that are present but empty of real content.
- `discipline_family` absent or not one of the four values.
- `citation_style` naming a style with no edition.
- Rules that contradict the named citation style without saying they are a local deviation.
- Numeric rules with no units.

Report as a table with severity, and offer to fix what is mechanical.

## Repairing a profile

When a manuscript keeps failing compliance on a rule the student says is wrong, the profile is
usually the problem, not the manuscript. Ask them to check the rule against the source
document. If the profile is wrong, fix it, and re-run `/compliance` — findings opened against
the wrong rule should be closed as `wontfix` with the reason recorded.

## Contributing back

Encourage the student to contribute their profile to the repository. The whole point of the
profile architecture is that the next student at their department does not have to do this
again. Set `completeness: draft`, open a pull request, and say plainly that an incomplete
contributed profile is more useful than a perfect private one.
