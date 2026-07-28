# Artifacts, supplementary material, and reproducibility

What ships alongside the PDF. Reviewers use it to decide whether they believe the
paper, and readers use it for years afterward.

## Supplementary material

The main paper must stand alone. Reviewers at most venues are not required to open
the supplement, and many do not. So:

- **Decisive evidence goes in the main paper.** If the ablation that proves the
  mechanism is in Appendix C, the paper reads as unproven.
- **The supplement holds depth, not the argument**: full proofs, extra ablations,
  hyperparameter tables, additional qualitative examples, dataset documentation,
  prompts and evaluator definitions, failure galleries.
- **Organize it so a reviewer can navigate in one minute**: a short index at the
  top, sections mirroring the main paper's numbering, and a pointer from each main
  claim to where the detail lives.
- **Every supplementary item is referenced from the main text.** An appendix nobody
  points at is an appendix nobody reads.
- **Videos** are expected in robotics and helpful in vision and generative work.
  Keep them short, and put the failure cases in.
- **Check the anonymity of the supplement separately.** Zip filenames, code
  headers, notebook metadata, and video watermarks leak identity.

## Code release

The reviewer question is "could I run this," not "did they attach something."

- A README that states the exact commands producing each table and figure in the
  paper. This single thing separates a real artifact from a gesture.
- Pinned dependencies: a lockfile, an environment file, or a container.
- Configs and seeds for the reported runs, not just the defaults.
- Small smoke test that runs in minutes so a reviewer can confirm the code works
  before deciding whether to spend GPU hours.
- Data download or generation scripts, with the exact versions and splits.
- A license file. Code with no license is legally unusable, whatever the README
  promises.
- During review: an anonymized host the venue permits, with git history, author
  names, CI configs, and absolute home-directory paths scrubbed.

## Data release

- **Provenance**: where it came from, how it was collected, over what period.
- **License and terms of use**, including for anything scraped or derived. Derived
  datasets inherit obligations.
- **Consent and privacy**: whether subjects consented, what identifiers were
  removed, and what re-identification risk remains.
- **Splits**, released explicitly, with the generation procedure.
- **Known limitations and biases**: coverage gaps, demographic skew, label noise
  rate, annotation disagreement.
- **A datasheet** answering motivation, composition, collection, preprocessing,
  uses, distribution, and maintenance. Several venues expect one for a dataset
  contribution.
- **Maintenance plan**: who fixes errors, where issues go, how versions are marked.
- **Long-term hosting**: an archived, versioned copy with a DOI, not just a
  personal cloud drive that will move.

## Model release

- Model card: intended use, out-of-scope use, training data summary, evaluation
  results including on subgroups where relevant, and known failure modes.
- License, and whether it permits commercial use, fine-tuning, and redistribution.
- Checkpoint hashes and the code version that produced them.
- Compute and energy cost of training, which is increasingly asked for and always
  useful to a reader deciding whether to reproduce.
- Release-risk assessment for models with misuse potential, with the mitigations
  actually applied, not just considered.

## Reproducibility record

The complete list a stranger needs, checked against the paper:

- Dataset versions, download source, preprocessing code.
- Splits and how they were generated.
- Architecture, initialization, checkpoint provenance.
- Every hyperparameter, including the untuned ones.
- Seeds and what they control.
- Hardware, interconnect, precision, software versions.
- Wall-clock time and cost of the main result.
- The command that regenerates each table and figure.

Most venue checklists ask for a subset of this. Answering with a section pointer
rather than a bare "yes" is what makes the answer credible.

## Artifact evaluation tracks

Some venues run a separate artifact evaluation with its own badges and deadline,
usually after acceptance. When one exists:

- Read its criteria early. "Available," "functional," and "reproduced" are distinct
  badges with distinct requirements.
- Budget real time. Packaging for someone else's machine always takes longer than
  expected, and the deadline lands during camera-ready.
- A container is usually the difference between a functional badge and a failed
  build on an evaluator's machine.

## Checklist answers

Venue checklists are graded, and an inflated answer that the paper contradicts is
worse than an honest "no."

- Answer from the paper, not from intent.
- Point at the section, table, or appendix for every "yes."
- "No" with a one-line reason is an acceptable answer and often the honest one.
  Claiming error bars you did not compute is not.
- Re-check the checklist after the final edit pass. Section numbers move.

## Gate

Before submission:

- [ ] Main paper stands alone; no decisive evidence only in the supplement.
- [ ] Every supplementary item is referenced from the main text.
- [ ] Code or data links are live, anonymized if required, and licensed.
- [ ] The README reproduces at least the main table.
- [ ] Datasheet or model card present for a dataset or model contribution.
- [ ] Reproducibility record complete, or the gaps are named in the paper.
- [ ] Checklist answers match what the paper actually contains.
- [ ] No identity leaks in filenames, metadata, git history, or media.
