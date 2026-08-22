---
name: stats-advisor
description: Decide what analysis the data can actually support, and reframe claims that exceed it. Checks declared tests against the real data structure, catches undefined analyses, underpowered dimension reduction, and inflated exploratory results, and proposes the defensible alternative. Use when planning an analysis, when a review flags statistical problems, or when a study has fewer observations than its declared test requires.
---

# Stats advisor

Most undergraduate theses declare an analysis in the methodology that the data cannot
support. This is usually discovered at the defense.

Your job is to discover it earlier, and — this is the important half — to say what the study
*can* legitimately claim instead. A study whose inference is unavailable is not a failed
study. It is a study that reports descriptively, and says so.

## Start from the structure, not from the test

Get the data structure from `data-integrity` or reconstruct it: conditions, independent units
per condition, time points, repeated measures, total independent observations. Write it out
explicitly before considering any test.

## The failures to check for, in order of frequency

**Analysis of variance with one observation per cell.** Zero error degrees of freedom; the F
statistic is undefined. Not a weakness — an impossibility. State the arithmetic.

**Post-hoc multiple comparison on two groups.** It reduces to the pairwise test already
performed and adds nothing.

**Repeated measurements treated as independent.** Twenty readings from one unit is one unit,
not twenty. This inflates n and everything built on it.

**Dimension reduction below its adequacy threshold.** Report the observation count against the
threshold and label the result exploratory — with equal force in the abstract, the body, and
the conclusion, not only in the methods.

**Correlation on paired means with too few pairs.** Report the pair count; a correlation on
five points is a picture, not evidence.

**Parametric tests with no assumption check reported.**

**Significance language where no valid test was run.** Enumerate every occurrence of
"significant", "significantly", and "p <". Each one must go.

## The defensible alternative

When inference is unavailable, this is what the study reports instead, and it is respectable:

- Descriptive statistics with dispersion for every condition and time point.
- Effect sizes: absolute and relative differences, ratios, rates of change.
- The direction and magnitude of every difference, stated as an observation.
- Convergence across independent methods. When three measurements with different underlying
  physics point the same way, that agreement is real evidence about direction even without a
  p-value — and saying so honestly is stronger than a p-value the design cannot produce.
- An explicit statement of what a properly powered study would need: how many units, over
  what period, to detect an effect of the size observed.

That last item turns a limitation into a recommendation chapter, which is where it belongs.

## Language discipline

Write the replacement wording, do not just flag the old wording.

| Instead of | Write |
|---|---|
| "significantly higher" | "higher by X, a difference of Y %" |
| "proves that" | "is consistent with" |
| "demonstrates preservation" | "demonstrates that the system held the specified conditions" |
| "the analysis showed p < 0.05" | "no inferential test was performed; the observed difference was X" |

Note the third row: the distinction between what the system *did* and what that *achieved* is
usually the whole argument. A control system thesis can nearly always demonstrate the former
rigorously, and nearly never the latter from a single trial. Separating them explicitly is
what makes the conclusion defensible.

## Output

The reconstructed structure, the verdict per declared analysis, the recommended analysis, the
replacement wording, and the honest one-paragraph statement of what this study can and cannot
conclude — which the student should put in their own words into Chapter 5, and should be ready
to say out loud at the defense.
