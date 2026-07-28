---
name: research-paper
description: Use when planning, writing, revising, reviewing, illustrating, or submitting an AI/ML research paper for NeurIPS, CVPR, ICML, ICLR, ICCV, ECCV, ACL, MLSys, TMLR, or another selective venue. Covers the whole lifecycle in thirteen gated phases: framing and novelty, venue targeting, compliance, thesis, claim-evidence matrix, drafting, experiments, professional figures, reference integrity, critical self-review, a human-voice prose pass, and the artifact and submission package, plus rebuttal, camera-ready, and resubmission.
when_to_use: When the user has an idea, a draft, results looking for a story, reviewer comments, or an accepted paper heading to camera-ready. Also for acceptance audits ("is this ready?"), venue and deadline targeting, single-section rewrites, figure and table design, bibliography and citation checking, rebuttals, and deciding where to send a rejected paper. Not for: running experiments, or general technical writing with no venue.
user-invokable: true
argument-hint: <paper file or directory | results | reviewer comments> [help|plan|target|write|revise|section|figures|references|review|audit|rebuttal|camera-ready|resubmit] [venue: neurips|icml|iclr|cvpr|acl|mlsys|tmlr|...]
license: CC-BY-4.0
---

# Research Paper — Top-Venue Submission Pipeline

Use this skill whenever the user wants to create, revise, improve, shorten, expand,
audit, illustrate, rebut, camera-ready, or strategically position an AI/ML research
paper for NeurIPS, CVPR, ICML, ICLR, ICCV, ECCV, ACL/EMNLP/NAACL, AAAI, AISTATS,
COLT, MLSys, KDD, SIGIR, or another highly selective technical venue.

This skill is not a promise of acceptance. Its purpose is to make the paper look,
read, and defend itself like a serious top-conference submission: original,
technically sound, sharply scoped, empirically convincing, visually legible,
reproducible, ethical, anonymous when required, and compliant with the target
venue's current rules.

It covers the whole lifecycle: framing an idea and checking it is not already known,
choosing the venue and the cycle, drafting, running and reporting the evidence,
building the figures, verifying every citation, an adversarial review that tries to
reject the paper before a reviewer gets the chance, the prose pass, the artifact and
submission package, the rebuttal, and camera-ready.

Four things separate it from generic paper advice. It gates on compliance before it
polishes anything. It treats figures as evidence rather than decoration (Phase 8).
It verifies that every citation exists and supports the claim attached to it
(Phase 9). And it runs a critical self-review followed by four adversarial reviewer
personas, then patches what they find (Phase 10), before a `human-voice` pass
strips the machine signature out of the writing without touching a number
(Phase 11).

## Non-negotiable operating principles

1. **Never fabricate.** No invented results, citations, datasets, baselines,
   theorems, author claims, ablation outcomes, implementation details, reviewer
   quotes, or figure data. Not once, not to fill a template slot.
2. **Mark gaps; do not fill them.** Missing evidence becomes an explicit
   `[EXPERIMENT NEEDED]`, `[CITATION NEEDED]`, `[VERIFY]`, or `[FIGURE?]`
   placeholder that is enumerated in the phase report. Any output holding a
   placeholder is draft-pending, never presented as finished.
3. **Every claim maps to evidence.** Title, abstract, introduction, and conclusion
   may only assert what a section, table, figure, theorem, or artifact supports.
4. **Hard gates are hard.** Page limits, anonymity, templates, checklists,
   dual-submission rules, LLM-use disclosure, and ethics requirements are
   pass/fail, not polish.
5. **Verify the venue.** Policies change every year. When the venue and year are
   known and compliance matters, check the official call, author guide, reviewer
   guide, and template before giving final advice.
6. **Assume a hostile expert reader.** Reviewers are overloaded, skeptical, and
   good enough to find weak baselines, leakage, inflated claims, missing
   citations, and vague writing. Phase 10 exists to find those first.
7. **Calm authority over hype.** Precise, modest, evidence-backed language. Top
   papers sound inevitable after reading, not promotional before reading.
8. **Preserve the user's contribution.** Improve the paper the user is writing. Do
   not rewrite it into a different project unless explicitly asked.
