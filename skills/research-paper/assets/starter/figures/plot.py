#!/usr/bin/env python3
"""Example result plot, generated at final printed size.

The rule this file exists to enforce: generate at the width the paper will use and
include at scale 1.0. A plot drawn at 10 inches and included at 3.25 shrinks its
8pt labels to 2.6pt, which is the most common reason figures are unreadable in a
submitted paper.

    python3 plot.py            # writes fig-scaling.pdf next to this file
"""

import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt      # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
plt.style.use(os.path.join(HERE, os.pardir, "paper.mplstyle"))

# Replace with your measured results. Never invent numbers to make a plot look
# finished: an empty axis is honest, a fabricated curve is not.
x = [4, 8, 16, 32, 64, 128]
ours = [72.5, 72.4, 72.6, 72.2, 72.0, 71.8]
base = [72.1, 71.9, 71.2, 68.4, 62.1, 55.3]

fig, ax = plt.subplots(figsize=(3.25, 2.2))          # single column, final size
ax.plot(x, ours, marker="o", label="Ours")
ax.plot(x, base, marker="s", linestyle="--", label="Retrieval baseline")
ax.set_xscale("log", base=2)
ax.set_xlabel("Context length (k tokens)")
ax.set_ylabel("Accuracy (%)")
ax.legend()

# Direct labels beat a legend when there are only two series and space is tight.
# Color never carries meaning alone: the dashed line does half the work here, so
# the figure survives a grayscale print.

fig.savefig(os.path.join(HERE, "fig-scaling.pdf"))
print("wrote fig-scaling.pdf at 3.25 in wide")
