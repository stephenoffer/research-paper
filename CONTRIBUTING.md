# Contributing

## What belongs where

| Change | Goes in |
|---|---|
| A new phase, gate, or mode | `skills/research-paper/SKILL.md` |
| Detail a phase needs but the skill file should not carry | `skills/research-paper/references/` |
| A venue rule | `references/venues.md`, marked as a default to verify |
| A new mechanical check | `scripts/check_paper.py` or `scripts/check_figures.py`, plus a test |
| Prose guidance that applies to any writing | Upstream in [human-voice](https://github.com/stephenoffer/human-voice), then re-vendor |
| Prose guidance specific to papers | `references/prose.md` |

Never edit `skills/human-voice/` directly. It is vendored; see
[`skills/human-voice/VENDORED.md`](skills/human-voice/VENDORED.md). Run
`make sync-human-voice` to pull a newer upstream version, then update the commit
and date in that file.

## Keeping the skill file navigable

`SKILL.md` is the pipeline: phases, gates, and the rules that apply everywhere.
When a section grows past what a reader needs while executing the phase, move the
detail to `references/` and leave a pointer. A skill file that has to be skimmed is
a skill file that gets skipped.

## Adding a check

A check earns its place if it is deterministic, has a low false-positive rate, and
catches something that costs a paper score. Each one needs:

1. A severity that means what it says. `fatal` is desk-rejection class. Do not
   inflate.
2. A fix line that tells the author what to do, not just what is wrong.
3. A test in `tests/test_checks.py`, both a positive and a negative case.
4. An honest limitation, stated in the docstring or the reference file, if the
   check can only see part of the problem.

Run before opening a pull request:

```bash
make all          # test suite plus the checkers against the fixtures
```

The test suite uses the standard library only, and CI runs it on Python 3.9
through 3.13. Keep it that way: a paper deadline is the wrong time to debug a
dependency.

## Writing style

The repository ships a prose linter and should survive it:

```bash
make lint-prose
```

Score is a floor, not a verdict. The rules that matter most here: say what a thing
does before saying it is important, keep claims scoped to what the tool actually
verifies, and never write a sentence that would make the skill sound better than it
performs. This project's whole premise is that overclaiming is a defect.

## Reporting a bad check

Open an issue with the input that produced it, the finding you got, and what the
right answer would have been. False positives matter more than misses here: a
checker that cries wolf gets turned off, and then it catches nothing.