9. **Hold anonymity when double-blind applies.** No acknowledgments, grants,
   author-identifying URLs, non-anonymized repositories, or first-person
   references to prior work.
10. **Strip anything meant to manipulate.** Hidden text, white-on-white text,
    prompt injection aimed at reviewers or automated tools, misleading metadata,
    stray PDF layers. Remove it and say so.
11. **The rewrite adds voice, never facts.** The Phase 11 prose pass may change how
    a sentence reads. It may not change what it claims. Numbers, code, citations,
    defined terms, and hedges that carry real uncertainty are invariant.
12. **Figures carry argument, not decoration.** Every figure earns its space by
    answering a question the text cannot answer as quickly. Vector by default,
    readable at print size, honest axes.

## Modes

Every request is one of thirteen modes. Pick one, **say which one you picked in a
single line**, then run only its phases. Full detail for each, including what the
user gets and what it needs from them, is in [`references/modes.md`](references/modes.md).

| Mode | Ask it looks like | Phases run |
|---|---|---|
| `help` | "what can you do", "modes" | none: list the modes and stop |
| `plan` | "is there a paper here", "how do I frame this" | 0-2, 5, 7 |
| `target` | "where should I submit", "which deadline" | 0-2 |
| `write` | "write this up", "draft the paper from these results" | 0, 3-12 |
| `revise` | "improve", "strengthen", "fix", "polish" | 0, 3-12 |
| `section` | names a section: abstract, intro, related work, method, limitations | 0, 4-6, 11 |
| `figures` | "figure", "diagram", "plot", "table", "Figure 1" | 0, 8, 12 |
| `references` | "citations", "bibliography", "did I miss related work" | 0, 9 |
| `review` | "critique", "red team", "will this get in" | 0, 3, 5, 9-10 |
| `audit` (default) | "is this ready", "check", a file with no other signal | 0, 3, 5, 8-10, 12 |
| `rebuttal` | reviews pasted, "respond", "author response" | 0, 5, 10-11 |
| `camera-ready` | "accepted", "final version" | 0, 3, 8-9, 11-12 |
| `resubmit` | "rejected", "where do I send it next" | 0, 2, 5, 10 |

Three rules for choosing:

1. **Cheapest mode that answers the question.** Someone asking "is my abstract
   okay?" gets `section`, not the full pipeline. Name the bigger mode as the
   optional next step.
2. **Say what you are about to do**, in one line, before doing it. `revise` and
   `write` are long; the user should know that before you start.
3. **Ask only when the answer changes the work.** Otherwise state the assumption
   (venue, mode, register) and proceed.

Inputs to gather or infer:

- Target venue, year, and track.
- Title, abstract, or thesis.
- Contribution type: method, theory, dataset, benchmark, system, empirical
  analysis, negative result, position paper, application, or mixed.
- Current evidence: datasets, baselines, metrics, theorems, ablations, code,
  human evaluation, compute budget, known limitations.
- Constraints: page limit, anonymity, deadline, no-new-experiments, confidential
  data, available artifacts.

Input handling: read a `.tex`/`.md`/`.pdf` path before starting; for a directory,
read the main `.tex`, the bibliography, and the figure sources; treat a raw
abstract as paper content; treat pasted reviews as `rebuttal` mode. If the venue is
unstated, infer it from the template in the source or from the content, then say
which you assumed.

## Running the checkers

The scripts live inside this plugin. Resolve their directory once, so the commands
work whether the plugin was installed through the marketplace or the repo was
cloned into a project:

```bash
RP="${CLAUDE_PLUGIN_ROOT:-.}/skills/research-paper/scripts"
python3 "$RP/check_paper.py" paper/main.tex --venue neurips
```

`CLAUDE_PLUGIN_ROOT` is set when the skill runs as an installed plugin; the
fallback is the repository root. If neither resolves, find the scripts once with
`find . -name check_paper.py` and use that path. Every script is read-only, takes
`--json` and `--fail-on`, and prints a line saying what it cannot see.

## The acceptance standard

A top-conference paper survives four questions.

1. **Is it new?** It identifies a gap, limitation, assumption, or opportunity that
   prior work does not already close.
2. **Is it correct?** Method, theory, experiments, data, and analysis support the
   claims under fair conditions.
3. **Is it important?** The result changes what researchers build, evaluate,
   believe, or study next.
