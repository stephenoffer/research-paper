# Professional figures, diagrams, and tables (Phase 6)

Reviewers skim before they read, and the skim is the title, Figure 1, the main
table, and the captions. A paper whose figures carry the argument gets read
generously. A paper whose figures are screenshots of a whiteboard at 40% opacity
does not.

This reference covers the craft: what each figure type is for, how to design
Figure 1, the typography and sizing rules that decide legibility, color that
survives colorblindness and grayscale printing, the three tooling paths that work
in practice, table design, caption craft, and the honesty rules.

## The one rule

**Every figure answers one question, and you can state it before you draw.**

Write the question first: "How do the three components connect and what flows
between them?" or "Does the gain persist as context length grows?" If you cannot
write the question, the figure is decoration and it costs a quarter page that the
paper needs. Cut it or merge it.

The corollary: the caption answers that question, and the reader who reads only
figures and captions gets the paper's argument.

## Figure taxonomy

| Type | Question it answers | Best tool | Common failure |
|---|---|---|---|
| **Concept / Figure 1** | What is the idea? | TikZ, draw.io redrawn as vector | Boxes and arrows with no information; a pipeline that restates the abstract |
| **System / pipeline** | What are the components and what flows between them? | TikZ | Every module shown at equal weight, hiding what is new |
| **Method schematic** | How does the mechanism work? | TikZ | Notation in the figure that disagrees with the text |
| **Main result plot** | Does the claim hold? | matplotlib, PGFPlots | Too many series, no direct labels |
| **Ablation** | Which component causes the gain? | Bar or dot plot | Bars starting at a non-zero baseline |
| **Scaling** | How does it behave as X grows? | Log-log line plot | Unlabeled log axes, extrapolation past the data |
| **Sensitivity** | How fragile is it? | Small multiples | Twelve panels at illegible size |
| **Qualitative grid** | What does it actually produce? | Image grid | Only successes, no selection criterion |
| **Failure analysis** | When does it break? | Annotated examples | Absent, which reviewers notice |
| **Distribution** | What does the spread look like? | Box, violin, strip plot | A bar chart of means hiding bimodality |

## Designing Figure 1

Figure 1 has one job: after ten seconds on page 1, the reader can say what the
paper does. Patterns that work:

1. **Problem then insight.** Left panel shows what breaks with existing methods,
   right panel shows what this paper does differently. The contrast carries the
   claim. Strongest when the failure is visual and immediate.
2. **Pipeline with the novelty highlighted.** Show the full system, but weight it:
   the new component in the accent color and full contrast, standard components in
   gray. A reviewer should see what is new without reading a word.
3. **Headline result up front.** When the result is the story (a scaling curve, a
   phase transition, a surprising crossover), put the plot on page 1 with the
   axes and one annotation that names the finding.
4. **The mechanism in one picture.** For papers whose contribution is
   understanding rather than a method: the diagram that explains why the
   phenomenon happens.

Rules for it:

- It fits in one column unless the paper is single-column, and it stays legible at
  that width.
- Text inside it uses the paper's terminology, exactly. A figure that says
  "encoder" while the text says "context encoder" costs the reader a lookup.
- No unexplained icons or clip art. A cartoon robot is a tell that the idea was
  thin.
- The caption is three to five sentences: what the figure shows, how to read it,
  and what to conclude.
- Draw it after Phase 2 and before Phase 4. If you cannot draw the contribution,
  the thesis is not sharp yet, and that is worth knowing before you write 8 pages.

## Sizing and typography

This is where most figures die. A plot generated at 10-inch width and included at
3.25 inches has all its text scaled to a third of its nominal size, and 9pt labels
become 3pt.

**Generate at final size and include at scale 1.0.** Do not rely on
`\includegraphics[width=\columnwidth]` to fix a plot drawn at the wrong geometry.

Get the exact target width from LaTeX rather than guessing:

```latex
\showthe\columnwidth   % or add \the\columnwidth in the body and read the PDF
```

Typical values, to be verified against the venue's class file: a two-column
ICML/CVPR-style column is roughly 3.25 inches, a full two-column span roughly 7
inches, and a single-column NeurIPS-style text block roughly 5.5 inches. Convert
points to inches at 72.27 pt per inch.

Then:

- **Minimum text size in a figure is 7pt at final printed size**, and 8pt is
  better. Axis labels, tick labels, legend text, and node text all count.
- **Match the paper's font family.** Times-like text in a Computer-Modern paper is
  visible and looks bolted on. Use the `pgf` backend or TikZ so figure text is
  typeset by LaTeX itself, or set matplotlib to a matching serif family.
- **Line widths of at least 1pt** for data lines, 0.5pt for axes and gridlines.
  Hairlines vanish in print.
