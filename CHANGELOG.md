# Changelog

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
