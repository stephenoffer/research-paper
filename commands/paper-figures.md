---
description: Design, build, or audit paper figures and tables. Figure 1 patterns, colorblind-safe palettes, TikZ and matplotlib scaffolding, caption craft, and a mechanical legibility check.
argument-hint: <figure directory | paper file | "design Figure 1 for <idea>"> [--column-width 3.25]
---

# Paper figures

Run Phase 8 of the `research-paper` skill, following
`skills/research-paper/references/diagrams.md`.

The user's request: $ARGUMENTS

## If the request is to audit existing figures

1. Run the checker:
   `python3 "$RP/check_figures.py" <dir> --column-width 3.25`
   (use `--column-width 7.0` for full-width floats).
2. Read the captions and the text that references each figure.
3. For each figure, report: the question it answers, whether the caption is
   self-contained, legibility at print size, grayscale and colorblind safety, axis
   honesty, and consistency with the rest of the paper.
4. Rank the fixes, and say plainly which figures should be cut or merged.

## If the request is to design a new figure

1. Fill in the figure specification template from `references/templates.md` before
   drawing anything. If you cannot state the one question the figure answers, say
   so rather than drawing.
2. Produce working source, not a description: a `tikzpicture` block using the
   styles in `assets/tikz-paper-styles.tex`, or a matplotlib script that loads
   `assets/paper.mplstyle` and saves PDF at the final column width.
3. Draft the caption, leading with the finding.
4. Run the checker on the output and report the result.

Never invent data for a plot. If the numbers are not supplied, generate the figure
scaffold with clearly marked placeholder values and say that the data must be
substituted before use.

> Script paths: `RP="${CLAUDE_PLUGIN_ROOT:-.}/skills/research-paper/scripts"`.
> `CLAUDE_PLUGIN_ROOT` is set for an installed plugin; the fallback is the
> repository root. See SKILL.md, "Running the checkers".