- **Marker size scales with the figure**, and markers differ in shape, not only in
  color.
- **Kill the chart junk**: no 3D bars, no drop shadows, no gradient fills, no
  boxes around legends that fight the plot, no background fill.
- **Aspect ratio follows the data.** Trends read best when the average slope of the
  data is near 45 degrees; a curve squashed into a wide short panel hides its
  shape.

The bundled [`../assets/paper.mplstyle`](../assets/paper.mplstyle) sets these
defaults for matplotlib, and [`../assets/tikz-paper-styles.tex`](../assets/tikz-paper-styles.tex)
does the same for TikZ diagrams.

## Color

**Use a colorblind-safe palette.** Roughly 8% of men with northern European
ancestry have red-green color vision deficiency, which means red-versus-green
encoding fails for a meaningful share of your reviewers.

The Okabe-Ito palette is the safe default. Eight colors, distinguishable under the
common deficiency types:

| Name | Hex | RGB |
|---|---|---|
| Black | `#000000` | 0, 0, 0 |
| Orange | `#E69F00` | 230, 159, 0 |
| Sky blue | `#56B4E9` | 86, 180, 233 |
| Bluish green | `#009E73` | 0, 158, 115 |
| Yellow | `#F0E442` | 240, 228, 66 |
| Blue | `#0072B2` | 0, 114, 178 |
| Vermillion | `#D55E00` | 213, 94, 0 |
| Reddish purple | `#CC79A7` | 204, 121, 167 |

Rules on top of the palette:

- **Never encode meaning in color alone.** Pair color with line dash pattern,
  marker shape, or direct labels. Print the figure in grayscale and check that it
  still reads. This is also the accessibility floor.
- **Sequential data uses a perceptually uniform colormap** (viridis, cividis,
  magma). Never jet or rainbow: it invents visual boundaries the data does not
  have and collapses under grayscale.
- **Diverging data uses a diverging map centered at the meaningful zero**, and the
  center is stated in the caption.
- **Use at most five or six series in one plot.** Past that, split into small
  multiples or highlight two series and gray out the rest.
- **Gray is a color.** Pushing context to gray and giving the accent to your method
  is the single cheapest way to make a plot argue.
- **Keep one palette across the whole paper.** The same method is the same color in
  every figure, including the appendix.

## Tooling

Three paths work. Pick one per figure class and stay consistent.

### TikZ and PGFPlots (diagrams and plots inside LaTeX)

Best for concept figures, system diagrams, and any plot where matching the paper's
typography matters. Text is typeset by LaTeX, so sizes and fonts match exactly, and
the output is vector.

Define styles once and reuse them, so restyling every figure is one edit. The
bundled [`../assets/tikz-paper-styles.tex`](../assets/tikz-paper-styles.tex) gives a
starting namespace: box, emphasized box, gate, lane, arrow, dashed arrow, label.

Two practical notes. Inline `tikzpicture` blocks build with stock TeX Live and need
no external binaries, which keeps the paper reproducible on a clean machine and in
CI. And when compile time becomes painful, `\usetikzlibrary{external}` caches each
figure as a PDF so unchanged figures are not rebuilt.

### matplotlib (data plots)

Best for anything driven by result files. Load the bundled style sheet, generate at
final width, and export PDF:

```python
import matplotlib.pyplot as plt
plt.style.use("assets/paper.mplstyle")

fig, ax = plt.subplots(figsize=(3.25, 2.2))   # single column, final size
ax.plot(x, y, label="Ours")
ax.plot(x, y_base, label="Baseline", linestyle="--", color="0.55")
ax.set_xlabel("Context length (tokens)")
ax.set_ylabel("Accuracy (%)")
ax.legend(frameon=False)
fig.savefig("figures/fig-scaling.pdf", bbox_inches="tight", pad_inches=0.01)
```

Use `matplotlib.backends.backend_pgf` when you want LaTeX to typeset the figure
text. Save PDF, never PNG, for anything that is not a photograph or a rendered
image grid. Keep the plotting script in the repository next to the data so every
figure regenerates with one command.

### draw.io / Inkscape / Illustrator (visual editing)

Best when a diagram needs visual iteration and the layout is fiddly. Two ways to
finish:

- Export PDF and `\includegraphics` it. Fast, but adds an external build
  dependency and the figure's fonts stop matching the paper.
- Draft visually, then re-encode as TikZ. Slower once, and then the figure lives in
  the paper with matching type and no external tool. This is the right choice for a
  camera-ready figure you will edit again during revisions.

Keep the editable source in the repository either way, so the next author can
change the diagram instead of redrawing it.

### Never