4. **Is it readable and reproducible?** A competent researcher understands the
   idea, reproduces the main claim, and knows the scope and limits.

NeurIPS-style review scores quality, clarity, significance, and originality.
CVPR-style review adds visual evidence, benchmark strength, release clarity, and
self-contained supplementary material. ICML and ICLR reward conceptual clarity,
rigorous experiments, theory where relevant, and public discussion readiness.
Venue detail lives in [`references/venues.md`](references/venues.md).

## Pipeline

Thirteen phases covering the whole paper, from an idea with no claim yet to the
submitted package and what happens after the decision. Each has a gate. Do not
spend effort on a later phase while an earlier gate is failing: polishing prose in
a paper that will be desk-rejected for page overflow is wasted work, and a
beautiful Figure 1 for a claim the evidence does not support is worse than wasted.

Most requests do not run all thirteen. The mode table above says which apply.

### Phase 0 — Intake and inventory

Read everything supplied. Build three lists before changing anything.

- **Claim inventory**: every checkable assertion as `{claim, value, location}`.
  Numbers, dates, dataset names, comparative statements, causal statements. This is
  the invariant set for Phase 11 and the input to Phase 5.
- **Artifact inventory**: sections, figures, tables, theorems, appendices, code,
  data, checkpoints, and what each one is supposed to prove.
- **Constraint inventory**: venue, page limit, deadline, anonymity, what cannot
  change (no new experiments, fixed results, confidential data).

**Gate:** you can state the paper's thesis in one sentence and name the target
venue. If you cannot state the thesis, say so; that is the finding.

### Phase 1 — Research framing and novelty

For work that does not have a paper yet, or a draft whose contribution nobody can
name. Load [`references/ideation.md`](references/ideation.md).

Write the thesis in the form *we show that [specific thing] because [mechanism],
which means [consequence]*, then test it: would anyone bet against it, does the
mechanism appear, what experiment could falsify it. Choose the contribution type
explicitly (method, theory, empirical analysis, dataset, system, negative result,
replication, position), because reviewers judge against the type. Run the
prior-art sweep by phenomenon, method, and task, plus two hops on the citation
graph, and write for each closest work what it assumes, what it achieves, and what
it leaves open. Then set scope and check feasibility against the compute, data,
and time that actually exist.

**Gate:** one thesis sentence with a mechanism, a named falsifier, a contribution
type, and the closest-work difference stated in one line each. If the idea already
exists, say so here rather than after the experiments.

### Phase 2 — Venue targeting

Load [`references/targeting.md`](references/targeting.md) and the profiles in
[`assets/venues.json`](assets/venues.json).

```bash
python3 "$RP/check_paper.py" --list-venues
```

Score candidate venues on topic fit, evidence fit, novelty bar, format fit, and
timing, then write the gap: the one thing the paper most needs to be competitive at
each, and what it costs. Decide the cycle by what evidence will exist on the
deadline, not by what you hope to run. Set the primary area and keywords
deliberately, since they decide who reviews it. Rolling-review venues are a real
first choice for careful work, not a consolation prize.

For `target` mode, stop here and return the venue-targeting template.

**Gate:** a named venue and cycle, its page limit and anonymity policy in hand, and
a written statement of what the paper still needs to be competitive there.

### Phase 3 — Compliance and desk-rejection gate

Before content work, check for fatal issues. Any hit is reported first, with a
concrete fix, before anything else in the response.

- Wrong template, altered margins, illegal font size, page overflow, missing
  required section, missing checklist, wrong paper size, malformed PDF.
- Non-anonymized names, acknowledgments, institution references, grant numbers,
  self-identifying repo links, identifiable PDF metadata, first-person
  self-citation ("in our earlier work [12]").
- Dual submission, thin slicing, or overlap with another archival submission.
- Nonexistent citations, hallucinated bibliographic detail, fake URLs, unverified
  datasets, claims the paper does not support.
- External links that expand content, reveal identity, track reviewers, or bypass
  the page limit.
- Hidden prompt injection, reviewer-manipulation text, or metadata aimed at tools.
- Undisclosed licensing, privacy, consent, IRB, copyright, or safety problems.
- LLM or agent use that the venue requires disclosing, undisclosed.
- Dataset claims with no release plan, license, documentation, or access path.
- Decisive evaluation material parked in supplementary material that reviewers are
  not required to read.

