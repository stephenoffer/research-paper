# Changelog

## 0.3.0 — 2026-07-28

Usability, robustness, and the coverage gaps found by stepping back.

### Added

- **Thirteen named modes** with a reference that says what each one needs and
  returns ([`references/modes.md`](skills/research-paper/references/modes.md)),
  plus `help`, `write`, and the rule to run the cheapest mode that answers the
  question and say which one was picked.
- **`references/structure.md`**: page budgets by venue length, the balance of prose
  to figures to tables to equations, when each form is the right one, paragraph
  density, the section arc, and a structural self-check.
- **`references/marketability.md`**: naming a method, title craft, the one-sentence
  pitch, the abstract's first sentence, Figure 1 as the shareable object,
  findability, explaining the work afterward, and the line between legibility and
  hype.
- **Imagery craft in `diagrams.md`**: photographs and renders at print resolution,
  qualitative grids with stated selection criteria and failures included, insets and
  zoom callouts and annotation layers, montages, and why diagram-generator output
  (Mermaid, SmartArt, Graphviz defaults, draw.io themes) reads as a slide dropped
  into a paper.
- **Word-level craft in `prose.md`**: sentence patterns for stating a result, a
  mechanism, a scope limit, and a comparison; verb precision; hedging calibration.
- **`scripts/stats_summary.py`**: per-seed results to mean, spread, bootstrap
  confidence intervals, and whether a claimed gap survives resampling. Exits
  non-zero on a single-seed headline or a difference inside the noise.
- **`assets/starter/`**: a skeleton `main.tex` with the pipeline as comments, a
  `refs.bib` with the conventions, a Makefile whose `check` target runs all three
  checkers, a matplotlib figure at final column width, and a CI workflow to drop
  into the paper's own repository.
- **Journal and rolling-review revisions** in `rebuttal.md`, and **arXiv mechanics**
  (category, license, v1 permanence, comments field) in `lifecycle.md`.
- **`docs/pipeline.md`** and **`docs/failure-modes.md`**, so the README could shrink
  to a front door.

### Fixed

- **A hang on long lines.** An unbounded quantifier before `@` made the email scan
  quadratic; a 2 MB line never finished. Bounded, and verified linear to 8 MB.
  Four more regexes had the same shape.
- **Zip-bomb and memory guards**: bounded stream decompression, file-size caps,
  entry and file count caps.
- **`\input{}` path escape**: absolute paths and `..` are refused, so a source file
  cannot pull in `/etc/passwd`.
- **Silent success on a missing input.** A path that does not exist is now a finding
  and exit code 2, because exiting 0 read as "your paper is clean".
- **False positives** that would have got the tool turned off: `$a@b$` as an email,
  a brace-protected `{BERT}` flagged for capitalization, a normal proceedings entry
  called an unverified citation, `\cref`/`\Cref`/`\autoref` treated as broken
  references, positive `\vspace` as a template hack.
- **CLI contract**: `--column-width 0`, negative page limits, and a bad palette are
  usage errors rather than tracebacks; piping into `head` no longer raises;
  Ctrl-C exits 130; `--json` wins over `--quiet`.
- **Empty, truncated, encrypted, and degenerate files** (PNG, JPEG, PDF, SVG, EPS,
  BibTeX) report what they are instead of crashing or guessing.
- **Stale phase numbers** in the command files, now enforced by a test.
- **Script paths for an installed plugin**: commands resolve `${CLAUDE_PLUGIN_ROOT}`
  rather than assuming the repository is the working directory.

### Changed

- README cut from 296 to 115 lines and reorganized around what to type; the detail
  moved to `docs/pipeline.md`.
- Tests grew from 29 to 106 across three suites: behavior, hostile input
  (`test_robustness.py`), and repo consistency (`test_repo.py`, which catches
  documentation drift).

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
