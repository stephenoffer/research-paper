#!/usr/bin/env python3
"""Turn per-seed results into the numbers a paper is supposed to report.

Phase 7 says "report variance" and "do not bold a win inside the noise". This
script is what makes that concrete: give it your per-seed metric values and it
returns mean, spread, a confidence interval, and, for a comparison, whether the gap
survives the noise.

It exists because the most common evidence defect in a submitted paper is a
single-seed number in bold, and the second most common is a mean with no statement
of what the interval around it means.

Input, either way round:

    results.json   {"ours": [72.1, 71.8, 73.0], "baseline": [61.2, 60.9, 61.5]}
    results.csv    method,seed,value        (a header row, then one row per run)

Usage:
    python3 stats_summary.py results.json
    python3 stats_summary.py results.csv --compare ours baseline
    python3 stats_summary.py results.json --paired --json
    python3 stats_summary.py results.json --metric "Accuracy (%)" --digits 2

What it will not do: compute a p-value you can quote without thinking, correct for
multiple comparisons you did not declare, or decide whether your experiment was
fair. Confidence intervals answer "how sure am I of this number", not "is my method
better in general".

Exit codes: 0 fine, 1 a reporting problem worth fixing (too few seeds, a claimed
win inside the noise), 2 usage error. Standard library only.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import random
import statistics
import sys

BOOTSTRAP_N = 10000
SEED = 0            # fixed, so two runs of this script agree


# --------------------------------------------------------------------------
# Loading
# --------------------------------------------------------------------------

def load(path):
    """Return {name: [values]} from JSON or CSV. Raises ValueError with a
    message a human can act on."""
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            raw = fh.read(20 * 1024 * 1024)
    except OSError as exc:
        raise ValueError("cannot read %s: %s" % (path, exc))
    if not raw.strip():
        raise ValueError("%s is empty" % path)

    if path.lower().endswith(".json") or raw.lstrip()[:1] in "{[":
        return _from_json(raw, path)
    return _from_csv(raw, path)


def _from_json(raw, path):
    try:
        obj = json.loads(raw)
    except ValueError as exc:
        raise ValueError("%s is not valid JSON: %s" % (path, exc))
    if not isinstance(obj, dict):
        raise ValueError("%s must be an object mapping method name to a list of "
                         "per-seed values" % path)
    out = {}
    for name, values in obj.items():
        if isinstance(values, (int, float)):
            values = [values]
        if not isinstance(values, list) or not values:
            raise ValueError("%r must map to a non-empty list of numbers" % name)
        try:
            out[str(name)] = [float(v) for v in values]
        except (TypeError, ValueError):
            raise ValueError("%r contains a value that is not a number" % name)
    return out


def _from_csv(raw, path):
    rows = list(csv.reader(raw.splitlines()))
    rows = [r for r in rows if any(c.strip() for c in r)]
    if len(rows) < 2:
        raise ValueError("%s needs a header row and at least one data row" % path)
    header = [c.strip().lower() for c in rows[0]]
    try:
        name_col = next(i for i, c in enumerate(header)
                        if c in ("method", "system", "model", "name", "run"))
        value_col = next(i for i, c in enumerate(header)
                         if c in ("value", "score", "metric", "result", "accuracy"))
    except StopIteration:
        raise ValueError("%s needs a 'method' column and a 'value' column "
                         "(header seen: %s)" % (path, ", ".join(header)))
    out = {}
    for n, row in enumerate(rows[1:], 2):
        if len(row) <= max(name_col, value_col):
            raise ValueError("%s line %d has too few columns" % (path, n))
        try:
            out.setdefault(row[name_col].strip(), []).append(float(row[value_col]))
        except ValueError:
            raise ValueError("%s line %d: %r is not a number"
                             % (path, n, row[value_col]))
    return out


# --------------------------------------------------------------------------
# Statistics
# --------------------------------------------------------------------------

def summarize(values):
    n = len(values)
    mean = statistics.fmean(values)
    sd = statistics.stdev(values) if n > 1 else 0.0
    sem = sd / math.sqrt(n) if n > 1 else 0.0
    lo, hi = bootstrap_ci(values)
    return {"n": n, "mean": mean, "std": sd, "sem": sem,
            "ci_low": lo, "ci_high": hi,
            "min": min(values), "max": max(values)}


def bootstrap_ci(values, level=0.95, iterations=BOOTSTRAP_N):
    """Percentile bootstrap. Distribution-free, which matters because ML metrics
    are rarely normal and n is usually tiny. With n < 3 there is nothing to
    resample, so it returns the range itself."""
    n = len(values)
    if n < 2:
        return (values[0], values[0]) if values else (0.0, 0.0)
    if n < 3:
        return (min(values), max(values))
    rng = random.Random(SEED)
    means = []
    for _ in range(iterations):
        means.append(sum(values[rng.randrange(n)] for _ in range(n)) / n)
    means.sort()
    tail = (1.0 - level) / 2.0
    return (means[int(tail * iterations)], means[min(iterations - 1,
                                                     int((1 - tail) * iterations))])


def compare(a_values, b_values, paired=False, level=0.95, iterations=BOOTSTRAP_N):
    """Bootstrap the difference of means. Paired resamples seed indices together,
    which is the right thing when both methods ran on the same seeds."""
    diff = statistics.fmean(a_values) - statistics.fmean(b_values)
    if paired and len(a_values) != len(b_values):
        raise ValueError("paired comparison needs the same number of runs on both "
                         "sides (%d vs %d)" % (len(a_values), len(b_values)))
    na, nb = len(a_values), len(b_values)
    if min(na, nb) < 3:
        return {"diff": diff, "ci_low": None, "ci_high": None, "paired": paired,
                "reason": "fewer than 3 runs on one side; no interval is meaningful"}
    rng = random.Random(SEED)
    diffs = []
    for _ in range(iterations):
        if paired:
            idx = [rng.randrange(na) for _ in range(na)]
            diffs.append(sum(a_values[i] - b_values[i] for i in idx) / na)
        else:
            sa = sum(a_values[rng.randrange(na)] for _ in range(na)) / na
            sb = sum(b_values[rng.randrange(nb)] for _ in range(nb)) / nb
            diffs.append(sa - sb)
    diffs.sort()
    tail = (1.0 - level) / 2.0
    lo = diffs[int(tail * iterations)]
    hi = diffs[min(iterations - 1, int((1 - tail) * iterations))]
    return {"diff": diff, "ci_low": lo, "ci_high": hi, "paired": paired,
            "excludes_zero": (lo > 0 or hi < 0)}


# --------------------------------------------------------------------------
# Reporting
# --------------------------------------------------------------------------

def seed_warning(n):
    if n == 1:
        return ("fatal", "One run. A single-seed number is an anecdote, and "
                "reviewers say so. Run at least 3, preferably 5.")
    if n == 2:
        return ("major", "Two runs. Not enough to report a spread that means "
                "anything. Run at least 3, preferably 5.")
    if n < 5:
        return ("minor", "%d runs. Usable, but 5 is the number reviewers expect "
                "for a headline claim." % n)
    return (None, None)


def render(data, args):
    digits = args.digits
    problems = []
    lines = []
    metric = args.metric or "metric"

    lines.append("Per-method summary (%s)" % metric)
    lines.append("%-24s %5s %10s %10s %-22s" % ("method", "n", "mean", "std",
                                                "95% CI (bootstrap)"))
    stats = {}
    for name in sorted(data):
        s = summarize(data[name])
        stats[name] = s
        lines.append("%-24s %5d %10.*f %10.*f [%.*f, %.*f]"
                     % (name[:24], s["n"], digits, s["mean"], digits, s["std"],
                        digits, s["ci_low"], digits, s["ci_high"]))
        sev, msg = seed_warning(s["n"])
        if sev:
            problems.append((sev, "%s: %s" % (name, msg)))

    lines.append("")
    lines.append("Report it as, for example:")
    for name in sorted(data):
        s = stats[name]
        lines.append("  %s: %.*f ± %.*f (mean ± std over %d seeds)"
                     % (name, digits, s["mean"], digits, s["std"], s["n"]))
    lines.append("  State in the caption which interval you are showing; std, sem,")
    lines.append("  and a 95% CI look identical in a plot and mean different things.")

    pairs = []
    if args.compare:
        pairs = [tuple(args.compare)]
    elif len(data) == 2:
        names = sorted(data, key=lambda k: -statistics.fmean(data[k]))
        pairs = [(names[0], names[1])]

    for a, b in pairs:
        for name in (a, b):
            if name not in data:
                raise ValueError("no results named %r (have: %s)"
                                 % (name, ", ".join(sorted(data))))
        c = compare(data[a], data[b], paired=args.paired)
        lines.append("")
        lines.append("Comparison: %s minus %s%s" % (a, b, "  (paired)" if args.paired else ""))
        lines.append("  difference of means: %.*f" % (digits, c["diff"]))
        if c.get("ci_low") is None:
            lines.append("  no interval: %s" % c["reason"])
            problems.append(("major", "%s vs %s: %s" % (a, b, c["reason"])))
        else:
            lines.append("  95%% CI of the difference: [%.*f, %.*f]"
                         % (digits, c["ci_low"], digits, c["ci_high"]))
            if c["excludes_zero"]:
                lines.append("  The interval excludes zero: the gap survives "
                             "resampling of these runs.")
            else:
                lines.append("  The interval includes zero: on these runs the gap "
                             "is inside the noise.")
                problems.append(("major", "%s vs %s: the difference is inside the "
                                 "noise; do not bold it or claim it without more "
                                 "seeds or a narrower claim." % (a, b)))
        if not args.paired and len(data[a]) == len(data[b]):
            lines.append("  Both sides have %d runs: if they used the same seeds, "
                         "rerun with --paired for a tighter interval."
                         % len(data[a]))

    lines.append("")
    lines.append("This bounds sampling noise across the runs you supplied. It says "
                 "nothing about")
    lines.append("whether the comparison was fair, whether the baseline was tuned, "
                 "or whether the")
    lines.append("result generalizes: see references/evidence.md.")
    return lines, problems, stats


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("path", help="results.json or results.csv")
    ap.add_argument("--compare", nargs=2, metavar=("A", "B"),
                    help="compare two named methods (A minus B)")
    ap.add_argument("--paired", action="store_true",
                    help="both methods ran on the same seeds, in the same order")
    ap.add_argument("--metric", help="metric name, for the report header")
    ap.add_argument("--digits", type=int, default=2, help="decimals to print")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--quiet", action="store_true", help="exit status only")
    args = ap.parse_args(argv)

    if not 0 <= args.digits <= 10:
        ap.error("--digits must be between 0 and 10")

    try:
        data = load(args.path)
        lines, problems, stats = render(data, args)
    except ValueError as exc:
        sys.stderr.write("%s\n" % exc)
        return 2

    if args.json:
        payload = {"summary": stats,
                   "problems": [{"severity": s, "message": m} for s, m in problems]}
        if args.compare or len(data) == 2:
            a, b = (tuple(args.compare) if args.compare
                    else tuple(sorted(data, key=lambda k: -statistics.fmean(data[k]))))
            payload["comparison"] = dict(compare(data[a], data[b], paired=args.paired),
                                         a=a, b=b)
        print(json.dumps(payload, indent=2))
    elif not args.quiet:
        print("\n".join(lines))
        if problems:
            print("\nReporting problems:")
            for sev, msg in problems:
                print("  [%s] %s" % (sev.upper(), msg))

    return 1 if problems else 0


def _run_cli(fn, argv):
    """Shared entry-point behavior: a broken pipe (piping into `head`) and a
    Ctrl-C are normal ways to end a CLI run, not crashes."""
    try:
        return fn(argv)
    except BrokenPipeError:
        try:
            sys.stdout.close()
        except Exception:
            pass
        return 0
    except KeyboardInterrupt:
        sys.stderr.write("interrupted\n")
        return 130


if __name__ == "__main__":
    sys.exit(_run_cli(main, None))
