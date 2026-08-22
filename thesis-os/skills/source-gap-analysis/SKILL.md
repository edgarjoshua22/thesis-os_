---
name: source-gap-analysis
description: Audit a reference collection for coverage gaps before drafting. Clusters sources by the topics the study depends on, counts real coverage per cluster, flags thin clusters, identifies sources that are weak or off-topic, and lists what still needs finding. Use when a student has collected papers and wants to know if they have enough, asks whether their literature is sufficient, is preparing a review of literature, or before drafting any chapter that carries citations.
---

# Source gap analysis

A review of literature fails in one of two ways: a domain the study depends on has no
literature behind it, or a claim rests on one paper. Both are visible before drafting starts,
and both are cheap to fix then and expensive to fix later.

## Input

The student's reference collection — a list, a bibliography file, a folder of PDFs, or the
working list `topic-primer` produced.

## Method

**1. Derive the clusters from the study, not from the papers.** Read `THESIS_CONTEXT.md` and
list every domain the study depends on: each technology, each phenomenon, each method, each
material, each population. The clusters are the things the manuscript will have to justify.
Deriving clusters from the papers instead produces clusters that describe what the student
happened to collect, which is the opposite of what you want.

Add three clusters that students consistently forget:

- The justification for each setpoint, threshold, or parameter value the design chose.
- The prior art the study is implicitly claiming to improve on.
- The method itself — the calibration procedure, the analysis technique, the instrument — each
  of which needs a primary source, not just use.

**2. Assign each source to clusters.** A source may serve several. Record what specific claim
it can support, not just its title.

**3. Score each source.** Peer-reviewed journal article; peer-reviewed conference paper;
standard; monograph; thesis; technical report; datasheet; web page. Note its year and whether
it is foundational or merely old. Note the venue's standing where you can establish it, and
say how you established it — never assert an impact factor you have not looked up.

**4. Count real coverage per cluster.** Count only sources that genuinely support a claim in
that cluster. A tangentially related paper counted for coverage produces false confidence.

**5. Flag.** A cluster with fewer than three genuinely supporting peer-reviewed sources is a
gap. A cluster whose only support is a datasheet, a web page, or a single source is a gap
regardless of count.

## Output

**Coverage table.** Cluster, count, quality mix, verdict, and what is missing.

**Gaps.** For each, what specific claim currently has no support, and the search terms that
would find it. Be concrete enough that the student can run the search.

**Weak sources.** Sources that will not survive a citation auditor: predatory venues,
unretrievable items, web pages standing in for scientific evidence, datasheets supporting
scientific claims rather than component specifications.

**Salvageable.** Sources currently unused that could support a narrow, specific claim
somewhere. Say which claim.

**Over-reliance.** Any single source carrying more than its share, particularly one carrying
the gap claim or a setpoint justification.

**To verify.** Sources whose venue standing or retrievability could not be confirmed.

## Rules

Never add a source that does not exist. If a gap needs filling, describe the search; do not
invent the result.

Never assert a journal metric you have not verified. "Unverified" is an acceptable and honest
value.

Hand the output to `source-verify` before any of it reaches the manuscript.