- Screenshots of plots, slides, or notebooks.
- Figures with a white background box that clashes on a colored page.
- JPEG for anything with text or lines: the compression artifacts are visible.
- Bitmap fonts, or text rendered as an image.

## Photographs, renders, and qualitative grids

Not every figure is a plot. Papers in vision, robotics, graphics, and generative
modeling live or die on imagery, and imagery has its own craft.

**Preparing the image itself:**

- **Resolution at print size, not on screen.** 300 DPI at the printed width is the
  floor, 600 for anything with fine structure. A 512x512 sample printed 1.6 inches
  wide is 320 DPI; the same sample across a full column is 158 DPI and looks soft.
- **PNG for anything rendered or synthetic**, JPEG only for photographs, and then at
  high quality. JPEG artifacts around text and edges are visible in print and read
  as carelessness.
- **Crop hard.** Show the part that carries the claim. A full frame where the
  interesting region is 10% of the pixels wastes the space and the reader's time.
- **Keep one aspect ratio across a grid**, and one scale bar convention if physical
  size matters.
- **Do not upscale.** An interpolated image looks worse than a smaller honest one.
- **Color-manage deliberately.** sRGB, embedded, no surprises at the printer.

**Qualitative grids** (the standard figure for "what does it actually produce"):

- **One variable per axis.** Rows are methods, columns are inputs, or the reverse,
  but never both mixed.
- **Same input across the row**, so the comparison is real.
- **State the selection criterion in the caption**: random sample, first N of the
  test set, or hand-picked and labeled as such. A grid with no stated criterion is
  read as cherry-picked, because it usually is.
- **Include failures.** A grid of only successes is the single most common reason a
  vision reviewer stops trusting a paper. Give failures their own row or their own
  figure and discuss them.
- **Label rows and columns outside the grid**, not on top of the images.
- **Tight, even gutters**, and no drop shadows or rounded corners.

**Annotating an image** so it argues rather than illustrates:

- **Insets and zoom callouts**: draw the source box on the full image, connect it to
  the magnified inset with two lines, and use the same accent color for both. Keep
  the inset border thin and the magnification factor stated.
- **Arrows and circles** to point at what matters, in one accent color, with a
  consistent stroke weight. Two or three per image, not ten.
- **Text on images** needs a background plate or an outline to stay legible on any
  underlying content, and still obeys the 7pt floor.
- **Difference maps** beat side-by-side comparisons when the change is subtle. State
  the color mapping and its range.
- **Keep the annotation layer editable**: annotate in TikZ over `\includegraphics`,
  or in the vector editor, never by flattening text into the raster.

**Montages and composites.** Build them with a layout tool that gives exact control
(TikZ, `subcaption`, or a vector editor), not by pasting into a slide and
screenshotting. Every subfigure gets its own label so the text can point at it.

## Tools, and what looks unprofessional

The tooling choice shows in the output more than authors expect.

**What reads as professional:** TikZ and PGFPlots (typography matches the paper
exactly), matplotlib with a style sheet, Inkscape or Illustrator for hand-drawn
vector work, and Blender or a domain renderer for 3D. What they share is vector
output, controlled typography, and a consistent palette.

**What reads as unfinished**, and why:

- **Diagram-generator output pasted in as-is.** Mermaid, Graphviz defaults,
  draw.io's default theme, PowerPoint SmartArt, and Google Drawings all have a
  recognizable house style: fixed pastel fills, drop shadows, rounded rectangles,
  Arial or Helvetica against your Computer Modern body text, and arrowheads that
  match nothing else in the paper. A reviewer registers it as a slide dropped into a
  paper. **Mermaid in particular is a documentation tool, not a figure tool**: it
  has no control over size, typography, or layout, and it renders as raster in most
  pipelines. Use these tools to think, then redraw the result in TikZ or a vector
  editor with the paper's fonts and palette.
- **Screenshots of anything**: plots, notebooks, terminals, slides, other papers.
  Regenerate the artifact instead.
- **Clip art, stock icons, and cartoon mascots.** A robot icon next to "LLM" adds
  nothing and signals that the figure had no better content.
- **Default color cycles from a plotting library**, unchanged, differing between
  figures in the same paper.
- **Mixed fonts across figures**, which happens automatically when three co-authors
  use three tools.
- **Gradient fills, 3D bars, drop shadows, beveled boxes**: chart junk that costs
  ink and adds no information.

The test: put all your figures on one screen at thumbnail size. If they do not look
like they came from the same paper, they do not look professional, whatever the
individual quality.

## Tables

Tables are figures made of numbers. Same standard.

- **Use `booktabs`**: `\toprule`, `\midrule`, `\bottomrule`, and no vertical rules
  at all. Vertical rules are the clearest sign of an unedited table.
