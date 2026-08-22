# Contributing

The most useful thing you can contribute is **your school's formatting profile**.

## Contributing a profile

1. Copy `profiles/_template.md` to `profiles/<your-slug>.md`.
2. Fill only what your department's official guideline document actually says. Delete any line
   you cannot source. An empty section means "no rule recorded", which is safe. A guessed rule
   is not.
3. Tag every rule with `[source: <section reference>]`. Untagged rules are treated as advisory
   and never fail a manuscript.
4. Set `discipline_family` — it selects which domain reviewer the council convenes.
5. Set `completeness: draft`.
6. Run `/compliance --lint-profile <your-slug>`.
7. Open a pull request.

An incomplete profile is worth contributing. A student at your department with a partly-filled
profile is much better off than one starting from nothing.

## Contributing a council seat

New seats are welcome where an entire class of review is missing — not where an existing seat
could be improved. A seat needs:

- A mandate stated in one sentence.
- An explicit list of what is **not** its job. Overlapping seats produce duplicate findings and
  dilute every seat's signal.
- The standing rules from `agents/_SHARED.md`: quote the passage, do not manufacture issues,
  stay in your lane.
- A note on which `discipline_family` values should convene it.

## Contributing a skill

Skills should do one thing that a student would recognise as a task. Before adding one, check
whether an existing skill should grow instead — twenty-two focused skills is already a lot of
surface, and a skill nobody triggers is worse than no skill.

## What will not be merged

Anything whose purpose is to defeat AI-detection systems, misrepresent authorship, or generate
research data. See [POLICY.md](POLICY.md).

## Reporting

Bugs, unclear documentation, and profiles that enforce the wrong rule are all worth an issue.
The last one especially — a profile that is confidently wrong is the most damaging failure
this system can have.
