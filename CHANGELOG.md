# Changelog

## 0.2.0 — 2026-07-28

Full-lifecycle coverage. The pipeline grew from nine phases to thirteen, adding the
work that happens before drafting and the checks that happen before submitting.

### Added

- **Phase 1, research framing and novelty** (`references/ideation.md`): the thesis
  form with a mechanism and a falsifier, contribution typing against what reviewers
  demand for each type, a prior-art sweep by phenomenon and method and task plus two
  citation-graph hops, scoping, and a feasibility check against real compute and
  time.
- **Phase 2, venue targeting** (`references/targeting.md`): fit scoring on five
  axes, the gap to competitiveness per venue, timing decisions, preprint and
  anonymity interaction, primary-area and keyword choice for reviewer matching, and
  the ladder after a rejection.
- **`assets/venues.json`**: 21 venue profiles (NeurIPS, ICML, ICLR, CVPR, ICCV,
  ECCV, ACL, EMNLP, NAACL, AAAI, IJCAI, AISTATS, COLT, MLSys, KDD, SIGIR,
  TheWebConf, UAI, CoRL, TMLR, JMLR) with page limits, format, anonymity, preprint
  policy, rebuttal style, required statements, typical cycle months, and review
  emphasis. Every field is marked as a default to verify. Wired into
  `check_paper.py --venue` and `--list-venues`.
- **Phase 9, reference and citation integrity** (`references/citations.md`):
  existence verification, claim-support verification, coverage and concurrent work,
  self-citation anonymity, and style mechanics.
- **`scripts/check_references.py`**: duplicate keys, missing required fields,
  `et al.` in author fields, unbraced acronyms, malformed DOIs and years, arXiv
  entries with a likely published version, cited keys with no entry, uncited
  entries, and a `--list-unverifiable` ranking of what to check by hand.
- **Author self-review** as Step 0 of Phase 10: read it cold as a competitor, then
  answer ten questions in writing, including "what am I hoping no reviewer looks at
  closely?" Plus the co-author cross-read.
- **Phase 12, artifacts** (`references/artifacts.md`): supplementary organization,
  code and data and model release, datasheets and model cards, licensing,
  reproducibility record, artifact-evaluation tracks, and honest checklist answers.
- **`references/lifecycle.md`**: an eight-week timeline, authorship and roles,
  version control for the paper, submission mechanics that end papers before review,
  and what to do after each decision.
- New modes: `plan`, `references`, `resubmit`, and an explicit OpenReview
  `discussion` step.
- New commands: `/paper-target`, `/paper-references`.
- New templates: research framing, reference check, artifact package.
- 12 more tests (29 total), covering the reference checker and the venue registry.

### Changed

- Phases renumbered: figures 6→8, critical review 7→10, prose 8→11, package 9→12.
- `check_paper.py` reads the venue registry instead of a hardcoded page-limit table,
  and reports each venue's required statements as reminders.

## 0.1.0 — 2026-07-28

First release. Consolidates an earlier private `top-ai-paper` skill into a
standalone plugin, and adds three things it did not have.

### Added

- **Nine-phase pipeline** in `skills/research-paper/SKILL.md`, with a gate per
  phase: intake, compliance, thesis, claim-evidence matrix, drafting, experiments,
  figures, critical review, prose, readiness.
- **Phase 7, critical review** (`references/critical-review.md`): four reviewer
  personas, a red team against ten artifact hypotheses, severity ranking with
  effort estimates, a seven-dimension score, an area-chair meta-review, and a patch
  loop that re-reads the revised text.
- **Phase 6, professional figures** (`references/diagrams.md`): figure taxonomy,
  Figure 1 patterns, sizing and typography rules, the Okabe-Ito palette, TikZ,
  matplotlib, and draw.io workflows, `booktabs` table design, caption craft, and
  axis-honesty rules.
- **Phase 8, human-voice prose pass** (`references/prose.md`), running the vendored
  `human-voice` skill in the academic register with a paper-specific invariant list
  that protects numbers, citations, notation, and claim scope.
- `scripts/check_paper.py`: anonymity leaks, placeholders, undefined citation keys,
  broken cross-references, unreferenced or uncaptioned floats, template
  modification, leaky LaTeX comments, PDF page count and metadata.
- `scripts/check_figures.py`: raster-versus-vector, effective DPI, text size after
  scaling into a column, embedded fonts, and color pairs that converge under
  simulated deuteranopia and protanopia.
- `assets/tikz-paper-styles.tex` and `assets/paper.mplstyle` so figures start
  consistent instead of being made consistent later.
- Slash commands `/research-paper`, `/paper-review`, `/paper-figures`.
- Reference set carried over and reorganized: venue rules, paper architecture,
  claims and evidence, rebuttal, camera-ready, output templates.
- Test suite (17 tests, standard library only) and CI on Python 3.9 through 3.13.

### Changed from `top-ai-paper`

- The single 563-line skill file became a phase pipeline with gates, so a failing
  compliance check stops the work instead of being one bullet among many.
- Venue rules, architecture, and evidence guidance moved into references, keeping
  the skill file navigable.
- Every mode now returns a filled template rather than free-form advice.
