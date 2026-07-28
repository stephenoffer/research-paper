# Paper architecture

Section-by-section craft for Phase 4. Every rule here exists because reviewers
complain about its violation.

## Title

Specific, searchable, aligned with what the paper proves. It should name the
central object or insight without hype.

Patterns that work:

- `MethodName: Short Functional Description`
- `Understanding [Phenomenon] in [Setting]`
- `[Key Mechanism] Enables [Capability]`
- `[Task or Benchmark]: [What It Measures]`

Patterns that hurt:

- Empty grandeur ("A New Paradigm for AI").
- Unqualified state-of-the-art claims.
- Acronyms that do not aid memory or that collide with an existing method.
- A title broader than the evidence. If the paper evaluates on one modality, the
  title should not promise all of them.

## Abstract

One paragraph unless the venue permits otherwise. Seven elements, in roughly this
order:

1. **Context**: the problem and why it matters.
2. **Gap**: what existing methods or existing understanding fail to do.
3. **Insight**: the idea in one crisp sentence.
4. **Method**: what is introduced.
5. **Evidence**: exact datasets, metrics, theorem type, or measured result.
6. **Scope**: where it applies and where it does not.
7. **Artifacts**: code, data, or model release, only if real or genuinely planned
   and permitted by the venue.

Cut: unsupported adjectives, vague impact, unexplained acronyms, and citations
unless the venue's style permits them. A number in the abstract is worth a
paragraph of adjectives.

## Introduction

Five moves, in order.

1. **Stakes**: why the problem matters now.
2. **Tension**: why the obvious or existing solutions are insufficient.
3. **Insight**: the paper's central technical idea.
4. **Execution**: what method, analysis, dataset, or system realizes it.
5. **Evidence and contributions**: what was proven, measured, released, or found.

By the end of page 1 the reader should be able to answer: What is the problem? Why
does it matter? Why is it hard? What is the key insight? What exactly is new? What
evidence supports it? What should I remember?

**Contributions.** Concrete, parallel, and pointed at something.

- Weak: "We conduct extensive experiments showing effectiveness."
- Strong: "We evaluate on 7 long-context reasoning benchmarks and show a 12-18%
  absolute gain over retrieval-augmented baselines at matched inference cost;
  ablations isolate the gain to the verifier-guided memory update (Sec. 5.2,
  Table 3)."

Each bullet names what is new, what it is measured against, and where in the paper
to check.

## Related work

Positioning, not bibliography. Organize by conceptual family, not by year.

For each family:

- State the shared assumption or mechanism.
- Say what it solves.
- Say what remains unsolved for this paper's setting.
- Name the closest two to four works and the exact technical difference.

Add a comparison table when a reader could confuse the contribution with prior
work. Columns should be real technical distinctions (supervision required, memory
cost, whether it needs paired data), not marketing checkmarks that all point at
your method.

Three failure modes: burying a critical citation deep in the paper, dismissing
prior work unfairly (reviewers are often the authors of it), and padding with
irrelevant citations to look thorough.

## Preliminaries and problem setup

Define every object before using it: inputs, outputs, labels, state and action
spaces, distributions, objectives, losses, constraints, metrics, and assumptions.
State the training, validation, and test protocol. Say what information is
available at training time and at test time, and name every oracle, supervision
signal, simulator, reward, pretraining corpus, or external tool the method uses.

A precise setup prevents both reviewer confusion and the accusation of an unfair
comparison. Most "this comparison is unfair" reviews trace back to a setup section
that never said what each method was allowed to see.

## Method

Make both the implementation and the conceptual novelty clear.

- Plain-language overview before the equations. One paragraph the reader can hold.
- Formal definitions and consistent notation.
- Algorithm box or pipeline figure when the method has multiple steps.
- Training objective, inference procedure, computational complexity, memory cost.
- Design choices, and why the alternatives were rejected.
- Which components are new and which are borrowed, said plainly.
- Compatibility with existing models, datasets, or pipelines.

For LLM, generative, or agentic methods, specify prompts, tools, decoding
parameters, sampling, verifiers, memory, retries, temperature, stop criteria, and
contamination controls. Withholding a prompt or an evaluator definition reads as
hiding the result. If safety or licensing forces you to withhold something, say
which and why.

## Theory

- State assumptions before the theorem, not inside the proof.
- Define constants, regimes, probability statements, and asymptotics.
- Give the intuition next to each major result.
- Number and cross-reference every theorem, lemma, proposition, equation, and
  algorithm.
- Put proof sketches in the main paper when the full proof is long; put the
  complete proof in the appendix; keep the key idea in the body.
- Relate the result to known upper and lower bounds or impossibility results.
- Include a counterexample when a claim hinges on a subtle assumption.

Never state a theorem whose assumptions make the empirical claim irrelevant without
explaining the bridge. Reviewers call this "theory theater," and it is worse for
the paper than having no theorem.

## Experiments

See [`evidence.md`](evidence.md) for the full experimental package, statistical
practice, and leakage controls. Structurally: open with the research questions,
answer them in order, and make each subsection's first sentence state the finding
rather than the setup.

## Limitations

Specific, not generic. Name where the method may fail, which assumptions may not
hold in practice, and what data, compute, domain, language, demographic, or
hardware constraints bound the result. Include known negative results and
non-improvements. Note risks of misuse or misinterpretation. Say what future work
should test.

A good limitations section increases trust. It should not introduce a flaw that
contradicts the paper's main claim. If it would, the claim is wrong, so fix the
claim.

## Ethics, impact, and safety

Discuss real risks, not boilerplate:

- Human subjects, consent, IRB, user data, privacy, minors, vulnerable groups.
- Bias, fairness, representativeness, accessibility, language and geographic
  coverage.
- Dataset and model licenses, copyright, terms of use, deprecated or retracted
  datasets.
- Security, dual use, misuse, deception, surveillance, and weaponization concerns.
- Environmental cost: compute, energy, and the efficiency tradeoff you chose.
- Release risk and the mitigations you applied.

If no substantial risk applies, say why in two concrete sentences rather than
filling the section with generic text.

## Conclusion

State what was shown, at the scope it was shown, and what it changes. No new
claims, no summary of the whole paper, no "in conclusion" recap of what the reader
just read. End on the last real point. One sentence of genuine future direction is
fine; three paragraphs of it is padding.

## Common structural failures and their fixes

| Failure | Fix |
|---|---|
| Novelty unclear | Closest-work paragraph, technical comparison table, one-sentence differentiator |
| Reads as incremental | Reframe around the insight, failure mode, or mechanism instead of the engineering combination |
| Weak baselines | Add the strongest available, or state why unavailable and compare under matched budget |
| Unsupported SOTA claim | Replace with a scoped claim naming the exact setting |
| No ablation | Add component ablations, or drop the causal language |
| Too many claims | Demote the secondary ones to observations |
| Evidence only in the appendix | Move the decisive result into the main paper |
| Bibliography-style related work | Reorganize by technical family, name the closest works |
| Vague method | Add algorithm box, dimensions, objective, inference procedure |
| Irreproducible experiments | Add configs, seeds, hardware, splits, preprocessing |
| Hidden limitation | Disclose it and narrow the claim |
| Contribution not findable | Contribution list at the end of the introduction, plus Figure 1 |
| Paper too dense | Replace prose with a schematic, a table, or claim-evidence framing |
| Vision paper with no visual proof | Add qualitative successes and failures with a stated selection criterion |
| Theory with no intuition | Add a proof sketch and a toy example |
| LLM paper with contamination risk | Document filtering, benchmark dates, leakage checks, prompts, evaluators |
