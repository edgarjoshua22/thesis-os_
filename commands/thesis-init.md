---
description: Start a thesis from nothing — topic, title, proposal or full study, school profile, and working folder
argument-hint: "[--profile <slug>]"
---

Invoke the `thesis-intake` skill.

Arguments: $ARGUMENTS

If `--profile <slug>` is given, skip the profile-selection stage and use that profile from
`profiles/`. Everything else still runs.

If a `THESIS_CONTEXT.md` already exists in the working folder, do not overwrite it. Report
what is already set up, ask what the student wants to change, and go only to the stages that
matter.

Finish by running `thesis-dashboard` so they have somewhere to look that is not a terminal.
