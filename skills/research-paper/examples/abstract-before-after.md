# Worked example: abstract

The same contribution, written twice. Nothing about the science changed between
them, and the numbers are identical. What changed is that the second version can be
checked.

## Before

> In recent years, large language models have shown remarkable capabilities across
> a wide variety of tasks. However, long-context reasoning remains a significant
> challenge. In this paper, we propose a novel approach that leverages a
> verifier-guided memory mechanism to address this important problem. Our
> comprehensive experiments demonstrate that our method achieves state-of-the-art
> performance, significantly outperforming existing baselines. We believe our work
> opens new avenues for future research in this exciting area.

What a reviewer sees:

- **No number anywhere.** "Significantly outperforming" is unfalsifiable, and
  "state-of-the-art" with no benchmark named reads as a claim the authors could not
  substantiate.
- **No gap.** "Remains a significant challenge" does not say what existing methods
  fail at, so the contribution has nothing to be new against.
- **No mechanism.** "Verifier-guided memory" appears once and is never explained,
  so the insight is invisible.
- **No scope.** Nothing bounds the claim, which means every reviewer will find the
  setting where it fails and treat that as an overclaim.
- **Filler carrying the sentence weight**: "novel," "comprehensive," "important,"
  "remarkable," "opens new avenues."

Score in the phase gates: fails Phase 3 (no claim has a pointer to evidence) and
Phase 8 (six filler constructions in seven sentences).

## After

> Retrieval-augmented language models lose accuracy as context grows because
> retrieval recall falls faster than the model's ability to use what it retrieves.
> We introduce verifier-guided memory, which gates each memory update on a
> lightweight verifier rather than on retrieval score, so stale or contradicted
> facts are dropped before they reach the decoder. On seven long-context reasoning
> benchmarks, this improves accuracy by 12 to 18 points over retrieval-augmented
> baselines at matched inference cost, and holds within one point of its 32k-token
> accuracy out to 128k tokens. Ablations attribute the gain to the verifier gate
> rather than to the added parameters. The method assumes a verifier that is cheap
> relative to the decoder; we do not evaluate multilingual or multimodal settings.
> Code and evaluation scripts are released.

What changed:

| Element | Where it lands |
|---|---|
| Context | Sentence 1, with the mechanism of the failure, not just its existence |
| Gap | "recall falls faster than the model's ability to use what it retrieves" |
| Insight | Gating on a verifier instead of on retrieval score |
| Method | Named, and the mechanism is stated in the same sentence |
| Evidence | 7 benchmarks, 12-18 points, matched inference cost, 128k tokens |
| Scope | The verifier-cost assumption, and the two settings not evaluated |
| Artifacts | One clause, and only because the release is real |

The second version is longer. That is usually the right trade: an abstract's job is
to be checkable, and every number in it is a promise the paper has to keep.

## The trap

The rewrite is only legitimate because every number in it came from the results.
Adding "12 to 18 points" to make the first abstract sound concrete, without a table
that shows it, is fabrication. When the number does not exist yet, the honest
version is `[EXPERIMENT NEEDED: main benchmark against retrieval baselines]`, and
the audit lists it.
