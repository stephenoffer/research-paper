# Research framing and novelty

The phase before writing. Most rejected papers were decided here: the work is
fine, the framing never found the claim that would make a reviewer care.

Use this when the user has an idea, a half-finished project, results looking for a
story, or a draft whose contribution nobody can name.

## Find the claim

Write the paper's single sentence first, in this shape:

> **We show that [specific thing] because [mechanism], which means [consequence for
> what people build, measure, or believe].**

Then test it.

- **Would anyone bet against it?** A claim nobody would dispute is a tutorial, not
  a paper. A claim nobody would believe needs stronger evidence than you have.
- **Does the mechanism appear?** "Our method works better" has no mechanism. "Gating
  on a verifier rather than on retrieval score drops stale facts before decoding"
  does, and the mechanism is what makes the result transferable.
- **Is the consequence real?** Name who changes what. If nobody changes anything,
  the paper is a measurement, which is fine, but it must then be a measurement
  nobody had.
- **Can you falsify it?** Name the experiment whose failure would refute the claim.
  If none exists, the claim is not empirical yet.

If the sentence needs an "and" holding two claims together, pick one. Papers with
two contributions get read as papers with none.

## Contribution types

Reviewers judge against the type, so choose it explicitly and write to it.

| Type | What must be strong | What reviewers forgive |
|---|---|---|
| New method | Baselines, ablations, matched-budget comparison | Limited theory |
| Theory | Assumptions, proof correctness, relation to known bounds | Small experiments |
| Empirical analysis | Experimental design, controls, statistical care | No new method |
| Dataset or benchmark | Documentation, licensing, collection process, baselines, an evaluation protocol | Modest technical novelty |
| System | End-to-end numbers, tuned comparisons, implementation realism | Conceptual simplicity |
| Negative result | Rigor, coverage of the space, ruling out the obvious explanations | The absence of a win |
| Replication | Fidelity to the original, honest deltas | Zero novelty |
| Position | Argument structure, engagement with the strongest counterargument | No experiments |

The common failure: doing empirical-analysis work and writing it as a new-method
paper, which invites the "incremental method" review. Write what you actually did.

## Prior-art sweep

Do this **before** the experiments if possible, and certainly before the writing.
The goal is not a citation list; it is knowing whether the claim is already known.

1. **Search by phenomenon, method, and task, separately.** The same idea carries
   different names across subfields, and keyword search finds only one of them.
2. **Two-hop citation graph.** Take the three closest papers; read what they cite in
   this area and what has cited them since. Most missed prior work is one of those
   two hops away.
3. **Check the last two years of the venue you are targeting.** Reviewers come from
   there.
4. **Search for the negative version of your claim.** Someone may have already
   reported that this does not work, in a setting you should distinguish.
5. **Look for the survey.** If one exists, its taxonomy tells you where a reviewer
   will place your paper, which is where your positioning has to work.

Then write, for each of the closest works, one line: *what they assume, what they
achieve, and what they leave open that this paper closes.* If you cannot write that
line for the closest paper, the positioning is not ready.

**If the idea already exists**, the honest options are: find the sharper version
that remains open, reframe as the analysis or replication nobody did, or drop it.
Publishing a rediscovery costs more than abandoning one.

## Scope

Papers fail from being too big far more often than too small.

- **One claim, evaluated thoroughly**, beats three claims evaluated once each.
- **Cut the second contribution** into future work or a second paper. Say so.
- **Pick the smallest setting that still demonstrates the mechanism.** A result on
  three well-chosen benchmarks with ablations, seeds, and failure analysis is
  stronger than seven benchmarks with one seed and no analysis.
- **Match ambition to compute.** A claim that needs 70B-scale evidence and a budget
  for 7B is a claim you must narrow before you run anything.

## Plan the evidence before running it

For the central claim, write the table you intend to produce, empty, plus the
ablation that isolates the mechanism, and the stress test that could break it. Then
ask what you will write **if the result is negative**. Deciding that in advance is
the difference between an experiment and a search for a favorable number.

Fill in the experiment plan template from [`templates.md`](templates.md) for each
one, and keep the "possible negative outcome" line filled.

## Feasibility check

Before committing to the deadline:

- Compute needed, against compute available, with a factor of two for reruns.
- Data access, licensing, and any consent or IRB path, with lead time.
- Baselines that must be reproduced, and whether their code runs.
- Human evaluation, if any, and how long recruiting takes.
- Who is doing what, and whether the timeline in [`lifecycle.md`](lifecycle.md)
  survives contact with it.

If the honest answer is that the evidence will not exist by the deadline, say so at
this phase. Retargeting a cycle is cheap here and expensive three weeks out.

## Output

```text
Thesis: <one sentence, with mechanism and consequence>
Contribution type: <from the table>
Falsifier: <the experiment that could refute it>
Closest work:
  - <work>: assumes X, achieves Y, leaves Z open -> we close Z by <difference>
Novelty risk: <what a reviewer might say is already known, and the answer>
Scope: <in / out, explicitly>
Evidence plan: <the tables and figures that must exist, and what each proves>
Feasibility: <compute, data, people, time; the binding constraint>
Recommended venue: <from targeting.md, with the gap to close>
```