- **Align decimals** and keep a consistent number of significant digits within a
  column. Three digits when the variance is in the second is false precision.
- **Report variance** next to the mean, in a consistent format (`72.4 ± 0.8`), with
  a caption line saying what the interval is and over how many seeds.
- **Bold only the true best value per column**, and do not bold ties inside the
  noise unless the caption explains the tie.
- **Arrows in the header** (`Accuracy ↑`, `Latency (ms) ↓`) so direction is
  unambiguous.
- **Group related rows** with `\midrule` and a small italic subheading rather than
  a color band.
- **Your method last**, or set off with a rule, so the eye finds the comparison.
- **Keep units in the header**, not in every cell.
- **Fit the column.** A table in 6pt type to avoid a line break is a formatting
  violation at most venues and unreadable everywhere.

Long tables move to the appendix, with the decisive subset in the body. A table
that spans a page and a half in the main paper wastes the space that a figure
would use better.

## Captions

- **Self-contained.** Dataset, metric, setting, direction, and the conclusion.
  A reviewer reading only captions should be able to summarize the results.
- **Lead with the finding, not the mechanics.** "Accuracy holds within 1 point out
  to 128k tokens while the retrieval baseline degrades after 32k" beats "Accuracy
  versus context length."
- **Figure captions go below, table captions above.** Follow the venue's template.
- **State the selection criterion** for qualitative examples: random sample, first
  N of the test set, or hand-picked and labeled as such.
- **Define every visual encoding**: what the shaded band is, what the error bars
  are, what the dashed line means.
- Three to five sentences for Figure 1 and the main result. One or two for the
  rest.

## Honesty rules

These are the ones that get papers rejected, not just criticized.

- **Bar charts start at zero.** If truncation is genuinely necessary, mark the
  break and say so in the caption.
- **Declare truncated or clipped axes**, always.
- **Label log axes as log** and never extrapolate a fit past the data range.
- **Say what the error band is.** Standard deviation, standard error, and a 95%
  interval look identical and mean different things.
- **Use the same axis range across panels** that a reader will compare, or say
  plainly that the ranges differ.
- **Do not rescale one method's curve** to make a comparison look closer or wider.
- **Qualitative grids include failures.** A figure of only successes with no stated
  selection process reads as cherry-picking, because it usually is.
- **The figure and the text agree.** A number in a plot that disagrees with the
  number in a table is the kind of thing a skeptical reviewer finds and then stops
  believing the rest of the paper.

## Accessibility

- Grayscale-safe (see color rules above).
- Contrast ratio of at least 4.5:1 for text against its background.
- Alt text for each figure when the venue's accessibility guidelines ask for it,
  describing what the figure shows rather than repeating the caption.
- No meaning conveyed by hue alone, no meaning conveyed by position alone in a
  figure that is described in text.

## Mechanical check

```bash
python3 skills/research-paper/scripts/check_figures.py paper/figures/ \
    --column-width 3.25
```

Reports raster images that should be vector, DPI below the print threshold,
oversized files, figures whose natural width differs enough from the target column
width that included text will shrink below 7pt, and color pairs that converge under
simulated deuteranopia and protanopia. It reads PDF, PNG, JPEG, EPS, and SVG. It
does not judge whether the figure deserves the space.

The color check has two tiers, because the simulation is an approximation. A
**major** finding means two colors collapse into each other for a dichromat. A
**minor** finding means they separate mostly by lightness, which holds up poorly in
thin lines and small markers. Okabe-Ito itself trips the minor tier on its closest
pair, which is accurate rather than a false alarm: pair color with a dash pattern or
marker shape and the ambiguity disappears.

You can check a palette without any files:

```bash
python3 skills/research-paper/scripts/check_figures.py --palette "#0072B2,#D55E00,#009E73"
```

## Figure review checklist

Before submission, for every figure and table:

- [ ] Answers one stated question.
- [ ] Referenced in the body text, near where it is discussed.
- [ ] Vector, or raster with a stated reason and 300+ DPI.
- [ ] All text at least 7pt at final printed size, in a matching font.
- [ ] Legible when printed in grayscale.
- [ ] Colorblind-safe palette, meaning never carried by color alone.
- [ ] Axes labeled with units; direction of "better" unambiguous.
- [ ] Error bars defined; seeds stated.
- [ ] Caption self-contained and leads with the finding.
- [ ] Terminology matches the text exactly.
- [ ] Consistent colors and styles with every other figure in the paper.
- [ ] Source file (script or TikZ block) committed and regenerable.
- [ ] No identifying information in the figure or its metadata for a double-blind
      submission.
