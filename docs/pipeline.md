# The pipeline

Thirteen phases, each with a gate. Modes ([modes.md](../skills/research-paper/references/modes.md))
run the subset they need; only `write` and `revise` run nearly all of them.

The gate is the point. A phase is not done because you did the work, it is done
because a checkable condition holds. Work does not move forward while an earlier
gate is failing.

| Phase | Gate | Reference |
|---|---|---|
| 0 Intake and inventory | The thesis is one sentence, or the absence of one is the finding | — |
| 1 Research framing and novelty | A thesis with a mechanism, a named falsifier, the closest-work difference | [ideation.md](../skills/research-paper/references/ideation.md) |
| 2 Venue targeting | A venue and cycle chosen, with the gap to competitiveness written down | [targeting.md](../skills/research-paper/references/targeting.md) |
| 3 Compliance and desk-rejection | Zero fatal issues, or the fatal issues are the whole report | [venues.md](../skills/research-paper/references/venues.md) |
| 4 Thesis and positioning | Title, abstract, intro, and conclusion express one thesis, and a pitch sentence someone can repeat | [architecture.md](../skills/research-paper/references/architecture.md), [marketability.md](../skills/research-paper/references/marketability.md) |
| 5 Claim-evidence matrix | No claim in the abstract lacks a pointer to evidence | [evidence.md](../skills/research-paper/references/evidence.md) |
| 6 Architecture and drafting | Page 1 answers what, why, why hard, what is new, what proves it | [architecture.md](../skills/research-paper/references/architecture.md), [structure.md](../skills/research-paper/references/structure.md) |
| 7 Experiments and evidence | Every claim has an experiment that could have falsified it | [evidence.md](../skills/research-paper/references/evidence.md) |
| 8 Professional figures | Figure 1 carries the contribution without the text | [diagrams.md](../skills/research-paper/references/diagrams.md) |
| 9 Reference integrity | Every entry verified or named as unverified; coverage checked | [citations.md](../skills/research-paper/references/citations.md) |
| 10 Critical self-review | No fatal issue survives; every major one fixed or accepted in writing | [critical-review.md](../skills/research-paper/references/critical-review.md) |
| 11 Human-voice prose | The claim inventory diffs clean; the linter score drops | [prose.md](../skills/research-paper/references/prose.md) |
| 12 Artifacts and package | The submission checklist holds and the main paper stands alone | [artifacts.md](../skills/research-paper/references/artifacts.md) |

Then the post-submission modes: rebuttal, OpenReview discussion, camera-ready, and
resubmission after a rejection.

## What is distinctive

Most paper advice is a checklist of section headings. Five things here go past that.

### Framing before drafting (Phase 1)

Most rejected papers were decided before anyone wrote a word: the work is fine, the
framing never found the claim a reviewer would care about. The phase forces a thesis
in the shape *we show that X because MECHANISM, which means CONSEQUENCE*, then tests
it: would anyone bet against it, does the mechanism appear, what experiment could
refute it.

It also fixes the contribution type explicitly, because reviewers judge against the
type. Doing empirical-analysis work and writing it as a new-method paper is what
earns the "incremental method" review.

### Venue targeting with real profiles (Phase 2)

Twenty-one venues in [`venues.json`](../skills/research-paper/assets/venues.json),
each with page limit, format, anonymity and preprint policy, rebuttal style,
required statements, typical cycle months, and what that venue's reviewers weight
most. `check_paper.py --venue mlsys` prints the profile and checks against it.

Every field is marked as a default to verify. A confidently stated stale deadline is
worse than no deadline, and venue rules move every year.

The phase also covers what people learn the hard way: preprint policies that
interact with anonymity, choosing the primary area and keywords that decide who
reviews you, and when a rolling-review venue is the right home rather than a
consolation prize.

### Figures as evidence (Phase 8)

Reviewers skim the title, Figure 1, the main table, and the captions before reading
a word of the method. This phase treats that as engineering: a figure taxonomy tied
to the question each type answers, four Figure 1 patterns that work, the sizing math
that decides whether your 6pt axis labels survive a two-column layout, the Okabe-Ito
colorblind-safe palette, `booktabs` table design, caption craft, and the axis-honesty
rules that separate a persuasive plot from a misleading one.