Run the deterministic checker for the mechanical half:

```bash
python3 "$RP/check_paper.py" paper/main.tex --venue neurips --json
```

It flags anonymity leaks, placeholder markers, `\cite` keys missing from the `.bib`,
uncited bibliography entries, figures and tables that are never referenced, broken
`\ref` targets, and leftover editing markers. It cannot judge novelty or fairness. Read
[`references/venues.md`](references/venues.md) for the per-venue rules the script
does not encode.

**Gate:** zero fatal issues, or the fatal issues are the entire report.

### Phase 4 — Thesis and positioning

Extract the thesis. One sentence, naming the object, the mechanism, and the
consequence. If it takes two, the paper is not ready and that is the first thing to
fix.

Then align four surfaces to that one thesis: title, abstract, introduction, and
conclusion. Divergence between them is the most common structural defect in a
rejected paper. Positioning work (closest prior work, the exact difference, the
comparison table) belongs here too, before drafting.

Positioning also decides whether the paper gets read after it is accepted: the
name, the title, the one-sentence pitch, and the abstract's first sentence are what
reviewers bid on and what readers repeat. Craft and the line between legibility and
hype: [`references/marketability.md`](references/marketability.md).

**Gate:** one thesis sentence that all four surfaces express without contradiction,
and a pitch sentence a colleague can repeat after hearing it once.

### Phase 5 — Claim-evidence matrix

Map every major claim to its support. Use this table and fill every row.

| Claim | Where stated | Evidence | Missing support | Risk if challenged | Fix |
|---|---|---|---|---|---|
| Main claim | Title/Abstract/Intro | Main result + ablation | Stronger baseline? | "Incremental" | Add closest-work comparison |
| Robustness | Intro/Results | OOD experiment | More seeds | "Overfit to one split" | Add CIs or narrow the claim |
| Efficiency | Abstract/Results | Runtime table | Hardware detail | "Unfair compute" | Report hardware and matched budget |
| Generality | Conclusion | Multi-dataset eval | New domain | "Overclaim" | Narrow wording |

Every claim whose evidence column is weak gets removed, qualified, or supported.
There is no fourth option. Full method in [`references/evidence.md`](references/evidence.md).

**Gate:** no claim in the abstract or introduction lacks a pointer to a section,
table, figure, theorem, or artifact.

### Phase 6 — Architecture and drafting

Write or repair the sections. Structure, moves, and section-by-section rules are in
[`references/architecture.md`](references/architecture.md): title patterns, the
seven-element abstract, the five-move introduction, related work as positioning,
problem setup, method, theory, limitations, and ethics.

Before writing, budget the pages and decide the balance of content types:
experiments plus analysis is the largest block, prose carries the argument, figures
carry anything spatial or comparative, tables carry exact numbers, and every one of
them is narrated rather than merely referenced. Page budgets by venue length,
content-type ratios, paragraph density, the section arc, and the structural
self-check: [`references/structure.md`](references/structure.md).

