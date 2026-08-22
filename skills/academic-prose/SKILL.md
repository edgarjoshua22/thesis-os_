---
name: academic-prose
description: Edit thesis prose for academic register and readability — removing filler, inflated symbolism, promotional language, vague attribution, mechanical parallelism, and other tells of unedited machine drafting, while preserving every technical fact, number, and citation. Use after drafting any section, when writing reads as generic or padded, or when an adviser comments on tone or style. A prose editor, not a detection-evasion tool.
---

# Academic prose

What this skill is for: a thesis chapter should read like a competent engineer or scientist
wrote it — direct, specific, and free of padding. Drafts frequently arrive inflated, hedged,
and mechanically parallel, whether a person or a machine wrote them, and the fix is the same
either way.

What this skill is not for: it is not a tool for defeating AI-detection systems, it is not
documented or configured as one, and no such capability will be added. Institutional policies
on AI assistance differ and some prohibit it outright; that is between the student and their
department, and `POLICY.md` says so. Editing prose to read well is ordinary academic work.
Editing prose to disguise its origin is a different thing and not what this does.

## Method

Run the `humanizer` skill first if it is available in the session — it carries the detailed
pattern catalogue. Then apply the thesis-specific passes below.

### Preserve absolutely

Every number, unit, specification, citation, equation, variable name, and defined term. If an
edit would change a technical fact, do not make the edit. When a sentence is badly written
*and* technically load-bearing, rewrite the sentence around the fact, and show the student the
before and after.

### Cut

**Filler openers.** "It is important to note that", "It should be emphasised that", "In
today's world", "This section will discuss". Delete and start with the substance.

**Inflated significance.** "Revolutionary", "cutting-edge", "groundbreaking", "plays a vital
role in", "stands as a testament to". A thesis earns significance from results, not adjectives.

**Vague attribution.** "Studies show", "researchers have found", "it is widely known". Either
name the source or drop the claim.

**Hollow analysis.** A clause that describes an action and stops without saying what followed
from it. "The system operates by cycling the modules, demonstrating effective control" says
nothing. Say what was demonstrated, with the number.

**Mechanical parallelism.** Three-item lists everywhere, every paragraph the same length,
every section opening the same way. Vary it.

**Negative parallelism.** "Not only X but also Y", "It is not just A, it is B". Rarely earns
its structure.

**Hedge stacking.** "May potentially possibly indicate". One hedge, chosen deliberately, or
none.

**Restated headings.** A paragraph whose first sentence paraphrases the heading above it.

### Sharpen

Passive voice where the actor matters and the profile allows naming it. Nominalised verbs
back into verbs. Abstract nouns replaced by the concrete thing. Long sentences carrying three
claims split into three.

### Respect the author

Read the manuscript's established voice and edit toward it, not toward a generic ideal. If the
student writes short declarative sentences, do not make them long. If they avoid a
construction — a punctuation mark, a rhetorical figure — keep avoiding it. Their adviser knows
how they write.

### Respect the profile

Point of view, tense, and any prohibited constructions come from the active profile. Third
person where required. Past tense for completed methods and results. No contractions.

## Output

The edited text, plus a short change summary grouped by category with counts. Where a change
alters meaning even slightly, flag it separately and explicitly for the student's decision —
they are the author, and a stylistic edit that changes a claim is not a stylistic edit.
