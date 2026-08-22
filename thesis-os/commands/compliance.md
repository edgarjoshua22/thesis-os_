---
description: Sweep the manuscript against the school profile, or lint the profile itself
argument-hint: "[--lint-profile <slug>]"
---

Arguments: $ARGUMENTS

With `--lint-profile <slug>`, check the profile rather than a manuscript: unsourced rules,
internal conflicts, empty sections, missing discipline family, and rules contradicting the
declared citation style.

Otherwise invoke `format-compliance` on the current manuscript. Work rule by rule from the
profile, not front to back through the document — that is what finds all forty instances of a
systematic error rather than the first three.

Report what is compliant as well as what is not.

When the manuscript keeps failing on a rule the student says is wrong, lint the profile. The
profile is usually what is wrong.