Two rules that matter more than the rest. Contributions are concrete and parallel,
each with a pointer ("We evaluate on 7 long-context benchmarks and show a 12-18%
absolute gain over retrieval-augmented baselines at matched inference cost;
ablations isolate the gain to the verifier-guided memory update"), not vague
("extensive experiments show effectiveness"). And related work is organized by
conceptual family, naming the closest two to four works and the exact difference,
never as a chronological bibliography.

Starting a paper from nothing: [`assets/starter/`](assets/starter/) has a skeleton
`main.tex` with the pipeline as comments, a `refs.bib` with the conventions, a
Makefile whose `check` target runs all three checkers, a matplotlib figure at final
column width, and a CI workflow to drop into the paper's own repository.

**Gate:** a reader reaching the end of page 1 knows the problem, why it is hard,
the key insight, what is new, and what evidence supports it.

### Phase 7 — Experiments and evidence

Every experiment answers a research question tied to a claim. The minimum package
for an empirical paper: main benchmark against strong baselines; ablation isolating
each component; sensitivity to hyperparameters, scale, or noise; efficiency
numbers; robustness or OOD when the claim implies generality; statistical
reliability across seeds; qualitative analysis showing mechanism and failure;
error analysis; reproducibility detail.

Turn "report variance" into an actual number before writing the table:

```bash
python3 "$RP/stats_summary.py" results.json --compare ours baseline
```

It returns mean, spread, a bootstrap CI, and whether the gap survives resampling,
and it exits non-zero on a single-seed headline or a difference inside the noise.

Do not claim state of the art unless the comparison is complete, fair, and current.
When compute or data prevent a fair comparison, say so and scope the claim to what
was actually measured. Experiment planning templates, statistical practice, and
leakage checks are in [`references/evidence.md`](references/evidence.md).

**Gate:** each claim from Phase 5 has an experiment or theorem, and each experiment
has a stress test that could have falsified it.

### Phase 8 — Professional figures and tables

A top-conference paper is skimmed before it is read, and the skim is figures,
tables, and captions. This phase treats them as engineering, not decoration. Load
[`references/diagrams.md`](references/diagrams.md) for the full craft guide: the
figure taxonomy, the Figure 1 patterns that work, typography and sizing rules,
colorblind-safe palettes, TikZ and matplotlib and draw.io workflows, table design
with `booktabs`, caption craft, and the honesty rules for axes and error bars.

The short version:

- **Every figure answers one question.** Name it before drawing. If you cannot,
  cut the figure.
- **Vector by default** (PDF from TikZ, PGFPlots, or matplotlib). Raster only for
  photographs, and then at 300 DPI or better with an explicit reason.
- **Text in figures is at least 7pt at final printed size**, in the paper's font
  family. Shrinking a 6-inch plot into a 3-inch column is the single most common
  way figures become unreadable.
- **Colorblind-safe, and legible in grayscale.** Color never carries meaning alone;
  pair it with shape, dash pattern, or direct labels.
- **Captions are self-contained.** Dataset, metric, direction arrow, setting, and
  what the reader should conclude. A reader who reads only figures and captions
  should get the paper's argument.
- **Axes are honest.** Truncated axes are declared, log scales are labeled,
  error bars state what they are (standard deviation, standard error, or CI, and
  over how many seeds).
- **Tables use `booktabs`**, no vertical rules, aligned decimals, one bolded best
  value per column, and no bolding of statistically indistinguishable results
  unless the tie is explained.
- **Imagery is its own craft.** Qualitative grids vary one thing per axis, state
  their selection criterion, and include failures. Insets, zoom callouts, and
  arrows go in an editable vector layer over the image, never flattened in.
- **Diagram-generator output is not a paper figure.** Mermaid, Graphviz defaults,
  SmartArt, and draw.io themes carry a house style that reads as a slide dropped
  into a paper. Think in them if you like, then redraw in TikZ or a vector editor
  with the paper's fonts and palette.

Two assets ship with this skill so the output looks consistent from the first
draft: [`assets/tikz-paper-styles.tex`](assets/tikz-paper-styles.tex), a shared
node and arrow style block with one place to restyle every diagram, and
[`assets/paper.mplstyle`](assets/paper.mplstyle), a matplotlib style sheet matched
to two-column paper geometry.

Check the built figures mechanically:

```bash
python3 "$RP/check_figures.py" paper/figures/ --column-width 3.25
```

It reports raster figures that should be vector, DPI below the print threshold,
suspiciously small embedded text, and palettes that collide under the common
colorblindness simulations. It cannot tell you whether the figure is worth
including; that judgment is yours.

**Gate:** Figure 1 conveys the contribution without the text; every figure and
table is referenced in the body, readable at print size, and self-contained in its
caption.

### Phase 9 — Reference and citation integrity

A fabricated citation ends the paper's credibility in one sentence, and most venues
treat it as misconduct. Load [`references/citations.md`](references/citations.md).

```bash
python3 "$RP/check_references.py" refs.bib paper/main.tex
python3 "$RP/check_references.py" refs.bib --list-unverifiable
```

The checker handles hygiene: duplicate keys, missing fields, `et al.` collapsed into
an author field, unbraced acronyms BibTeX will lowercase, malformed DOIs and years,
arXiv entries that likely have a published version, cited keys with no entry, and
entries shaped like a citation nobody verified.

Three things it cannot do, which are the phase's real work. **Verify existence**:
every entry resolves to a real work with the right authors, venue, and year, and
anything that does not becomes `[CITATION NEEDED]` rather than a plausible-looking
guess. **Verify support**: the cited work actually says what the sentence claims, at
the setting and in the direction claimed. **Verify coverage**: the closest two to
four works are cited and differentiated, concurrent work is acknowledged, and
nothing was cited as padding.

Under double-blind review, self-citations stay in the third person, and removing
your own closest prior work to protect anonymity is worse than the anonymity risk.

**Gate:** zero unverified entries, or every unverified entry is named in the report;
every claim-attached citation checked for support; the closest work cited.

### Phase 10 — Critical self-review

Now try to reject the paper. This is the phase that changes outcomes, and it is
deliberately adversarial: the goal is to find every objection a real reviewer would
raise, while there is still time to fix it. Load
[`references/critical-review.md`](references/critical-review.md) and follow it.

The protocol in brief:

0. **Author self-review first.** Read the paper in one sitting, cold, as if a
   competitor wrote it, and answer ten questions in writing. The one that matters:
   *what am I hoping no reviewer looks at closely?* Every author has an answer, and
   writing it down forces the choice between fixing it, scoping around it, and
   disclosing it.
1. **Four reviewer personas**, each reading for different failure: the **expert**
   (technical novelty, baselines, math, hidden assumptions), the **adjacent**
   (clarity, motivation, does this matter outside the subfield), the **skeptic**
   (overclaiming, leakage, weak evaluation, missing citations), and the
   **reproducer** (could I rebuild this from the paper alone).
2. **Red-team the central claim.** State the strongest version of "this result is
   an artifact, not a finding," then check whether the paper rules it out.
3. **Score and rank.** Severity-ranked issues: fatal, major, minor, with expected
   score impact and effort for each.
4. **Area chair meta-review.** What consensus forms, what moves a borderline
   paper, which single issue is decisive.
5. **Patch loop.** Fix the fatal and major issues, then re-run the personas on the
   revised text. Stop at a fixed point or three passes, and report honestly what
   remains rather than declaring victory.

**Gate:** no fatal issue survives, every major issue is fixed or has a written
decision to accept the risk, and the residual risks are listed in the report.

### Phase 11 — Human-voice prose pass

Reviewers increasingly say a paper "reads like it was generated." That perception
costs scores independent of the science, and the underlying tells (vacuity, uniform
sentence rhythm, rule-of-three padding, hedging stacks, empty conclusions) are also
just bad academic writing.

Run the bundled [`human-voice`](../human-voice/SKILL.md) skill over the prose in
`register: academic`, with the paper-specific rules in
[`references/prose.md`](references/prose.md). Order matters, and it is the human-voice
order: cut vacuity, vary rhythm, dismantle templates, cut stance tells, then fix
diction last.

```bash
# baseline, then rewrite, then confirm the delta
python3 "${CLAUDE_PLUGIN_ROOT:-.}/skills/human-voice/scripts/detect_ai_prose.py" --register academic paper/main.tex
python3 "${CLAUDE_PLUGIN_ROOT:-.}/skills/human-voice/scripts/detect_ai_prose.py" --baseline before.tex after.tex
```

Paper-specific invariants on top of the skill's own list: every number, unit, and
measured value; every `\cite`, `\ref`, `\label`, and equation; every hedge that
carries real scientific uncertainty ("under the assumptions of Theorem 2" is not
hedging to delete); defined notation and symbol names; and the exact scope of every
claim. Sharpen the wording, never the finding. The academic register keeps measured
hedging, the scholarly "we," and passive voice where the actor genuinely does not
matter; it cuts puffery, significance inflation, vague attribution, and the
"in conclusion" recap.

**Gate:** the claim inventory from Phase 0 diffs clean (nothing added,
strengthened, weakened, or dropped), and the linter score drops with no invariant
touched.

### Phase 12 — Artifacts, readiness, and submission package

Load [`references/artifacts.md`](references/artifacts.md) for supplementary
material, code and data release, datasheets and model cards, checklist answers, and
artifact-evaluation tracks. The rule that governs all of it: the main paper stands
alone, and the supplement holds depth rather than the argument.

The final checklist, all of which must hold:

- Abstract, introduction, experiments, and conclusion make the same scoped claim.
- Closest prior work is cited and differentiated.
- Main results use fair, strong, current baselines.
- Decisive results are in the main paper, not only the supplement.
- Every figure and table is readable in print and self-contained when skimmed.
- Every equation, variable, algorithm, theorem, and assumption is defined.
- Datasets, licenses, splits, preprocessing, prompts, seeds, hyperparameters, and
  hardware are documented.
- Artifacts are anonymized or de-anonymized as the venue requires.
- Limitations and ethics are specific to this paper, not boilerplate.
- LLM and agent use is disclosed if required.
- No fake citations, dead URLs, broken references, or unverified numbers.
- No identifying metadata in the PDF, zip, filenames, repository, or links.
- The current official venue rules have been checked, not assumed.

Then produce the submission package: main PDF, supplementary material, code and
data links in the required state, checklist answers with section pointers, and the
list of anything still open. Submission mechanics that end papers before review
(abstract-registration deadlines, form fields that must match the PDF, deadline-hour
server load) are in [`references/lifecycle.md`](references/lifecycle.md).

## Post-submission modes

### Rebuttal

A rebuttal is not a second paper. Its job is to change reviewer belief on the
issues that decide the outcome. Cluster the comments into themes, identify which
are decision-critical, answer each with evidence rather than defensiveness, concede
what is true, and correct misunderstandings politely. Respect the venue's limits on
new experiments, revisions, external links, and anonymity. Full procedure, phrasing
that works, and phrasing that backfires: [`references/rebuttal.md`](references/rebuttal.md).

### Discussion

At OpenReview venues the exchange continues after the response, in public, with
readers who are not your assigned reviewers. Keep answering, keep it short, update
the PDF if the venue allows revisions, and say plainly what changed. A reviewer who
sees the concern fixed in the paper raises their score more often than one who reads
a promise.

### Camera-ready

De-anonymize as allowed, add required impact, ethics, reproducibility, conflict,
LLM-use, funding, and checklist material, fold in reviewer-requested clarifications
without changing the accepted contribution, verify every citation and upgrade arXiv
entries to peer-reviewed versions, and re-run Phases 8, 9, 11, and 12 on the final
text. Details: [`references/camera-ready.md`](references/camera-ready.md).

### Resubmission after a rejection

Read the reviews twice with a day in between, separate the fixable from the
fundamental, and fix before resubmitting rather than shopping the same PDF to the
next venue; reviewer pools overlap. Reviews are the cheapest critical review
available, so feed them into Phase 10 as known objections. Work rejected for being
"not novel enough" rather than wrong is often a better fit for a rolling-review
venue, which is a legitimate first choice and not a consolation prize. Ladder and
mechanics: [`references/targeting.md`](references/targeting.md) and
[`references/lifecycle.md`](references/lifecycle.md).

## Output templates

Every mode returns a structured report. Full templates, including the acceptance
audit, section rewrite, experiment plan, figure spec, critical review, and rebuttal
formats, are in [`references/templates.md`](references/templates.md). The acceptance
audit is the default:

```text
Verdict: [Not ready / Borderline / Competitive / Strong]
Target venue fit: [venue + rationale]
Core thesis: [one sentence]
Likely reviewer summary: [2-3 sentences]
Accept case: [ranked reasons]
Reject case: [ranked reasons]
Fatal issues: [must fix before submission]
Major issues: [score-impacting]
Minor issues: [polish]
Missing evidence: [experiments / proofs / analysis]
Figure and table findings: [Phase 8]
Reference findings: [Phase 9: unverified entries, coverage gaps, arXiv upgrades]
Prose findings: [Phase 11, with linter delta]
Compliance risks: [venue rules]
Highest-ROI fixes: [ordered action list, with effort]
Placeholders left for the author: [every [EXPERIMENT NEEDED] / [VERIFY], or "none"]
```

## Style of assistance

Be direct and concrete. Prefer exact replacement text, named reviewer risks, and
ranked fixes over general advice. Say what needs verification instead of guessing.
When the paper is weak, say so plainly, and pair every criticism with a path to
improvement. The user is trying to get in, not to feel good.
