# research-paper

![tests](https://github.com/stephenoffer/research-paper/actions/workflows/test.yml/badge.svg)
![python](https://img.shields.io/badge/python-3.9%2B-blue)
![license](https://img.shields.io/badge/license-MIT-green)

**A Claude Code plugin that takes an AI/ML paper from idea to submission, and tries
to reject it before a reviewer does.**

It covers the whole lifecycle in thirteen gated phases: framing the claim, choosing
the venue, compliance, drafting, evidence, figures, citations, an adversarial
self-review, a prose pass that removes the machine signature without touching a
number, and the submission package. Then the rebuttal, camera-ready, and what to do
after a rejection.

It does not promise acceptance. It makes the paper defend itself.

## Install

```
/plugin marketplace add stephenoffer/research-paper
/plugin install research-paper@research-paper
```

No dependencies. The checkers and tests run on the Python standard library.

## What to type

| You want | Type this |
|---|---|
| See what it can do | `/research-paper help` |
| Turn results into a paper-shaped claim | `/research-paper "we found X beats Y" plan` |
| Pick a venue and a deadline | `/paper-target paper/` |
| Draft the paper from your results | `/research-paper results/ write venue: neurips` |
| Improve an existing draft | `/research-paper paper/ revise` |
| Rewrite one section | `/research-paper paper/main.tex section abstract` |
| Design or audit figures | `/paper-figures paper/figures/` |
| Check every citation | `/paper-references refs.bib paper/main.tex` |
| Get torn apart before a reviewer does | `/paper-review paper/main.tex` |
| Ask "is this ready?" | `/research-paper paper/main.tex` |
| Answer reviews | `/research-paper reviews.txt rebuttal` |
| Finish an accepted paper | `/research-paper paper/ camera-ready` |
| Decide what to do after a rejection | `/research-paper paper/ resubmit` |

Each mode says what it needs and what it returns:
[modes.md](skills/research-paper/references/modes.md).

## The pipeline

Thirteen phases, each with a gate. Nothing moves forward while an earlier gate is
failing, because polishing prose in a paper that will be desk-rejected for page
overflow is wasted effort. Modes run the subset they need.

**Before writing:** 0 intake · 1 framing and novelty · 2 venue targeting
**Writing:** 3 compliance · 4 thesis · 5 claim-evidence matrix · 6 drafting · 7 experiments
**Before submitting:** 8 figures · 9 references · 10 critical self-review · 11 prose · 12 artifacts and package

What each phase does and why: [docs/pipeline.md](docs/pipeline.md).

## The checkers

Three dependency-free scripts do the mechanical work, so the model spends its
attention on judgment. All three take `--json` and `--fail-on`, so they drop into CI
next to your paper build.

```bash
S=skills/research-paper/scripts
python3 $S/check_paper.py paper/main.tex --venue neurips   # compliance, anonymity, refs
python3 $S/check_references.py refs.bib paper/main.tex     # bibliography integrity
python3 $S/check_figures.py paper/figures/                 # legibility, color, resolution
python3 $S/stats_summary.py results.json --compare ours base   # variance, CIs, close calls
python3 $S/check_paper.py --list-venues                    # 21 venue profiles
```

```text
[FATAL] Email address in an anonymous submission: jane@example.edu
    at:  paper/main.tex:8
    fix: Remove it, or use the venue's anonymous author block.
[MAJOR] Smallest text is about 2.4 pt at final size (floor is 7 pt).
    fix: Generate the figure at the final column width, not scaled down.
[MAJOR] Entry has the shape of an unverified citation (no DOI, URL, or eprint;
        venue given only as an acronym).
```

## Honest limits

- **Venue rules go stale.** The 21 profiles in `assets/venues.json` are defaults to
  verify against the current call for papers, and the cycle months are typical, not
  announced. The skill says so instead of stating a stale deadline confidently.
- **The checkers see syntax, not science.** They cannot tell that "the ACME internal
  cluster" identifies your employer, cannot confirm a cited paper exists, and do not
  judge whether a baseline is fair or a figure earns its space.
- **Nothing here fabricates.** Missing evidence becomes `[EXPERIMENT NEEDED]` or
  `[CITATION NEEDED]`, listed in the report, never an invented number that reads
  well.
- **Color vision simulation is approximate.** Real deficiency is a spectrum, so the
  figure checker reports two tiers and leaves the call to you.

## Docs

| | |
|---|---|
| [modes.md](skills/research-paper/references/modes.md) | All thirteen modes, what each needs and returns |
| [docs/pipeline.md](docs/pipeline.md) | The phases in detail, and what is new here |
| [docs/failure-modes.md](docs/failure-modes.md) | How this breaks, and what is guarded |
| [SKILL.md](skills/research-paper/SKILL.md) | The skill itself: gates and operating rules |
| [references/](skills/research-paper/references/) | Seventeen craft guides: structure, evidence, figures, citations, review, prose, marketability |
| [assets/starter/](skills/research-paper/assets/starter/) | Skeleton paper, Makefile with `make check`, figure script, CI workflow |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Where a change belongs |

## Credits

The paper craft consolidates an earlier private `top-ai-paper` skill. The prose pass
is [human-voice](https://github.com/stephenoffer/human-voice), vendored verbatim
(MIT). Licensing by component: [NOTICE.md](NOTICE.md).
