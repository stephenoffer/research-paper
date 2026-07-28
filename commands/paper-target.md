---
description: Choose a venue and a cycle for a paper. Fit scoring across candidates, the gap to close for each, deadline reality, and the ladder after a rejection.
argument-hint: <paper file or directory | description of the work> [rejected] [deadline: <date>]
---

# Venue targeting

Run Phases 1 and 2 of the `research-paper` skill, following
`skills/research-paper/references/targeting.md` and the profiles in
`skills/research-paper/assets/venues.json`.

The user's request: $ARGUMENTS

1. Establish what the paper actually claims and what evidence backs it. If there is
   no draft, run the framing questions from `references/ideation.md` first.
2. List the candidate venues:
   ```bash
   RP="${CLAUDE_PLUGIN_ROOT:-.}/skills/research-paper/scripts"
   python3 "$RP/check_paper.py" --list-venues
   ```
3. Score each candidate 1 to 5 on topic fit, evidence fit, novelty bar, format fit,
   and timing. Show the scores, not just the conclusion.
4. For each, write the **gap**: the one thing the paper most needs to be
   competitive there, and what that costs in time and compute.
5. Check the timing honestly: what evidence will exist on the deadline, and what a
   rejection costs in months.
6. Recommend one venue, with the single change that most improves the odds, plus a
   fallback and the first thing to fix if the primary rejects.
7. Return the venue-targeting template from `references/templates.md`.

If the user says the paper was rejected, run the resubmission ladder instead:
separate fixable from fundamental in the reviews, fix before resubmitting, and
consider whether a rolling-review venue is the better home.

Deadlines and page limits in the registry are **typical values to verify**, never
announced dates. Say so in the output and point at the venue's call for papers.
