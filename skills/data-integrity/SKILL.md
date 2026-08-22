---
name: data-integrity
description: Audit the study's data against what the manuscript claims from it, before any results chapter is drafted. Checks whether declared metrics were actually collected, whether a baseline exists, whether reported precision is below instrument resolution, whether replication supports the declared analysis, and whether every promised measurement appears. Use after data collection and before drafting results, or when a review flags missing or implausible data.
---

# Data integrity

Run this before drafting results, not after. Every problem it finds is cheaper to handle in
the methodology than in a defense.

## The declared-versus-executed table

The single most valuable output. Read the methodology chapter and list everything it promises:
every metric, every measurement interval, every panel session, every analysis, every trial.
Then check the data and the results against each one.

Three outcomes per item: **delivered**, **partially delivered**, or **not delivered**.

Anything not delivered must be declared in the manuscript as a deviation, in the body, with a
reason. A metric that appears in the methodology with a full protocol and never appears again
is the finding that panels seize on, because it looks like something was hidden. It usually
was not — it usually broke, or the equipment was unavailable — and saying so plainly costs the
student almost nothing. Saying nothing costs them a lot.

## Baseline

Is there a true pre-treatment measurement, taken before conditions diverged? A first
measurement taken after divergence is not a baseline. If there is none, every longitudinal
statement must be reframed as a trend from the first measurement onward, and the words
"initial" and "baseline" must not be attached to it unqualified.

## Replication and the data structure

Reconstruct it explicitly and write it down: conditions, independent units per condition,
time points, repeated measures per unit, total independent observations.

This number governs everything the study can conclude. Compute it from the actual procedure,
not from the sample count — if each sampling event consumes one unit per condition, then
there is one independent unit per condition per time point regardless of how many
measurements were taken on it.

Hand this structure to `stats-advisor` before any analysis is declared.

## Reported precision against instrument resolution

For every reported statistic, compute the instrument's resolution floor from its stated
specification. A standard deviation below one least-significant-bit is quantisation, not
stability, and any examiner with an instrumentation background will say so within seconds.

Report the honest bound instead: the instrument's stated accuracy, not the arithmetic of
identical readings.

## Physically implausible values

Flag data that cannot be right:

- A change of exactly zero across a period in which the underlying physics guarantees change.
- A value outside the instrument's stated range.
- A variance of zero across repeated independent measurements.
- Baselines that differ between conditions before any treatment could have acted.
- A quantity that moves in the wrong direction for the mechanism claimed.

For each, give the likely cause: insufficient resolution, the wrong thing measured, a
procedural error, a transcription error. Most of these are recoverable if caught now.

## Completeness of the series

Gaps in a logged series need an explanation and a quantification: how many observations lost,
what fraction of the total, and whether the loss is random or concentrated in a period that
matters. A gap concentrated in the interval where the interesting thing happened is a
different problem from a gap spread evenly.

## Proxy validity

Where an instrument or index stands in for the quantity of real interest, is the substitution
validated? An unvalidated proxy supports a trend claim within one condition. It does not
support a quantitative claim about the thing it proxies for, and it does not support a
comparison between conditions whose baselines differ.

## Output

Write findings into `findings.jsonl` with `owner: author` for anything needing data or a
decision, and `owner: os` for anything that is a wording fix.

Then give the student the summary they need: what the data can support, what it cannot, and —
for each thing it cannot — the narrower claim it can support instead. That last part is what
turns this audit from bad news into a plan.
