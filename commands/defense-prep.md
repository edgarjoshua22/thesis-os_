---
description: Build the defense package — slides, script, timing map, and the question drill
argument-hint: "[minutes] [slides]"
---

Invoke the `defense-package` skill.

Arguments: $ARGUMENTS

Ask for the allotted time, the expected slide count, and who is on the panel with each
member's field, if not given.

Keep the slide content and the spoken script separate on every slide. Give every slide a time
and make the total fit with slack.

Mine the anticipated questions from `findings.jsonl` — every MAJOR and CRITICAL finding,
whether fixed or accepted as a limitation, is a question the panel may ask. Guessed questions
are worth much less.

Write each answer direct answer first, reason second, honest limitation third.

Offer `/mock-panel` afterwards.
