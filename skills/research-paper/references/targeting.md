# Venue targeting

Picking the venue is a strategic decision that changes the paper: what evidence is
expected, how long it can be, whether reviewers will read the appendix, how the
rebuttal works, and how much time a rejection costs.

Machine-readable venue profiles live in
[`../assets/venues.json`](../assets/venues.json), and the per-venue rules and
gotchas are in [`venues.md`](venues.md). Everything in both is a default to verify.

```bash
python3 skills/research-paper/scripts/check_paper.py --list-venues
python3 skills/research-paper/scripts/check_paper.py paper/main.tex --venue mlsys
```

The second command prints the venue's page limit, format, anonymity policy, and its
required statements as reminders, then runs the compliance checks against them.

## Fit scoring

Score the paper against each candidate on five axes, 1 to 5. Do it honestly; the
point is to find where the paper is strongest, not to justify the venue you already
chose.

| Axis | Question |
|---|---|
| **Topic fit** | Does this venue publish this kind of contribution, in this subfield? |
| **Evidence fit** | Does the paper carry the evidence this venue's reviewers demand? |
| **Novelty bar** | Is the contribution large enough for this venue's typical bar? |
| **Format fit** | Does the argument fit the page limit, or does it need the appendix reviewers will skip? |
| **Timing** | Is the next deadline reachable with the evidence that will exist by then? |

Then write the gap: for each venue, the single thing the paper most needs to be
competitive there, and what it costs.

## Matching contribution to venue

- **Method with strong benchmarks, broad ML audience** → NeurIPS, ICML, ICLR.
- **Vision, with qualitative evidence and standard benchmarks** → CVPR, ICCV, ECCV.
  These want visual failure analysis, and they want the paper self-contained.
- **Language, human evaluation, dataset work** → ACL, EMNLP, NAACL. A mandatory
  limitations section and annotator documentation are load-bearing here.
- **Systems: throughput, memory, scaling, serving** → MLSys, and the OS and systems
  venues. Untuned baselines are fatal.
- **Theory with proofs** → COLT, AISTATS, UAI, or the theory track of a large venue.
- **Deployment scale, real users, industrial data** → KDD, SIGIR, TheWebConf, and
  the applied tracks, which value an A/B result more than a novel loss function.
- **Robotics with real-hardware evidence** → CoRL, and bring the video.
- **Solid work that is not exciting, negative results, replication, or work that
  needs length** → TMLR, which explicitly does not judge novelty, or JMLR for depth.
  This is a real option, not a consolation prize, and it is often the correct first
  choice for a careful empirical study.

## The timing decision

Deadlines drive more venue choices than fit does, which is how papers get submitted
half-finished. Three questions before committing to a cycle:

1. **What evidence will exist on the deadline?** Not what you hope to run: what
   will be finished, with seeds, if two experiments fail.
2. **What does a rejection cost?** Notification-to-next-deadline is usually three to
   six months. A paper submitted a cycle early with thin evidence often loses more
   time than one held back six weeks.
3. **Is there a rolling option?** TMLR and journals do not have this problem, and
   ARR-based venues decouple review from the venue decision.

The general rule: submit when the evidence is ready, not when the calendar says.
The exception is when a concurrent group is visibly working on the same question,
where being second costs more than being thin.

## Preprints and anonymity

Posting to arXiv before or during review interacts with the venue's anonymity
policy, and the policies differ. ACL-family venues have an anonymity period that
restricts posting. Vision venues have used policy windows. NeurIPS, ICML, and ICLR
have generally allowed preprints while requiring the submitted PDF to stay
anonymous. Verify the current rule before posting, because a violation here is a
desk-reject that no amount of paper quality repairs.

## Subject areas, keywords, and reviewer matching

An underrated lever. Most venues assign reviewers by a mix of bidding and automated
matching against your primary area and keywords.

- **Choose the primary area where your evidence is strongest**, not the one that
  sounds most impressive. A systems-flavored paper filed under theory gets theory
  reviewers who will ask for proofs you do not have.
- **Keywords should match how your likely reviewers describe their own work.**
- **Declare conflicts accurately and completely.** Missing conflicts can invalidate
  a review round.
- **Write the abstract so a bidder can tell what it is from the first sentence.**
  Bidding happens fast, on abstracts alone.

## After a rejection

The ladder, in order of what usually works:

1. **Read the reviews twice, then wait a day.** The first read is defensive.
2. **Separate the fixable from the fundamental.** Missing baselines and unclear
   framing are fixable. "The result does not hold" is not, and no venue change
   fixes it.
3. **Fix before resubmitting.** Resubmitting unchanged to the next venue wastes a
   cycle, and reviewer pools overlap more than authors expect.
4. **Consider the sideways move.** Work that was told it is "not novel enough" at a
   selective conference is often exactly what TMLR or a journal wants, and it is
   published rather than pending.
5. **Keep a changes-since-last-submission note** for your own record. Some venues
   ask for it, and it makes the next round of revision faster.
6. **Reuse the reviews.** They are the cheapest critical review you will ever get.
   Feed them into Phase 9 as known objections and patch the paper before anyone
   else raises them.

## Output

Use the venue-targeting template in [`templates.md`](templates.md): a ranked list
with fit rationale, the gap to close for each, the effort that costs, a
recommendation, and a fallback with the first thing to fix if the primary rejects.
