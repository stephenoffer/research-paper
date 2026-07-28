# Structure and content balance

Section-by-section craft is in [`architecture.md`](architecture.md). This file is
about the shape of the whole document: how the page budget is spent, how much of
the paper should be prose versus figures versus tables versus math, and how the
argument reads front to back.

A paper can have every section right and still fail here. The two symptoms: a
method section that eats four pages while the experiments get one, and a paper that
is a sequence of correct paragraphs with no arc.

## Page budget

Budget the pages before writing, then hold yourself to it. For an 8-page main text
(ICML, CVPR, ACL style), a workable default for a method paper:

| Section | Pages | Notes |
|---|---|---|
| Introduction (with Figure 1) | 1 to 1.25 | Ends with the contribution list |
| Related work | 0.5 to 0.75 | Positioning, not a survey; can move later or split |
| Problem setup | 0.5 | Longer only when the setting is genuinely unusual |
| Method | 2 to 2.5 | Including the algorithm box or pipeline figure |
| Experiments | 2.5 to 3 | The largest block after method; this is what is judged |
| Analysis and ablations | inside experiments | Never a leftover half-column |
| Limitations | 0.25 | Or wherever the venue requires it |
| Conclusion | 0.15 | Three to five sentences |

For a 9-page NeurIPS-style budget, the extra page goes to experiments, not method.
For a theory paper, method and theory take more and experiments less, but a theory
paper with no worked example or toy experiment is harder to review than one with.

Two rules that survive every layout:

1. **Experiments plus analysis should be the largest block.** If the method section
   is longer, the paper reads as a proposal rather than a result. The exception is a
   theory paper, where the proofs carry the weight.
2. **The first page is 12.5% of an 8-page paper.** Spend it accordingly: stakes,
   tension, insight, Figure 1, and the contribution list. Nothing else belongs there.

When the paper runs long, cut in this order: background the reader already has,
repeated statements of the contribution, method detail that belongs in an appendix,
and tables that a figure would say faster. Never cut the ablation, the limitations,
or the variance reporting to make space; those are what a reviewer looks for.

## Content balance

A paper is prose, figures, tables, equations, algorithm boxes, and citations. Each
carries a different kind of information, and using the wrong one is why a paper
feels dense or thin.

| Content type | Share of the main text | What it is for |
|---|---|---|
| Prose | 55-70% | The argument, the mechanism, the interpretation |
| Figures | 15-25% of the area | Anything spatial, temporal, or comparative |
| Tables | 10-15% of the area | Exact numbers a reader will want to compare |
| Equations | as few as carry meaning | Definitions and the objective, not decoration |
| Algorithm box | 0 or 1 | A multi-step procedure that prose cannot hold |

Vision and generative papers run higher on figures; theory papers run higher on
math; systems papers run higher on tables. The failure is uniformity in the wrong
direction: a page of unbroken prose, or four consecutive tables with no
interpretation between them.

**Choosing the form:**

- **Figure** when the reader needs to see a trend, a comparison across a continuum,
  a structure, or a qualitative example. A curve beats a table of the same numbers
  when the shape is the point.
- **Table** when the reader needs exact values, or when the comparison is across
  categories rather than a continuum. A table beats a bar chart for eight numbers.
- **Prose** when the point is causal or interpretive. Neither a figure nor a table
  can say "the gain concentrates in the long-context regime, which suggests the
  bottleneck is retrieval recall rather than reasoning".
- **Equation** when precision matters and words would be ambiguous. Every displayed
  equation should be referenced in the text; if it never is, it is decoration.
- **Algorithm box** when the method has ordered steps with state. One is normal, two
  is a lot, three means the method section needs restructuring.

**The narration rule.** Never present a table or figure without saying what to
conclude from it. The pattern is: state the finding, point at the evidence,
interpret it. "Table 2 shows the results" is not narration, it is a caption read
aloud.

## Density and rhythm

- **Paragraphs**: three to six sentences. A paragraph over ten lines in a
  two-column layout is a wall; split it at the point where the topic turns.
- **One idea per paragraph**, with the role in the first sentence. A reader who
  reads only first sentences should get the argument.
- **Sentence length varies.** Uniformly long sentences read as machine-written and
  are tiring; uniformly short ones read as choppy. See [`prose.md`](prose.md).
- **Whitespace is not waste.** A page with no figure, no table, no equation, and no
  subsection break is a page reviewers skim.
- **Subsections**: use them when the section has genuinely separable parts. Five
  subsections in a two-page method section is fragmentation, not structure.
- **Signposting**: at most one forward reference per section ("we return to this in
  Sec. 5"). More than that means the order is wrong.

## The arc

Read the paper as a sequence of section-final sentences. They should form a chain:
each one sets up the next section's question. If two consecutive sections could be
swapped with no loss, the order is arbitrary and the reader will feel it.

The standard arc: *this matters → the obvious approach fails for this reason →
here is the insight → here is how it works → here is the evidence that it works →
here is where it does not → here is what changes.*

Two structural failures worth checking for:

- **The buried lede.** The most interesting result appears in Section 5.3 and is
  never mentioned in the abstract or introduction. Promote it.
- **The unmotivated section.** A section exists because papers usually have one, not
  because the argument needs it. The clearest example is a related-work section that
  summarizes papers without positioning against them.

## Consistency

One paper, one voice, one set of conventions:

- One term per concept, everywhere, including figures and captions.
- One notation, defined once, used identically in text, equations, and figure axes.
- One naming convention for methods, datasets, and metrics, matching how the field
  writes them.
- One tense per role: present for what the paper does, past for what was run.
- One heading case, one citation style, one number format, one unit convention.

Drift across a document reads as machine-written or committee-written even when
every sentence is fine.

## Structural self-check

Before the prose pass:

- [ ] Experiments plus analysis is the largest block, unless this is a theory paper.
- [ ] Page 1 carries stakes, tension, insight, Figure 1, and contributions.
- [ ] Every figure and table is narrated, not just referenced.
- [ ] No page is a wall of unbroken prose.
- [ ] Every displayed equation is referenced in the text.
- [ ] Section-final sentences chain into the next section's question.
- [ ] The most interesting result appears on page 1.
- [ ] One term per concept, one notation, one tense per role, end to end.
- [ ] Nothing decisive lives only in the appendix.
