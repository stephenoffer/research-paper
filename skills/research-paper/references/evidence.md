# Claims, experiments, and evidence

Phases 3 and 5. This is where papers are won and lost: a reviewer who believes the
evidence forgives clumsy prose, and no amount of polish rescues a result they do
not trust.

## The claim-evidence matrix

Build it before writing and again after editing. One row per claim that appears in
the title, abstract, introduction, or conclusion.

| Column | What goes in it |
|---|---|
| Claim | The assertion, in the paper's own words |
| Where stated | Every location, because a claim usually appears in three places at three strengths |
| Evidence | The specific table, figure, theorem, or section that supports it |
| Missing support | What a skeptic would say is absent |
| Risk if challenged | The reviewer sentence you would receive |
| Fix | Add evidence, narrow the claim, or delete it |

Three rules for using it:

1. **A claim with an empty evidence column is a bug**, not a stylistic choice. It
   gets support, scope, or deletion.
2. **Watch for strength drift.** The abstract usually claims more than the results
   section proves. Align them to the weakest defensible version, then check that
   the weakest version is still interesting. If it is not, the paper needs more
   evidence, not better wording.
3. **Count the stress tests.** For each claim, name the experiment that could have
   falsified it. A claim no experiment could have falsified is not a finding.

## Minimum experimental package

For most empirical AI papers:

1. **Main benchmark** against strong, current baselines under matched conditions.
2. **Ablation** isolating each proposed component, one variable at a time.
3. **Sensitivity** to hyperparameters, data scale, model size, context length,
   noise, or compute budget.
4. **Efficiency**: training and inference time, memory, parameters, FLOPs, tokens,
   hardware, energy where relevant.
5. **Robustness or out-of-distribution** evaluation whenever the claim implies
   generality.
6. **Statistical reliability**: multiple seeds with variance reported, confidence
   intervals, or significance tests where appropriate.
7. **Qualitative analysis** that shows the mechanism, not only the score.
8. **Error analysis**: when and why the method fails.
9. **Reproducibility detail**: datasets, splits, preprocessing, code, seeds,
   configs, hardware, software versions, checkpoints.

Missing items are not automatically fatal. Missing items that a claim depends on
are. Map each claim to the subset it needs.

## Baseline fairness

The fastest rejection in empirical ML is "the baseline was not tuned." Protect
against it explicitly.

- Tune baselines with the same budget you gave your method, and say so with
  numbers: search space, trials, and selection criterion for both.
- Use the baseline authors' released hyperparameters when they exist, and report
  when your reproduction differs from their published number and why.
- Match data, preprocessing, model size, and compute, or declare the mismatch and
  bound its effect.
- Prefer the strongest baseline that exists, including concurrent work, even when
  it narrows your margin. A reviewer who knows the missing baseline will assume you
  omitted it deliberately.
- When a baseline cannot be run (no code, no compute, proprietary data), say
  exactly why and cite the number you compare against with its source setting.

## Statistical practice

- **Report variance.** A single-seed result is an anecdote. Report mean and
  standard deviation over seeds, and state how many seeds.
- **Say what the interval is.** Standard deviation, standard error, and a 95%
  confidence interval are three different things and readers cannot tell them
  apart from the plot.
- **Do not bold a win inside the noise.** If the difference is smaller than the
  variance, either report it as a tie or run a test.
- **Correct for multiple comparisons** when you evaluate many variants on many
  benchmarks. Twenty comparisons at p<0.05 produce one false positive by
  construction.
- **Separate tuning from testing.** Hyperparameters chosen on the test set are
  leakage, whatever the improvement looks like.
- **Match the test to the data.** Paired tests for paired runs, bootstrap for
  metrics without a clean parametric form, non-parametric tests for small or
  skewed samples.
- **Report the negative results you found.** Selective reporting is the most
  common invisible flaw, and the honest version reads as confidence.

Turn the rule into numbers with the bundled helper, which takes per-seed values as
JSON or CSV and returns mean, spread, a bootstrap confidence interval, and whether a
claimed gap survives resampling:

```bash
python3 "$RP/stats_summary.py" results.json --compare ours baseline
python3 "$RP/stats_summary.py" results.json --paired --json    # same seeds both sides
```

It exits non-zero on a reporting problem: a single-seed headline, two seeds, or a
difference whose interval includes zero. It deliberately does not print a p-value
you can quote without thinking, and it says plainly that an interval bounds sampling
noise, not fairness or generality.

## Leakage and contamination checks

State explicitly which of these you controlled:

- Train/test overlap at the example level and at the near-duplicate level.
- Pretraining-corpus contamination for benchmarks that predate the model, with the
  benchmark release date and the model cutoff.
- Label leakage through features, metadata, file ordering, or timestamps.
- Selection of the evaluation subset after seeing results.
- Prompt or few-shot examples drawn from the test set.
- Evaluator contamination when an LLM judges outputs from a related model family.

For LLM papers, contamination is now a default reviewer question. Answer it in the
paper before it is asked.

## Human evaluation

If the paper uses human judgment:

- Number of annotators, their recruitment, expertise, and compensation.
- Instructions given, verbatim, in the appendix.
- Inter-annotator agreement with the statistic named.
- How disagreements were resolved.
- Whether annotators knew which system produced which output.
- IRB or ethics review status.

An unblinded human evaluation by the authors is not a result. Say who judged and
under what blinding.

## LLM-as-judge

If a model scores the outputs:

- Name the judge model and version, the prompt, the temperature, and the scoring
  rubric.
- Report agreement with human judgment on a sample.
- Check position bias, length bias, and self-preference (a judge favoring its own
  family).
- Report the variance across judge runs, since the judge is stochastic too.

## Experiment plan template

Use this when the paper needs an experiment it does not have.

```text
Claim to support:
Research question:
Experiment:
Datasets / splits:
Baselines (and how each is tuned):
Metrics (and direction):
Controls (what is held fixed):
Seeds / repetitions:
Compute budget and hardware:
Expected table or figure:
Possible negative outcome:
How a negative outcome would be interpreted and reported:
```

Filling in the last two lines before running the experiment is what separates a
test from a search for a favorable number.

## Reproducibility record

Everything a competent stranger needs to rebuild the main result:

- Exact dataset versions, download source, and preprocessing code.
- Splits, including how they were generated and whether they are released.
- Model architecture, initialization, and checkpoint provenance.
- Full hyperparameters, including the ones you did not tune.
- Random seeds and what they control.
- Hardware, interconnect, precision, and software versions.
- Wall-clock time and cost for the main result, so a reader can judge feasibility.
- The command that produces each table and figure in the paper.

The last item is the one that converts a reproducibility section into an actual
reproduction.
