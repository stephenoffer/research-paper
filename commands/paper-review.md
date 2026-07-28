---
description: Adversarial critical review of a paper draft. Four reviewer personas, a red team on the central claim, severity-ranked issues, scores, and an area-chair meta-review.
argument-hint: <paper file or directory> [venue: neurips|icml|iclr|cvpr|acl|mlsys]
---

# Critical review

Run Phase 10 of the `research-paper` skill on the supplied paper, following
`skills/research-paper/references/critical-review.md` exactly.

The user's request: $ARGUMENTS

1. Read the paper in full, plus the bibliography and figures if they are available.
2. Run the compliance checker first, since a desk-reject risk outranks any review
   comment:
   `python3 "$RP/check_paper.py" <paper> --venue <venue>`
3. Read the paper four times, once per persona: expert, adjacent, skeptic,
   reproducer.
4. Red-team the central claim against the artifact hypotheses in the reference.
5. Rank every issue as fatal, major, or minor, each with a location, a fix, and an
   effort estimate.
6. Score the seven dimensions and give the overall call.
7. Write the area chair meta-review, including the champion sentence or an honest
   statement that none is available.
8. Return the critical review template.

Be adversarial. A review that produces only polite suggestions has failed, and you
should say whether that is because the paper is strong or because you did not look
hard enough. Never invent a prior work or a number to support an objection: flag it
as `[VERIFY]` instead.

> Script paths: `RP="${CLAUDE_PLUGIN_ROOT:-.}/skills/research-paper/scripts"`.
> `CLAUDE_PLUGIN_ROOT` is set for an installed plugin; the fallback is the
> repository root. See SKILL.md, "Running the checkers".
