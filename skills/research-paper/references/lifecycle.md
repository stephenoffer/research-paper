# Paper lifecycle

The parts of writing a paper that are not writing: scheduling, collaboration,
version control, submission mechanics, and what happens after the decision.

## Timeline

Counted back from the paper deadline. Compress it if you must, but know what you
are trading.

| When | What |
|---|---|
| **T-8 weeks** | Thesis fixed ([`ideation.md`](ideation.md)). Prior-art sweep done. Venue chosen. Experiment plan written, including the falsifier. |
| **T-6 weeks** | Main experiments running. Baselines reproduced and tuned. Outline written with the claim-evidence matrix filled in as far as the evidence allows. |
| **T-4 weeks** | Main results in. Ablations running. Figure 1 drafted, because if you cannot draw the contribution the thesis is still soft. First full draft of method and experiments. |
| **T-3 weeks** | Full draft, every section, no placeholders in the argument. Seeds and variance runs launched. Related work written as positioning. |
| **T-2 weeks** | Critical review pass ([`critical-review.md`](critical-review.md)). Fix fatal and major issues. Run any experiment the red team demanded. |
| **T-1 week** | Figures finalized at print size. Reference check. Prose pass. Checklist answered. Supplementary assembled. |
| **T-3 days** | Compliance run, full read on paper, co-author sign-off. Nothing new starts. |
| **T-24 hours** | Submit. Servers fall over at the deadline, and every venue's log shows it. |

The two schedule failures that cost papers: starting the writing after the
experiments finish, and leaving the critical review until there is no time to act
on it. Draft while the runs are going, and review while you can still run something.

## Authorship and roles

Settle this early, in writing, before anyone is tired.

- **Author order and criteria** agreed at the start, revisited only if
  contributions change materially. Silence now becomes a dispute at T-2 days.
- **Corresponding author** named, with the email that will still work in two years.
- **Who owns what**: experiments, figures, related work, the bibliography, the
  checklist, the artifact. Unowned tasks are the ones that get skipped.
- **Contribution statement** if the venue asks for one, written honestly.
- **Conflicts of interest** collected from every author for the submission form.
  Missing conflicts can invalidate a review round.
- **Sign-off**: every author reads the final PDF before submission. Every author is
  responsible for every claim in it.

## Version control for the paper

- The paper lives in git, next to the code that produces its numbers.
- One sentence per line, or at least one clause per line, so diffs are readable and
  merges do not fight.
- Figures regenerate from committed scripts. A figure whose source is lost cannot
  be updated during the rebuttal, which is exactly when you will need to.
- Tag the submitted version. When reviewers ask what changed, you need the diff.
- Keep results in a file the paper reads or a table the script generates, so a
  rerun cannot leave a stale number in the text.
- Branch per major revision; never rewrite the submitted tag.

## Submission mechanics

The failure modes here are mundane and fatal.

- **Abstract-registration deadlines** often precede the paper deadline by a week or
  more. Missing one ends the submission regardless of the paper.
- **Register the abstract early**, even with a rough version; most venues let you
  edit it later.
- **Upload a compilable, final-format PDF hours before the deadline**, then replace
  it if you improve something. A late upload against an overloaded server is the
  most common self-inflicted rejection.
- **Fill the forms carefully**: title and abstract matching the PDF exactly,
  primary area, keywords, conflicts, dual-submission declarations, funding.
- **Check the rendered PDF the site produces**, not just your local build. Font
  embedding and page count problems appear there.
- **Keep the submission ID, the PDF, and the supplementary bundle** archived.

## After submission

- **Do not touch the paper for a week.** Then write the changes you already know it
  needs while they are fresh.
- **Prepare rebuttal material in advance.** The experiments the critical review
  said were missing are the ones reviewers will ask for. Run them during the review
  period, not during the rebuttal window.
- **Post to arXiv only if the venue's anonymity policy allows it**, and time it
  deliberately. ACL-family venues have an anonymity period that forbids it; vision
  venues have used policy windows; NeurIPS, ICML, and ICLR have generally allowed
  it. Verify before posting: this is a desk-reject that no paper quality repairs.

### arXiv mechanics

- **Primary category decides your readership.** cs.LG, cs.CL, cs.CV, cs.AI, stat.ML
  reach different people; cross-list rather than guessing.
- **Choose the license deliberately.** The default arXiv license is not CC-BY, and
  some funders and venues require one. It cannot be downgraded later.
- **The abstract field is plain text.** Strip LaTeX macros, and check how the math
  renders in the listing.
- **v1 is permanent.** Every version stays public, so post the version you would
  want a reviewer to find, and update to the camera-ready as v2 with a one-line
  comment saying what changed.
- **Add the venue to the comments field** once accepted, so the listing does not
  read as an unreviewed preprint forever.
- **Timing.** Posting before review buys priority against concurrent work and costs
  the reviewers' first impression forming from an unpolished draft.

## After the decision

**Accepted**: run the camera-ready workflow ([`camera-ready.md`](camera-ready.md)).
Then the parts people forget: post the final version, release the artifact
properly, update the arXiv version to match, and prepare the talk or poster.
A poster is not the paper shrunk; it is one figure, one claim, and a reason to
stop walking.

**Rejected**: the ladder in [`targeting.md`](targeting.md). Read the reviews twice,
separate fixable from fundamental, fix before resubmitting, and consider whether a
rolling-review venue is the better home. The reviews are free critical review;
feed them back into the pipeline as known objections.

**Withdrawn or held**: write down why, and what would change the decision. Papers
that sit for a year usually sit because nobody wrote that down.
