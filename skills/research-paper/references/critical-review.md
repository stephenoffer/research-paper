# Critical review (Phase 7)

The point of this phase is to reject the paper while there is still time to fix it.
Every objection found here is one a real reviewer does not get to make.

Run it in `review` mode on demand, and always before submission in `revise` mode.
It is the phase most likely to change the outcome, and the one authors most want to
skip.

## Rules for the reviewer

1. **Adversarial, not agreeable.** The default failure of an automated review is
   politeness: a list of small suggestions that lets a flawed paper feel finished.
   If the review produces no fatal or major issue, say plainly whether that is
   because the paper is strong or because the review was shallow.
2. **Specific, with a location.** "The evaluation is weak" is not a finding.
   "Table 2 compares against a 2021 baseline while the 2024 method in [17] reports
   a higher number on the same split" is.
3. **Every issue carries a fix and an effort estimate.** A criticism with no path
   forward is noise.
4. **Rank by expected score impact**, not by the order you found them.
5. **No invented evidence.** Do not claim a prior work reports a number unless you
   verified it. Flag it as `[VERIFY: does [17] report X on this split?]` instead.
6. **Attack the claim, not the author.** The review goes to the author, and
   contempt makes it easier to ignore.

## Step 0: Author self-review

Before the personas, the authors read their own paper as strangers. This catches a
different class of problem than a simulated reviewer does, because the authors know
what they meant and can see where the paper does not say it.

Self-review fails in a predictable way: you read what you intended rather than what
is on the page. Three mechanics that break that.

- **Read it in one sitting, on paper or a tablet, without a keyboard.** Not being
  able to fix things forces you to keep reading, which is how you notice that
  Section 4 answers a question Section 3 never asked.
- **Leave a gap.** A day between the last edit and the read is worth more than any
  checklist.
- **Read it as if it were a competitor's paper** that got the result you wanted
  first. The objections arrive immediately, and they are the real ones.

Then answer these, in writing, with a location for each answer:

1. What is the one claim? Where is it stated most precisely?
2. What is the single strongest piece of evidence for it? Is it in the main paper?
3. What is the weakest link in the argument? Not the weakest sentence: the weakest
   step in the chain from evidence to claim.
4. What am I hoping no reviewer looks at closely? That is the finding. Write it
   down before you rationalize it.
5. Which number in this paper would I be least comfortable defending in a talk?
6. If the main result is an artifact, what is the most likely cause?
7. Which prior work most threatens the novelty claim, and does the paper name it?
8. What did I try that did not work, and does the paper say so anywhere?
9. Would a competent person in my group reproduce the main result from this text?
10. If I had two more weeks, what would I run? Why is that not in the paper?

Question 4 is the one that matters. Every author has an answer, and the paper is
better as soon as it is written down: you either fix it, scope around it, or
disclose it in limitations, and all three beat waiting for a reviewer to find it.

**Co-author cross-read.** One author who did not write a section reads that section
cold and marks every place they had to reread. Those marks are where the reviewer
will stall, and rereads are more reliable than opinions about clarity.

Only after this does the simulated review earn its cost. A self-review that
produces no answer to question 4 was not a self-review.

## Step 1: Reviewer personas

Read the whole paper four times, once per persona. Each persona has its own
checklist and its own blind spots, which is why one hostile pass is not enough.

### The expert reviewer

Knows the subfield, has read the closest five papers, and will check your math.

- Is the contribution actually different from the closest prior work, at the
  mechanism level rather than the description level?
- Does the method section contain enough to reimplement, or does one step stay
  vague where the novelty lives?
- Are the assumptions in the theory the ones the experiments satisfy?
- Are the proofs correct, and are the constants and regimes honest?
- Does the ablation isolate the claimed mechanism, or does it change two things?
- Are the baselines the ones this subfield uses in 2026, or the ones that were
  standard three years ago?
- Is any comparison run under conditions favorable to the proposed method
  (different data, different tuning budget, different model size)?
- Does an obvious simpler baseline explain the gain?

### The adjacent reviewer

Works in ML but not this subfield. Half the reviewer pool.

- Can I state the problem after reading the abstract?
- Does the introduction convince me this matters outside the subfield?
- Is the notation defined before it is used?
- Does Figure 1 tell me what the method does?
- Do I know what is new by the end of page 2?
- Is the improvement large enough that I would care if I worked here?
- Are the terms consistent, or does the same concept get three names?

### The skeptical reviewer

Assumes the result is an artifact until convinced otherwise.

- Is the headline number cherry-picked across seeds, checkpoints, or prompts?
- Is the test set clean? Is contamination checked and reported?
- Are error bars present, and does the claimed win survive them?
- Does the abstract claim more than the results section proves?
- Is any decisive evidence hidden in the appendix?
- Are negative results and failed variants reported anywhere?
- Does "state of the art" hold on the current leaderboard, or on a stale snapshot?
- Are the qualitative examples representative, and is the selection criterion
  stated?
- Does the efficiency claim account for the cost of the extra components?

### The reproducer

Has been told to rebuild the main result for a workshop next month.

- Are the dataset versions, splits, and preprocessing specified exactly?
- Are the hyperparameters complete, including the ones not tuned?
- Is the compute budget stated, and is it feasible for an academic lab?
- For LLM work: are the prompts, decoding parameters, model versions, and
  evaluator definitions given?
- Does each table in the paper have a stated way to regenerate it?
- Would the released artifact actually run, or is it a README promise?

## Step 2: Red-team the central claim

State the strongest possible version of "this result is an artifact, not a
finding," then check whether the paper rules it out.

Standard artifact hypotheses, in rough order of how often they turn out to be true:

1. **Tuning asymmetry.** The proposed method got more search than the baseline.
2. **Compute or data asymmetry.** More tokens, more parameters, longer training, or
   a better pretrained checkpoint.
