# Prose pass for papers (Phase 8)

This phase runs the bundled [`human-voice`](../../human-voice/SKILL.md) skill over
the paper in `register: academic`, with the additional invariants and register
rules below. Read the human-voice SKILL.md for the method; read this file for what
changes when the text is a paper.

## Why a paper needs this

Two reasons, and the second matters more.

Reviewers now say "this reads as generated," and that perception costs score
independent of the science. The tells they name are the same ones that make
academic writing bad anyway: paragraphs that say nothing, uniform sentence rhythm,
rule-of-three padding, hedging stacks, an "in conclusion" recap, and a survey where
a verdict belongs. Fixing them improves the paper whether or not anyone suspected a
model.

The risk in the other direction is real too. A rewrite that chases voice can
sharpen a claim past its evidence, drop a caveat, or invent a specific. In a paper
that is not a style problem, it is a correctness problem. The invariants below are
stricter than human-voice's defaults for exactly this reason.

## Order of operations

Run the prose pass **after** Phase 7, not before. Critical review changes claims,
and rewriting prose around a claim that is about to be narrowed is wasted work.
Re-run the invariant diff after any later edit.

Within the pass, keep the human-voice order, because structure beats vocabulary:

1. Cut vacuity.
2. Vary rhythm.
3. Dismantle templates (rule of three, bold-bullet lists, "not X but Y").
4. Cut stance tells (meta-commentary, empty conclusions, false balance).
5. Fix diction last.

## Paper invariants

Everything on human-voice's invariant list, plus:

- **Every number, unit, tolerance, and measured value**, including numbers inside
  prose ("a 12-point gain") that must match the table.
- **Every `\cite`, `\ref`, `\label`, `\eqref`, and bibliography key.**
- **Every equation, symbol, and defined notation.** Renaming a variable for flow
  breaks the math.
- **Scientific hedges that carry real uncertainty.** "Under the assumptions of
  Theorem 2," "on the three datasets we tested," and "we did not evaluate
  multilingual settings" are scope, not hedging. Deleting them turns an honest
  statement into an overclaim, which is the most damaging failure this pass can
  produce.
- **Claim scope.** You may sharpen how a claim reads. You may not widen what it
  covers, strengthen its certainty, or drop its conditions.
- **Venue-required phrasing**: checklist answers, ethics statements, funding and
  conflict disclosures, and license text stay as the venue specified them.
- **Anonymity.** The rewrite must not introduce a first-person reference to prior
  work or any identifying detail.
- **Quotations and reviewer text** stay verbatim.

If a rewrite would touch any of these, revert that span and keep the original.

## Academic register: what stays

The academic profile is not the marketing profile with longer words. Keep:

- **Measured hedging** where uncertainty is real. "suggests" when the evidence
  supports a suggestion is precision, not weakness.
- **The scholarly "we."** It is standard in ML writing and is not a tell.
- **Passive voice where the actor does not matter.** "Models were trained on 8
  A100s" is fine. "It was decided to exclude three datasets" is not, because the
  actor is exactly what a reviewer wants to know.
- **Technical density.** Do not simplify "p99 latency," "FSDP," or "off-policy
  correction" into vaguer language in the name of readability.
- **Consistent terminology.** One name per concept, always. This overrides any
  instinct to vary word choice.
- **Formal transitions where they carry logic.** "Therefore" earning its place is
  not a tell; "Furthermore" as glue between unrelated paragraphs is.

## Academic register: what goes

<!-- human-voice: ignore-start -->
<!-- This section quotes the tells it is telling you to remove; the linter would
     otherwise flag the examples themselves. -->

- **Significance inflation**: "opens new avenues," "paves the way," "cannot be
  overstated," "of paramount importance," "now more than ever."
- **Puffery**: "novel," "state-of-the-art," "comprehensive," "extensive
  experiments," "robust," "seamless," used as adjectives rather than as measured
  claims. If the paper says "extensive experiments," replace it with the count.
- **Vague attribution**: "studies show," "it is widely believed," "recent work has
  demonstrated" with no citation. Either cite it or cut it.
- **Meta-commentary**: "In this section, we will discuss," "It is worth noting
  that," "This paper aims to explore." State the content.
- **Hedging stacks**: "may potentially somewhat improve." Commit, or name the
  uncertainty once and precisely.
- **The empty conclusion**: a paragraph restating the abstract with "In
  conclusion." End on the last real point.
- **Fence-sitting**: "several approaches exist, each with tradeoffs." Say which one
  wins in this setting and why the others lose.
- **Rule-of-three padding**: "efficient, scalable, and robust." Say the one that is
  measured.
