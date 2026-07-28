# Output templates

Every mode returns one of these. Fill every field or write "none" in it; a silently
omitted field reads as "checked and clean" when it usually means "not checked."

## Acceptance audit

```text
Verdict: [Not ready / Borderline / Competitive / Strong]
Target venue fit: [venue + rationale]
Core thesis: [one sentence]
Likely reviewer summary: [2-3 sentences, in a reviewer's voice]

Accept case: [ranked reasons a reviewer would argue for it]
Reject case: [ranked reasons a reviewer would argue against it]

Fatal issues: [desk-reject or confident-reject class, each with a fix]
Major issues: [score-impacting, each with a fix and effort]
Minor issues: [clarity and polish]

Missing evidence: [experiments, proofs, analyses, ranked by score impact]
Figure and table findings: [Phase 8]
Reference findings: [Phase 9: unverified entries, coverage gaps, arXiv upgrades]
Prose findings: [Phase 11, with the linter delta]
Compliance risks: [venue rules, each verified or flagged unverified]

Highest-ROI fixes: [ordered action list with effort estimates]
Suggested title/abstract/intro changes: [concrete replacement text]
Placeholders left for the author: [every [EXPERIMENT NEEDED]/[VERIFY], or "none"]
```

## Section rewrite

```text
Section: [name]
Goal of rewrite: [clarity / novelty / compression / venue fit]
Main changes: [short list]

Replacement text:
[the rewritten section, ready to paste]

Notes for the author:
- Claims that still need evidence: ...
- Citations to verify: ...
- Experiments this rewrite assumes: ...
Invariants preserved: numbers ✓ citations ✓ equations ✓ claim scope ✓
```

## Experiment plan

```text
Claim to support:
Research question:
Experiment:
Datasets / splits:
Baselines (and how each is tuned):
Metrics (and direction):
Controls (what is held fixed):
Seeds / repetitions:
Compute budget and hardware:
Expected table or figure:
Possible negative outcome:
How a negative outcome would be reported:
```

## Figure specification

Use this before drawing anything, one per figure.

```text
Figure: [number and short name]
Question it answers: [one sentence]
Type: [concept / pipeline / result / ablation / scaling / qualitative / failure]
Placement: [column width or full width; which page]
Data source: [file or script that produces it, or "hand-drawn diagram"]
Encoding: [x, y, color, shape, size, and what each carries]
Palette: [Okabe-Ito subset or named colormap]
Grayscale-safe: [how meaning survives without color]
Tool: [TikZ / PGFPlots / matplotlib / drawn then re-encoded]
Final size: [inches, at scale 1.0]
Caption draft: [self-contained, leads with the finding]
```

## Critical review

See the full template at the end of
[`critical-review.md`](critical-review.md). Short form for a quick pass:

```text
Thesis as written / thesis the evidence supports:
Top 3 objections a real reviewer will raise:
Artifact hypotheses not ruled out:
Fatal / Major / Minor counts:
Overall call and what would move it a band:
```

## Rebuttal

```text
Strategy: [what must change reviewer belief, in one sentence]
Decision-critical concerns (ranked):
  1. [concern] -> [response with evidence]
  2. [concern] -> [response with evidence]

Draft response:
[the polite, concise rebuttal, within the venue's length limit]

Paper changes promised:
[section-level edits you will actually make]

Deliberately not addressed:
[minor points, and why the space went elsewhere]

Do not include:
[anything forbidden by venue rules: new claims, links, identity]
```

## Research framing (plan mode)

```text
Thesis: [we show that X because MECHANISM, which means CONSEQUENCE]
Contribution type: [method | theory | empirical analysis | dataset | system |
                    negative result | replication | position]
Falsifier: [the experiment whose failure would refute the thesis]
Closest work:
  - [work]: assumes A, achieves B, leaves C open -> we close C by [difference]
Novelty risk: [what a reviewer might say is already known, and the answer]
Scope: in [...] / out [...]
Evidence plan: [each table and figure that must exist, and what it proves]
Feasibility: [compute, data, people, time; the binding constraint]
Recommended venue: [venue, with the gap to close]
```

## Reference check

```text
## Reference Check — [paper]
Entries: [n]   Cited: [n]   Uncited: [n]
Mechanical findings: fatal [n] / major [n] / minor [n]   (check_references.py)

Verified existence: [n]/[n]
Unverified, listed for the author:
  - [key]: [why it could not be confirmed]
Claim-support checks:
  - [claim] -> [citation]: confirmed | mismatched | unverified
Coverage gaps:
  - [work or area that should be cited, and why]
Concurrent work to acknowledge: [list, or "none found"]
Anonymity: self-citations in third person [yes/no]
arXiv entries to upgrade before camera-ready: [list]
```

## Artifact and submission package

```text
Main paper self-contained: [yes/no; what is only in the supplement]
Supplementary index: [sections, and where each is referenced from]
Code: [link state, license, README reproduces which tables, smoke test]
Data: [link state, license, splits, datasheet, hosting plan]
Models: [checkpoints, model card, license, release risk]
Reproducibility record gaps: [what a stranger still could not rebuild]
Checklist answers: [any that the paper does not actually support]
Anonymity of artifacts: [filenames, metadata, git history, media]
Open items at submission: [list]
```

## Venue targeting

```text
Paper as it stands: [one-sentence thesis + evidence summary]

Ranked venues:
1. [venue, year, deadline, page limit]
   Fit: [why]
   Gap: [what the paper needs to be competitive there]
   Effort: [what that costs]
2. ...

Recommendation: [venue + the one change that most improves odds there]
Fallback: [venue if the primary rejects, and what to fix first]
```

## Humanization audit (Phase 8)

The human-voice skill's audit format, plus the claim diff:

```text
## Humanization Audit — <file>
Register: academic
Score: <before> -> <after> [<band>]   (linter floor, not ground truth)
Words: <before> -> <after>  (-NN%)
Passes run: <n>/3

Tells removed by category: Substance / Structure / Stance / Consistency /
Sourcing / Diction / Formatting

Dimension scores (0-2): Substance _ Rhythm _ Stance _ Consistency _ Sourcing _
Diction _ Register _

Invariants preserved: numbers ✓ code ✓ citations ✓ equations ✓ notation ✓
claim scope ✓ anonymity ✓
Claim diff: +0 added / 0 strengthened / 0 weakened / 0 dropped
Placeholders left for author: <list or "none">
Residual risk: <what a skeptical reader might still flag>
```