3. **Evaluation choice.** The benchmark, split, or metric was chosen after seeing
   which one favored the method.
4. **Contamination.** The test data is in the pretraining corpus, or examples leak
   through prompts.
5. **Variance.** The gap is within seed noise, and the reported run is the lucky
   one.
6. **Confounded ablation.** The component credited with the gain co-varies with
   something else (learning rate, batch size, extra parameters).
7. **Metric artifact.** The metric rewards a surface property (length, formatting,
   refusal rate) rather than the capability being claimed.
8. **Implementation bug in the baseline** that happens to hurt it.
9. **Selective reporting.** Failed datasets or settings exist and are not shown.
10. **Judge bias.** An LLM evaluator favors outputs from its own family or longer
    answers.

For each hypothesis that plausibly applies: does the paper contain evidence that
excludes it? If not, that is either an experiment to run or a scope reduction to
make. Write both options and let the author choose.

## Step 3: Severity ranking

Sort every issue into one of three tiers, and rank inside each tier by expected
score impact.

- **Fatal**: causes desk rejection or a confident reject regardless of the rest.
  Compliance violations, fabricated or unverifiable citations, a claim contradicted
  by the paper's own numbers, leakage that invalidates the main result, an
  unfixable ethics problem.
- **Major**: costs a point or more on the score, and is fixable. Missing baseline,
  missing ablation, unsupported abstract claim, no variance reporting, decisive
  result in the appendix, unclear novelty, unreadable Figure 1.
- **Minor**: costs goodwill and clarity. Notation drift, caption gaps, inconsistent
  terminology, formatting, prose problems that Phase 8 handles.

Record each as:

```text
[SEVERITY] <one-line issue> (<location>)
  Why it costs score: <the reviewer sentence you would receive>
  Fix: <specific action>
  Effort: <hours / days / needs an experiment>
  Score impact if fixed: <estimate>
```

## Step 4: Score the paper

Score each dimension 1 to 5, where 3 is the borderline a real committee argues
about. Give the evidence for each score, not just the number.

| Dimension | 1 | 3 | 5 |
|---|---|---|---|
| Originality | A known combination | A real but narrow new idea | Reframes how the problem is posed |
| Correctness | Claims contradicted by the evidence | Mostly supported, gaps in stress tests | Every claim survives its stress test |
| Significance | Interests the authors | Interests the subfield | Changes what others build or measure |
| Clarity | Requires rereading to parse | Understandable with effort | Reads once, lands |
| Evidence | One benchmark, one seed | Standard package, some gaps | Multi-angle, adversarial, honest about failure |
| Reproducibility | Not rebuildable | Rebuildable with author help | Rebuildable from the paper |
| Presentation | Figures decorate | Figures support | Figures carry the argument |

Then give the overall call in venue terms: reject, borderline reject, borderline
accept, accept, or award-consideration, with the one thing that would move it up a
band.

## Step 5: Area chair meta-review

Reviewers disagree; area chairs decide. Write the AC view.

- Where would the reviewers disagree, and who is right?
- What consensus is likely to form?
- Which single issue is decisive for this paper?
- What would move a borderline decision to accept, in the time available?
- Is there a reviewer objection that is wrong, and could a rebuttal correct it?
- Does the paper have a champion argument: one sentence a supportive reviewer could
  say in the discussion that survives challenge?

If no such sentence exists, the paper's problem is positioning, not polish.

## Step 6: Patch loop

1. Fix every fatal issue. If one cannot be fixed before the deadline, say so and
   recommend the honest options: narrow the claim, retarget the venue, or delay.
2. Fix major issues in expected-impact order.
3. For each major issue the author decides not to fix, write the decision and the
   accepted risk. An explicit accepted risk is a legitimate choice; a forgotten one
   is not.
4. Re-run the four personas on the revised text. New text creates new objections,
   especially in the sections that were rewritten most.
5. Stop at a fixed point or after three passes, whichever comes first. Report what
   remains rather than declaring the paper clean.

## Anti-patterns in the review itself

- **Sycophantic review**: a list of strengths, three cosmetic suggestions, and an
  accept. Useless to the author.
- **Generic nitpicking**: comments that would apply to any paper ("more datasets
  would strengthen the work") with no reference to this one.
- **Invented prior work**: recommending a comparison against a paper you are not
  certain exists. Flag it for verification instead.
- **Scope creep**: demanding a different paper. Review the paper that was written.
- **Style as substance**: burying a fatal evidence problem under twenty wording
  comments.
- **Unactionable verdicts**: "the contribution is incremental" with no statement of
  what would make it not incremental.

## Output template

```text
## Critical Review — <paper> (<venue>)

Thesis as written: <one sentence>
Thesis the evidence supports: <one sentence; note the gap if they differ>

Persona findings
- Expert:     <top 3 issues>
- Adjacent:   <top 3 issues>
- Skeptic:    <top 3 issues>
- Reproducer: <top 3 issues>

Red team
- Artifact hypotheses that apply: <list>
- Ruled out by the paper: <list, with location>
- Not ruled out: <list, each with the experiment or scope change that would fix it>

Issues (ranked)
[FATAL] ...
[MAJOR] ...
[MINOR] ...

Scores (1-5): Originality _ · Correctness _ · Significance _ · Clarity _ ·
Evidence _ · Reproducibility _ · Presentation _
Overall: <reject / borderline reject / borderline accept / accept>

Area chair view
- Likely consensus: ...
- Decisive issue: ...
- What moves it up a band: ...
- Champion sentence: <or "none available, and here is why">

Accepted risks (author decisions): <list, or "none recorded">
Residual concerns after the patch loop: <honest list>
Verification needed: <every [VERIFY] item>
```
