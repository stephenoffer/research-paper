# Rebuttal and author response

A rebuttal is not a second paper. Its job is to change reviewer belief on the
issues that decide the outcome, inside a strict length limit, in a few days.

## Procedure

1. **Read every review twice before writing anything.** The first read triggers
   defensiveness; the second finds what is actually being said.
2. **Cluster comments into themes** across reviewers: correctness, novelty,
   baselines, clarity, missing experiment, limitation, citation, ethics,
   reproducibility. Two reviewers raising the same concern in different words is
   one theme, and it is probably the decisive one.
3. **Rank by decision impact, not by reviewer score.** A borderline reviewer with a
   fixable objection is worth more space than a confident reject with a
   philosophical disagreement.
4. **Decide what you can actually deliver** in the rebuttal window: a small
   experiment, a corrected table, a clarification, a scope narrowing. Promise
   nothing you cannot show.
5. **Answer with evidence.** Point at a table, a number, a section, or a new result
   run for the rebuttal. Assertion does not move a reviewer.
6. **Concede what is true.** A conceded limitation with a narrowed claim reads as
   scientific maturity and often recovers more score than a defense would.
7. **Correct misunderstandings politely and precisely.** Say what the paper does,
   point at where it says so, and note the clarification you will add. Never say
   the reviewer failed to read it.
8. **Respect the rules**: length limit, formatting, whether new experiments are
   allowed, whether revisions are permitted, whether external links are banned,
   and anonymity.

## Structure that works

Open with a two-sentence summary of what changed, so a reviewer skimming sees the
substance immediately. Then take the themes in impact order, one short block each,
labeled so a reviewer can find their concern. Close with the concrete list of paper
changes.

```text
We ran the requested [experiment] (new Table R1) and it supports the main claim at
[number]. We also narrow the generality claim in the abstract to the three domains
we evaluate.

R1, R3 — Missing baseline [X].
  We ran [X] under matched compute (same tuning budget, same data). Result: ...
  This is now Table 2, row 4.

R2 — Novelty relative to [Y].
  [Y] assumes [assumption]; our setting removes it, which is what makes [mechanism]
  necessary. We will add this contrast to Sec. 2 and to the comparison table.

R3 — Statistical reliability.
  We agree. All main results now report mean ± std over 5 seeds (Table 1).

Paper changes we commit to:
  1. Table 2 gains baseline [X].
  2. Abstract claim narrowed to the evaluated domains.
  3. Sec. 2 gains the [Y] contrast paragraph.
```

## Phrasing that works

- "We thank R2 for identifying this ambiguity. The intended setting is [X]; we
  will clarify this in Sec. 3."
- "This concern is addressed by Table 2: under matched compute, [method] improves
  [metric] from A to B."
- "We agree this is a limitation. Our claim is narrower than it reads, and we will
  revise the abstract and conclusion accordingly."
- "The comparison to [work] is important. The key difference is [mechanism]; we
  will add it to Related Work."
- "We ran this experiment during the response period. Result: [number]. It will be
  added as Table 5."

## Phrasing that backfires

- "The reviewer misunderstood our method." (Say what the paper says instead.)
- "Due to space constraints, we could not..." without saying what will change.
- "As is standard in the literature..." as a substitute for a citation.
- New grand claims introduced in the response.
- Promises you cannot verify by camera-ready.
- Sycophancy past one thanking clause. Reviewers read dozens of responses.
- Answering every minor comment at equal length, which buries the decisive answer.
- Anything that identifies the authors, when anonymity still applies.

## When a concern is fatal

If a reviewer has found a real problem that invalidates the main claim, the honest
options are: narrow the claim to what survives and show that the narrowed version
is still a contribution, or withdraw and fix it properly. Arguing around a genuine
flaw wastes the rebuttal and damages credibility with the area chair, who reads
every response.

## Journal and rolling-review revisions

TMLR, JMLR, and journals work differently from a conference rebuttal, and the
differences matter.

- **You get more than one round.** Answer completely rather than triaging to fit a
  length limit, and expect the reviewers to check whether you did what you said.
- **Write a point-by-point response letter.** Quote each comment, then answer it,
  then say exactly what changed in the paper and where ("Sec. 4.2, second
  paragraph"). Reviewers should never have to hunt for the change.
- **Ship a marked-up revision** alongside the clean one when the venue allows it,
  with the changes visibly highlighted.
- **Disagreement is allowed** if it is argued. In a conference rebuttal you rarely
  have space to push back; in a revision you do, and a well-argued refusal to make a
  change is normal.
- **Novelty is not the bar at TMLR.** The criteria are that the claims are supported
  and the paper is clear, so an objection framed as "not exciting enough" is out of
  scope and can be answered by pointing at the venue's own criteria, politely.
- **Track every promise.** A revision cycle spanning months loses commitments unless
  they are in a list you check before resubmitting.

## After the rebuttal

For OpenReview venues, the discussion continues. Keep answering, keep it short, and
update the paper if the venue allows revisions, saying clearly what changed. A
reviewer who sees their concern addressed in the PDF raises their score more often
than one who only reads a promise.
