# Worked example: critical review output

A Phase 7 report on a fictional submission, showing the level of specificity the
protocol expects. Every finding names a location, a consequence, and a fix. The
paper, its numbers, and the reviews are invented for this example.

```text
## Critical Review — "Verifier-Guided Memory for Long-Context Reasoning" (NeurIPS)

Thesis as written: Gating memory updates on a verifier keeps long-context accuracy
flat out to 128k tokens.
Thesis the evidence supports: On three of seven benchmarks, gating on a verifier
keeps accuracy flat to 128k; on the other four the gain concentrates below 64k.
Gap: the abstract generalizes across all seven.

Persona findings
- Expert: (1) The ablation removes the verifier and the extra 40M parameters
  together (Table 4), so the gain is not isolated. (2) The closest work [17] uses a
  confidence threshold that is functionally similar; the difference is stated as
  "learned rather than fixed" without a comparison. (3) Complexity analysis omits
  the verifier's cost at inference, which the efficiency claim depends on.
- Adjacent: (1) The mechanism is never stated in plain language before Eq. 3.
  (2) Figure 1 shows the architecture but not why gating helps. (3) "Memory" is
  used for three different objects (the KV cache, the retrieved set, the gated
  store).
- Skeptic: (1) Single seed for the headline number (Table 1); the 12-18 point range
  may be seed variance. (2) Benchmark selection is not stated; four of the seven
  postdate the base model's cutoff, three do not, and contamination is unaddressed.
  (3) Qualitative examples in Fig. 5 have no stated selection criterion.
- Reproducer: (1) Verifier training data is described as "internal preference
  data," which makes the main result unreproducible. (2) No prompts or decoding
  parameters. (3) Compute budget absent, so an academic lab cannot judge
  feasibility.

Red team
- Artifact hypotheses that apply: confounded ablation, variance, contamination,
  tuning asymmetry.
- Ruled out by the paper: tuning asymmetry (Appendix B documents matched search
  budgets for both methods).
- Not ruled out:
  * Confounded ablation -> run the parameter-matched variant (verifier removed,
    parameters kept). Two GPU-days.
  * Variance -> five seeds on the three headline benchmarks. Three GPU-days.
  * Contamination -> report benchmark release dates against the model cutoff, and
    an n-gram overlap check. One day, no GPUs.

Issues (ranked)
[FATAL] The abstract claims accuracy holds to 128k across benchmarks; Table 3 shows
  it holds on three of seven. (abstract; Table 3)
  Fix: scope the claim to the three, and report the crossover for the rest.
  Effort: hours. Impact: this is the difference between "overclaim" and "honest".
[MAJOR] Headline result is single-seed. (Table 1)
  Fix: five seeds, report mean and std. Effort: three GPU-days.
[MAJOR] Ablation confounds the verifier with 40M added parameters. (Table 4)
  Fix: parameter-matched control. Effort: two GPU-days.
[MAJOR] Verifier training data is not described reproducibly. (Sec. 4.2)
  Fix: describe the data, or release the verifier checkpoint. Effort: hours to days.
[MAJOR] Contamination unaddressed for three benchmarks. (Sec. 5)
  Fix: dates plus overlap check, reported in an appendix table. Effort: one day.
[MINOR] "Memory" names three objects. (throughout)
[MINOR] Figure 1 shows structure, not mechanism. (Fig. 1)
[MINOR] Efficiency claim excludes verifier inference cost. (Sec. 6)

Scores (1-5): Originality 3 · Correctness 2 · Significance 4 · Clarity 3 ·
Evidence 2 · Reproducibility 2 · Presentation 3
Overall: borderline reject as submitted; borderline accept with the seed and
ablation fixes.

Area chair view
- Likely consensus: the idea is interesting and the evaluation is thin. Expect one
  champion on significance and one reject on evidence.
- Decisive issue: the confounded ablation. If the gain survives a parameter-matched
  control, the paper's mechanism claim stands and the rest is fixable.
- What moves it up a band: five seeds plus the parameter-matched ablation, and a
  scoped abstract. Five GPU-days total.
- Champion sentence: "Gating on a verifier rather than on retrieval score keeps
  long-context accuracy flat where retrieval-augmented baselines degrade, and the
  ablation isolates the gate as the cause." The second clause is not true yet.

Accepted risks (author decisions): none recorded.
Residual concerns after the patch loop: verifier data description still depends on
what the authors can release.
Verification needed: [VERIFY: does [17] report a comparable number on the same
split? The comparison in Sec. 2 cites a value we could not confirm.]
```

Two things to notice. The champion sentence is written and then marked as not yet
true, which tells the authors exactly what to buy with their remaining GPU time.
And the review never invents a number: the one uncertain comparison is flagged for
verification rather than asserted.
