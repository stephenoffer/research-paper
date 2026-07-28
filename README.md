# research-paper

![tests](https://github.com/stephenoffer/research-paper/actions/workflows/test.yml/badge.svg)
![python](https://img.shields.io/badge/python-3.9%2B-blue)
![license](https://img.shields.io/badge/license-MIT-green)

**The whole lifecycle of an AI/ML paper: frame the claim, pick the venue, gate on
compliance, prove every claim, build figures that carry the argument, verify every
citation, get rejected in private before you get rejected in public, and strip the
machine signature out of the prose.**

`research-paper` is a Claude Code plugin. It takes work from an idea with no claim
yet to a submission package for NeurIPS, ICML, ICLR, CVPR, ACL, MLSys, TMLR, or any
comparably selective venue, then through the rebuttal and camera-ready. It also
runs backwards: acceptance audits on a draft, reference checks on a bibliography,
and the ladder after a rejection.

It does not promise acceptance. It makes the paper defend itself.

## The pipeline

Thirteen phases, each with a gate. Work does not move forward while an earlier gate
is failing, because polishing prose in a paper that will be desk-rejected for page
overflow is wasted effort. Most requests run a subset; the mode you invoke decides
which.

| Phase | Gate |
|---|---|
| 0 Intake and inventory | The thesis is one sentence, or the absence of one is the finding |
| 1 **Research framing and novelty** | A thesis with a mechanism, a named falsifier, and the closest-work difference |
| 2 **Venue targeting** | A venue and cycle chosen, with the gap to competitiveness written down |
| 3 Compliance and desk-rejection | Zero fatal issues, or the fatal issues are the whole report |
| 4 Thesis and positioning | Title, abstract, intro, and conclusion express one thesis |
| 5 Claim-evidence matrix | No claim in the abstract lacks a pointer to evidence |
| 6 Architecture and drafting | Page 1 answers what, why, why hard, what is new, what proves it |
| 7 Experiments and evidence | Every claim has an experiment that could have falsified it |
| 8 **Professional figures** | Figure 1 carries the contribution without the text |
| 9 **Reference integrity** | Every entry verified or named as unverified; coverage checked |
| 10 **Critical self-review** | No fatal issue survives; every major one is fixed or accepted in writing |
| 11 **Human-voice prose** | The claim inventory diffs clean; the linter score drops |
| 12 **Artifacts and package** | The submission checklist holds and the main paper stands alone |

Then the post-submission modes: rebuttal, OpenReview discussion, camera-ready, and
resubmission after a rejection.

### Critical self-review

Phase 10 tries to reject the paper while there is still time to fix it.

It opens with the **author self-review**: read the paper cold, in one sitting, as if
a competitor wrote it, and answer ten questions in writing. The one that does the
work is *what am I hoping no reviewer looks at closely?* Every author has an answer,
and writing it down forces the choice between fixing it, scoping around it, and
disclosing it.

Then four personas read for different failures: the **expert** checks novelty,
baselines, and hidden assumptions; the **adjacent reviewer** checks whether it lands
outside your subfield; the **skeptic** hunts overclaiming, leakage, and
cherry-picking; the **reproducer** asks whether the paper alone is enough to rebuild
the result.

Then it red-teams the central claim against ten artifact hypotheses (tuning
asymmetry, contamination, variance, confounded ablation, metric artifact, judge
bias, and the rest), ranks every issue by expected score impact with an effort
estimate, scores seven dimensions, and writes the area-chair meta-review, including
the champion sentence a supportive reviewer would need in the discussion. If no such
sentence exists, the paper's problem is positioning, not polish.

A review that returns only polite suggestions has failed, and the skill is told to
say so.

### Venue targeting

Phase 2 scores the paper against candidate venues on topic fit, evidence fit,
novelty bar, format fit, and timing, then writes the **gap** for each: the one thing
the paper most needs to be competitive there, and what it costs.

Twenty-one venue profiles ship in `assets/venues.json` with page limits, format,
anonymity and preprint policy, rebuttal style, required statements, typical cycle
months, and what that venue's reviewers weight most. `check_paper.py --venue mlsys`
prints the profile and checks against it. Every field is marked as a default to
verify, because venue rules move every year and a confidently stated stale deadline
is worse than no deadline.

The phase also covers the parts people learn the hard way: preprint policies that
interact with anonymity, choosing the primary area and keywords that decide who
reviews you, and the ladder after a rejection, including when a rolling-review
venue is the right home rather than a consolation prize.

### Reference integrity

Phase 9 separates three questions the tooling usually conflates. **Does the entry
exist**, with the right authors, venue, and year? **Does the cited work support the
claim attached to it**, at that setting and in that direction? **Is the coverage
right**, meaning the closest works are cited and differentiated and concurrent work
is acknowledged?

`check_references.py` does the mechanical layer: duplicate keys, missing fields,
`et al.` collapsed into an author field, unbraced acronyms BibTeX will lowercase,
malformed DOIs, arXiv entries with a published version, cited keys with no entry,
and entries shaped like a citation nobody verified. `--list-unverifiable` ranks what
to check by hand.

The rest is judgment, and the rule is absolute: never write a citation you have not
confirmed. Unconfirmed works become `[CITATION NEEDED]`, never a plausible-looking
guess.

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
/research-paper "I have results on X, is there a paper here?" plan
/research-paper "rewrite my abstract" section         # one section
/research-paper reviews.txt rebuttal                  # from pasted reviews
/research-paper paper/ camera-ready                   # accepted, now finish it
/research-paper paper/ resubmit                       # rejected, now what

/paper-target paper/main.tex                          # Phases 1-2: venue and cycle
/paper-review paper/main.tex venue: icml              # Phase 10 on its own
/paper-references refs.bib paper/main.tex             # Phase 9 on its own
/paper-figures paper/figures/                         # Phase 8 on its own
/paper-figures "design Figure 1 for a verifier-guided memory method"
```

## The checkers

Three dependency-free scripts do the mechanical half, so the model spends its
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

```bash
python3 skills/research-paper/scripts/check_references.py refs.bib paper/main.tex
```

```text
[FATAL] Duplicate citation key 'good2023' (first at line 3).
    fix: BibTeX keeps one entry and silently drops the other.
[MAJOR] Author field contains 'et al.', so the entry lost its author list.
[MAJOR] Entry has the shape of an unverified citation (no DOI, URL, or eprint;
        venue given only as an acronym).
    fix: Confirm this work exists and the metadata is right before submitting.
[MINOR] 'BERT' in a title is not brace-protected and many styles will lowercase it.
```

All three exit non-zero past a severity you choose with `--fail-on`, so they drop
into CI next to your paper build.

## What is in the box

```
skills/research-paper/
  SKILL.md                     the pipeline, gates, and operating principles
  references/
    ideation.md                framing, novelty, prior-art sweep, scope, feasibility
    targeting.md               venue fit scoring, timing, keywords, the reject ladder
    venues.md                  per-venue rules, all marked verify-before-trusting
    architecture.md            title through conclusion, section by section
    evidence.md                claim-evidence matrix, baseline fairness, statistics
    diagrams.md                Phase 8 in full
    citations.md               Phase 9 in full
    critical-review.md         Phase 10 in full, self-review first
    prose.md                   Phase 11, academic register and paper invariants
    artifacts.md               supplementary, code, data, model cards, checklists
    lifecycle.md               timeline, authorship, submission mechanics, after
    rebuttal.md                what changes a reviewer's mind, and what backfires
    camera-ready.md            the part that gets rushed and then lives forever
    templates.md               every output format
  scripts/                     check_paper.py, check_figures.py, check_references.py
  assets/                      venues.json, tikz-paper-styles.tex, paper.mplstyle
  examples/                    a worked abstract rewrite, a worked critical review
skills/human-voice/            vendored upstream skill (MIT), see VENDORED.md
commands/                      /research-paper, /paper-target, /paper-review,
                               /paper-references, /paper-figures
tests/                         29 tests, standard library only
```

## Coverage

What "the whole paper" means here, and where each part lives.

| Stage | Covered in |
|---|---|
| Idea, novelty, prior art, scope, feasibility | `ideation.md` (Phase 1) |
| Venue choice, deadlines, keywords, preprint policy | `targeting.md`, `venues.json`, `venues.md` (Phase 2) |
| Anonymity, templates, desk-reject risks | `venues.md`, `check_paper.py` (Phase 3) |
| Title, abstract, intro, related work, method, theory, limitations, ethics, conclusion | `architecture.md` (Phases 4, 6) |
| Experiment design, baselines, statistics, leakage, human eval, LLM judges | `evidence.md` (Phases 5, 7) |
| Figures, diagrams, tables, captions, color, typography | `diagrams.md`, assets (Phase 8) |
| Bibliography, citation existence and support, coverage | `citations.md`, `check_references.py` (Phase 9) |
| Self-review, reviewer simulation, red team, AC view | `critical-review.md` (Phase 10) |
| Writing quality and the machine signature | `prose.md`, vendored `human-voice` (Phase 11) |
| Supplementary, code, data, model cards, checklists | `artifacts.md` (Phase 12) |
| Timeline, authorship, version control, submission mechanics | `lifecycle.md` |
| Rebuttal, discussion, camera-ready, resubmission | `rebuttal.md`, `camera-ready.md`, `targeting.md` |

## Honest limits

- **Venue rules go stale.** Everything in `venues.md` and `venues.json` is a default
  to verify against the current call for papers. Page limits move, checklists
  appear, and the cycle months in the registry are typical, not announced. The
  skill says so rather than pretending otherwise.
- **The checkers see syntax, not science.** `check_paper.py` cannot tell that "the
  ACME internal cluster" identifies your employer, `check_references.py` cannot
  confirm a paper exists, and neither judges whether a baseline is fair or a figure
  earns its space.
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
