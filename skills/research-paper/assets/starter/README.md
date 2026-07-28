# Paper starter

Copy this directory next to your paper and start from it. It bakes the pipeline
into the file layout so the checks are cheap to run from day one instead of the
week of the deadline.

```
main.tex        the skeleton, with the pipeline as comments to delete as you go
refs.bib        an empty bibliography with the field conventions in a comment
Makefile        build + `make check` (compliance, references, figures)
figures/plot.py a matplotlib example at final column width
paper-ci.yml    drop into .github/workflows/ to run the checks on every push
```

## Start

```bash
cp -r <plugin>/skills/research-paper/assets/starter my-paper
cd my-paper
cp <plugin>/skills/research-paper/assets/tikz-paper-styles.tex .
cp <plugin>/skills/research-paper/assets/paper.mplstyle .
# replace \documentclass{article} in main.tex with the venue's class
make            # build
make check      # compliance, references, and figures
```

Set `RP` in the Makefile to wherever the plugin lives, and `VENUE` to your target.

## Order of work

Fill `main.tex` top-down, but write the abstract last and Figure 1 early: if you
cannot draw the contribution, the thesis is not sharp enough to write eight pages
around. Run `make check` before every commit and `/paper-review` two weeks before
the deadline, while there is still time to run what it asks for.