Two assets ship so figures start consistent instead of being made consistent later:
a TikZ style block with one place to restyle every diagram, and a matplotlib style
sheet matched to paper geometry.

### Reference integrity (Phase 9)

Three questions the tooling usually conflates. **Does the entry exist**, with the
right authors, venue, and year? **Does the cited work support the claim attached to
it**, at that setting and in that direction? **Is the coverage right**, meaning the
closest works are cited and differentiated and concurrent work is acknowledged?

`check_references.py` does the mechanical layer: duplicate keys, missing fields,
`et al.` collapsed into an author field, unbraced acronyms BibTeX will lowercase,
malformed DOIs, arXiv entries with a published version, cited keys with no entry,
and entries shaped like a citation nobody verified. `--list-unverifiable` ranks what
to check by hand.

The rest is judgment, and the rule is absolute: never write a citation you have not
confirmed. Unconfirmed works become `[CITATION NEEDED]`, never a plausible guess.

### Critical self-review (Phase 10)

The phase that changes outcomes. It opens with the **author self-review**: read the
paper cold, in one sitting, as if a competitor wrote it, and answer ten questions in
writing. The one that does the work is *what am I hoping no reviewer looks at
closely?* Every author has an answer, and writing it down forces the choice between
fixing it, scoping around it, and disclosing it.

Then four personas read for different failures: the **expert** checks novelty,
baselines, and hidden assumptions; the **adjacent reviewer** checks whether it lands
outside your subfield; the **skeptic** hunts overclaiming, leakage, and
cherry-picking; the **reproducer** asks whether the paper alone is enough to rebuild
the result.

Then the red team, against ten named artifact hypotheses (tuning asymmetry,
contamination, variance, confounded ablation, metric artifact, judge bias, and the
rest); severity ranking with effort estimates; seven-dimension scores; and the
area-chair meta-review, including the champion sentence a supportive reviewer would
need in the discussion. If no such sentence exists, the paper's problem is
positioning, not polish.

A review that returns only polite suggestions has failed, and the skill is told to
say so.

### The prose pass (Phase 11)

Runs [human-voice](https://github.com/stephenoffer/human-voice), vendored into this
repo, in its academic register. It cuts vacuity, uniform sentence rhythm,
rule-of-three padding, significance inflation, vague attribution, and the "in
conclusion" recap.

What it will not touch: numbers, units, citations, equations, notation, claim scope,
and any hedge that carries real scientific uncertainty. "Under the assumptions of
Theorem 2" is scope, not throat-clearing. The pass adds voice, never facts, and the
gate is a claim-inventory diff that must come back all zeros.

## Coverage

Where each part of writing a paper lives.

| Stage | Covered in |
|---|---|
| Idea, novelty, prior art, scope, feasibility | `ideation.md` |
| Venue choice, deadlines, keywords, preprint policy | `targeting.md`, `venues.json`, `venues.md` |
| Anonymity, templates, desk-reject risks | `venues.md`, `check_paper.py` |
| Title, abstract, intro, related work, method, theory, limitations, ethics | `architecture.md` |
| Page budget, content balance, density, the section arc | `structure.md` |
| Naming, title craft, the pitch, findability, what breaks trust | `marketability.md` |
| Experiment design, baselines, statistics, leakage, human eval, LLM judges | `evidence.md` |
| Figures, diagrams, tables, captions, color, typography | `diagrams.md`, assets |
| Photographs, qualitative grids, insets, annotation, tool aesthetics | `diagrams.md` |
| Per-seed variance, confidence intervals, wins inside the noise | `stats_summary.py` |
| Bibliography, citation existence and support, coverage | `citations.md`, `check_references.py` |
| Self-review, reviewer simulation, red team, AC view | `critical-review.md` |
| Writing quality and the machine signature | `prose.md`, vendored `human-voice` |
| Supplementary, code, data, model cards, checklists | `artifacts.md` |
| Timeline, authorship, version control, submission mechanics | `lifecycle.md` |
| Rebuttal, discussion, camera-ready, resubmission | `rebuttal.md`, `camera-ready.md`, `targeting.md` |