- **Em-dash overuse.** Replace nearly all of them with a comma, period, colon, or
  parentheses, and vary the replacement so the rhythm does not flatten.
- **Uniform sentence length.** Mix short sentences against long ones. Method
  sections are the worst offenders and the easiest to fix.
- **False agency**: "the data tells us," "the results demonstrate a commitment
  to." Name what was measured.
- **Restatement.** Saying the contribution in the abstract, the introduction, the
  method preamble, and the conclusion in near-identical words is padding that
  reviewers read as thin content.

<!-- human-voice: ignore-end -->

## Word-level craft

Below the structural tells is the sentence, and papers are judged on a small number
of recurring sentence types. Get these patterns right and the prose stops being
noticeable, which is the goal.

**Stating a result.** Name the setting, the direction, and the size, and say what
was held fixed.

- Weak: "Our method significantly outperforms the baseline."
- Better: "On LongBench-QA, accuracy rises from 61.2 to 72.4 under matched inference
  cost (Table 1)."

**Stating a mechanism.** The verb carries the claim, so choose it for the strength
of evidence you have: *causes* and *because* need an ablation; *is associated with*
and *suggests* do not.

- "The gain concentrates above 32k tokens, which suggests the bottleneck is
  retrieval recall rather than reasoning capacity."

**Scoping a claim.** Put the limit in the same sentence, not a paragraph later.

- "This holds for the three English benchmarks we evaluate; we did not test
  multilingual settings."

**Comparing to prior work.** Name the difference at the mechanism level, and be fair.

- Weak: "Unlike prior work, our method is more effective."
- Better: "Prior gating schemes use a fixed confidence threshold; ours learns the
  gate from verifier agreement, which is what removes the tuning per dataset."

**Precision in verbs.** *Improves, reduces, matches, degrades, fails, holds* say
things. *Leverages, utilizes, facilitates, enhances, addresses* mostly do not.
Prefer the verb that names the actual operation: "we cache the encoder states"
beats "we leverage caching mechanisms".

**Naming things once.** Introduce a term in the sentence that first needs it,
define it in the same sentence, and never rotate synonyms for variety. The reader
is tracking objects; renaming one is a bug, not a style.

**Numbers in prose.** Match the table exactly, including significant digits. Write
"12 to 18 points" rather than "12-18%" when the unit is percentage points, since
those are different quantities and reviewers notice.

**Hedging calibration.** Three levels, used deliberately: *shows* when the evidence
is direct, *suggests* when it is indirect or partial, *may* when it is a hypothesis
you are naming rather than testing. Stacking them ("may potentially suggest") reads
as evasion; using the wrong one reads as overclaiming.

## Section-specific notes

- **Abstract**: the densest text in the paper and the most damaged by filler. Every
  sentence carries one of the seven elements from
  [`architecture.md`](architecture.md). Cut anything that carries none.
- **Introduction**: watch for the five-paragraph mold and for restating the
  abstract. The introduction should add stakes and tension the abstract had no room
  for.
- **Method**: precision over flow. This section may read densely. Do not trade a
  defined term for a smoother synonym.
- **Experiments**: lead each subsection with the finding, then the setup. Cut
  narration of what the table already shows; add the interpretation the table
  cannot.
- **Related work**: the section most prone to vacuous summary sentences. Every
  sentence should say what a prior work assumed, solved, or left open.
- **Limitations**: honest and specific. Hedging here is content, not style.
- **Rebuttal**: courteous and direct, no sycophancy beyond one thanking clause, no
  padding. Reviewers read dozens.

## Running it

```bash
HV=skills/human-voice/scripts/detect_ai_prose.py   # paths from the repo root

# baseline
python3 "$HV" --register academic paper/main.tex

# after the rewrite, with the delta
python3 "$HV" --baseline paper/main.orig.tex paper/main.tex

# machine-readable, for CI
python3 "$HV" --json --register academic paper/main.tex
```

The linter reads LaTeX as text, so expect noise from markup. Judge the score by its
delta rather than its absolute value, and confirm every flagged span by eye before
changing it. Never let `--fix` run unattended over a `.tex` file that has not been
committed: mechanical substitution inside math mode, citation keys, or verbatim
blocks does damage that is tedious to find.

## Gate

The pass is done when:

- The Phase 0 claim inventory diffs clean: nothing added, strengthened, weakened,
  or dropped.
- The linter score has dropped and no invariant moved.
- No dimension of the human-voice self-critique scores below 1.
- Every placeholder left in the text is listed in the report.

Report the result in the Humanization Audit format from the human-voice skill, with
one extra line: `Claim diff: +N added / N strengthened / N weakened / N dropped`,
which must read all zeros.
