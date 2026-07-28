# research-paper

![tests](https://github.com/stephenoffer/research-paper/actions/workflows/test.yml/badge.svg)
![python](https://img.shields.io/badge/python-3.9%2B-blue)
![license](https://img.shields.io/badge/license-MIT-green)

**A submission pipeline for AI/ML papers: gate on compliance, prove every claim,
build figures that carry the argument, get rejected in private before you get
rejected in public, and strip the machine signature out of the prose.**

`research-paper` is a Claude Code plugin. It takes a paper from an idea with
results to a submission package for NeurIPS, ICML, ICLR, CVPR, ACL, MLSys, or any
comparably selective venue. It also runs backwards: acceptance audits on a draft,
rebuttals against real reviews, and camera-ready preparation.

It does not promise acceptance. It makes the paper defend itself.

## The pipeline

Nine phases, each with a gate. Work does not move forward while an earlier gate is
failing, because polishing prose in a paper that will be desk-rejected for page
overflow is wasted effort.

| Phase | Gate |
|---|---|
| 0 Intake and inventory | The thesis is one sentence, or the absence of one is the finding |
| 1 Compliance and desk-rejection | Zero fatal issues, or the fatal issues are the whole report |
| 2 Thesis and positioning | Title, abstract, intro, and conclusion express one thesis |
| 3 Claim-evidence matrix | No claim in the abstract lacks a pointer to evidence |
| 4 Architecture and drafting | Page 1 answers what, why, why hard, what is new, what proves it |
| 5 Experiments and evidence | Every claim has an experiment that could have falsified it |
| 6 **Professional figures** | Figure 1 carries the contribution without the text |
| 7 **Critical review** | No fatal issue survives; every major one is fixed or accepted in writing |
| 8 **Human-voice prose** | The claim inventory diffs clean; the linter score drops |
| 9 Readiness and package | The full submission checklist holds |

Phases 6, 7, and 8 are the additions to the original skill this repo consolidates.

### Critical review

Phase 7 tries to reject the paper while there is still time to fix it. Four
personas read it for different failures: the **expert** checks novelty, baselines,
and hidden assumptions; the **adjacent reviewer** checks whether it lands outside
your subfield; the **skeptic** hunts overclaiming, leakage, and cherry-picking; the
**reproducer** asks whether the paper alone is enough to rebuild the result.

Then it red-teams the central claim against ten artifact hypotheses (tuning
asymmetry, contamination, variance, confounded ablation, metric artifact, judge
bias, and the rest), ranks every issue by expected score impact with an effort
estimate, scores seven dimensions, and writes the area-chair meta-review, including
the champion sentence a supportive reviewer would need in the discussion. If no such
sentence exists, the paper's problem is positioning, not polish.

A review that returns only polite suggestions has failed, and the skill is told to
say so.

### Professional figures

Reviewers skim the title, Figure 1, the main table, and the captions before they
read a word of the method. Phase 6 treats that as engineering: a figure taxonomy
tied to the question each type answers, four Figure 1 patterns that work, the
sizing math that decides whether your 6pt axis labels survive a two-column layout,
the Okabe-Ito colorblind-safe palette, `booktabs` table design, caption craft, and
the axis-honesty rules that separate a persuasive plot from a misleading one.

Two assets ship so figures start consistent: a TikZ style block with one place to
restyle every diagram, and a matplotlib style sheet matched to paper geometry.

### Human-voice prose pass

Phase 8 runs the [human-voice](https://github.com/stephenoffer/human-voice) skill,
vendored into this repo, in its academic register. It cuts vacuity, uniform
sentence rhythm, rule-of-three padding, significance inflation, vague attribution,
and the "in conclusion" recap. <!-- human-voice: ignore meta_commentary -->

What it will not touch: numbers, units, citations, equations, notation, claim
scope, and any hedge that carries real scientific uncertainty. "Under the
assumptions of Theorem 2" is scope, not throat-clearing. The pass adds voice, never
facts, and the gate is a claim-inventory diff that must come back all zeros.

## Install

```
/plugin marketplace add stephenoffer/research-paper
/plugin install research-paper@research-paper
```

Or clone into a project's `.claude/` directory:

```bash
git clone https://github.com/stephenoffer/research-paper.git
cp -r research-paper/skills/*  your-project/.claude/skills/
cp -r research-paper/commands/* your-project/.claude/commands/
```

No runtime dependencies. The checkers and tests run on the standard library.

## Use

```
/research-paper paper/main.tex                        # acceptance audit (default)
/research-paper paper/ revise venue: neurips          # the full pipeline
/research-paper "rewrite my abstract" section         # one section
/research-paper reviews.txt rebuttal                  # from pasted reviews
/research-paper paper/ camera-ready                   # accepted, now finish it
/research-paper "where should I submit" target        # venue targeting

/paper-review paper/main.tex venue: icml              # Phase 7 on its own
/paper-figures paper/figures/                         # Phase 6 on its own
/paper-figures "design Figure 1 for a verifier-guided memory method"
```

## The checkers

Two dependency-free scripts do the mechanical half, so the model spends its
attention on judgment instead of bookkeeping.

```bash
python3 skills/research-paper/scripts/check_paper.py paper/main.tex --venue neurips
```

```text
[FATAL] Email address in an anonymous submission: jane@example.edu
    at:  paper/main.tex:8
    fix: Remove it, or use the venue's anonymous author block.
[FATAL] Citation key with no bibliography entry: missingkey2024
    at:  paper/main.tex:21
    fix: Add the entry, or fix the key. A '[?]' in the PDF is a desk-reject risk.
[MAJOR] Figure 'fig:orphan' is never referenced in the text.
    at:  paper/main.tex:26
    fix: Reference it where it is discussed, or cut it.
```

It checks anonymity leaks, funding and acknowledgment text, placeholder markers,
undefined citation keys and uncited entries, broken cross-references, unreferenced
and uncaptioned floats, template modification, leaky LaTeX comments, and, for a
PDF, page count against the venue limit plus identifying metadata.

```bash
python3 skills/research-paper/scripts/check_figures.py paper/figures/ --column-width 3.25
```

```text
[MAJOR] Natural width 8.15 in must shrink to 40% to fit the column, shrinking all
        text with it.
[MAJOR] Smallest text is about 2.4 pt at final size (floor is 7 pt).
[MAJOR] #2CA02C and #D62728 are clearly different normally (dE 120) but collapse
        under deuteranopia (dE 12).
```

It reads PDF, PNG, JPEG, EPS, and SVG, and reports raster where vector belongs,
effective DPI at print size, text that shrinks below the legibility floor once
scaled into a column, missing embedded fonts, and color pairs that converge under
simulated color vision deficiency.

Both exit non-zero past a severity you choose with `--fail-on`, so they drop into
CI next to your paper build.

## What is in the box

```
skills/research-paper/
  SKILL.md                     the pipeline, gates, and operating principles
  references/
    venues.md                  per-venue defaults, all marked verify-before-trusting
    architecture.md            title through conclusion, section by section
    evidence.md                claim-evidence matrix, baseline fairness, statistics
    critical-review.md         Phase 7 in full
    diagrams.md                Phase 6 in full
    prose.md                   Phase 8, academic register and paper invariants
    rebuttal.md                what changes a reviewer's mind, and what backfires
    camera-ready.md            the part that gets rushed and then lives forever
    templates.md               every output format
  scripts/                     check_paper.py, check_figures.py
  assets/                      tikz-paper-styles.tex, paper.mplstyle
skills/human-voice/            vendored upstream skill (MIT), see VENDORED.md
commands/                      /research-paper, /paper-review, /paper-figures
tests/                         17 tests, standard library only
```

## Honest limits

- **Venue rules go stale.** Everything in `venues.md` is a default to verify against
  the current call for papers. Page limits move, checklists appear, and the skill
  says so rather than pretending otherwise.
- **The checkers see syntax, not science.** `check_paper.py` cannot tell that "the
  ACME internal cluster" identifies your employer, and neither script judges
  whether a baseline is fair or a figure earns its space.
- **Color vision simulation is approximate.** The dichromat model is the standard
  Viénot/Brettel/Mollon transform; real deficiency is a spectrum, so the tool
  reports a two-tier finding and leaves the call to you.
- **Nothing here fabricates.** When evidence is missing, the skill writes
  `[EXPERIMENT NEEDED]` or `[VERIFY]` and lists it, rather than inventing a number
  that reads well.

## Credits

The paper craft consolidates an earlier private `top-ai-paper` skill. The prose pass
is [human-voice](https://github.com/stephenoffer/human-voice), vendored verbatim.
Licensing by component is in [`NOTICE.md`](NOTICE.md).
