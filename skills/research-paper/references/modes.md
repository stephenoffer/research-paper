# Modes

Thirteen modes, one per thing people actually ask for. Each one says what to type,
what comes back, what it needs from you, and which phases run.

If the request does not name a mode, infer it from the table in SKILL.md and say in
one line which you picked. When two modes fit, pick the cheaper one and offer the
other: running the full pipeline on someone who asked "is my abstract okay?" wastes
their time.

Aliases are matched case-insensitively, anywhere in the arguments.

| Mode | Aliases | One line |
|---|---|---|
| `help` | modes, what can you do | List the modes and stop |
| `plan` | frame, idea, is there a paper here | Turn work into a claim worth writing |
| `target` | venue, where should I submit, deadline | Choose a venue and cycle |
| `write` | draft, write it up, first draft | Materials to a full draft |
| `revise` | improve, strengthen, fix, polish | Draft to a better draft |
| `section` | abstract, intro, related work, method, limitations | One section, rewritten |
| `figures` | figure, diagram, plot, table, Figure 1 | Design or audit the visuals |
| `references` | citations, bibliography, bib, related work coverage | Verify every citation |
| `review` | critique, red team, will this get in | Try to reject the paper |
| `audit` | is this ready, check, readiness | Verdict plus ranked fixes (default) |
| `rebuttal` | respond, author response, reviews | Reviews to a response |
| `camera-ready` | accepted, final version | Accepted to publishable |
| `resubmit` | rejected, what next | Rejection to the next submission |

---

### `help`

**Type:** `/research-paper help`

**You get:** this table, in one screen, with a one-line recommendation for what to
run next given whatever the user has. No analysis, no file reads.

**Phases:** none.

---

### `plan`

**Type:** `/research-paper "we found that X beats Y on Z, is there a paper here?" plan`

**You get:** a thesis sentence with a mechanism, a contribution type, the falsifier,
the closest prior work and the exact difference, scope in and out, the evidence plan
(the tables and figures that must exist), and the binding feasibility constraint.

**Needs:** a description of the work and what evidence exists. No draft required.

**Phases:** 0-2, 5, 7. **Reference:** [`ideation.md`](ideation.md).

**Use it when** the results exist but the story does not, or before committing
compute to a direction.

---

### `target`

**Type:** `/research-paper paper/ target` or `/paper-target "my paper does X"`

**You get:** candidate venues scored on topic fit, evidence fit, novelty bar, format
fit, and timing; the gap to close at each; a recommendation with the single change
that most improves the odds; and a fallback.

**Needs:** the thesis and a list of what evidence exists. A draft helps but is not
required.

**Phases:** 0-2. **Reference:** [`targeting.md`](targeting.md), profiles in
[`../assets/venues.json`](../assets/venues.json).

---

### `write`

**Type:** `/research-paper results/ write venue: neurips`

**You get:** a full draft: title, abstract, introduction with contributions,
related work as positioning, problem setup, method, experiments, limitations,
ethics, conclusion. Plus a Figure 1 specification and the claim-evidence matrix
behind it.

**Needs:** the results, the method description, and the baselines. Everything the
draft asserts must come from what you supplied; anything missing becomes a marked
placeholder rather than an invention.

**Phases:** 0, 3-12. **References:** [`architecture.md`](architecture.md),
[`evidence.md`](evidence.md).

---

### `revise`

**Type:** `/research-paper paper/main.tex revise venue: icml`

**You get:** the full pipeline over an existing draft: compliance, thesis alignment,
claim-evidence repair, section rewrites, figure and reference checks, critical
review with patches applied, the prose pass, and the readiness gate.

**Needs:** the draft, ideally the whole directory so the bibliography and figures
come too.

**Phases:** 0, 3-12. This is the expensive one; say so before starting if the user
asked casually.

---

### `section`

**Type:** `/research-paper paper/main.tex section abstract`

**You get:** replacement text for that section, the list of changes, and the claims
that still need evidence. Invariants are preserved: numbers, citations, notation,
and claim scope.

**Needs:** the section, plus enough of the paper to know what it must agree with.

**Phases:** 0, 4-6, 11. **References:** [`architecture.md`](architecture.md),
[`prose.md`](prose.md).

---

### `figures`

**Type:** `/paper-figures paper/figures/` or `/paper-figures "design Figure 1 for <idea>"`

**You get:** for an audit, a per-figure report on legibility at print size,
grayscale and colorblind safety, axis honesty, caption self-containment, and
consistency, ranked by what to fix. For a design request, a figure specification and
working source (TikZ or matplotlib) plus a caption draft.

**Needs:** the figure files or the data, and the target column width.

**Phases:** 0, 8, 12. **Reference:** [`diagrams.md`](diagrams.md).

---

### `references`

**Type:** `/paper-references refs.bib paper/main.tex`

**You get:** bibliography hygiene findings, the list of entries that could not be
verified, claim-support checks for citations attached to factual claims, coverage
gaps including concurrent work, and the arXiv entries to upgrade.

**Needs:** the `.bib` file, and the source if citation usage should be checked too.

**Phases:** 0, 9. **Reference:** [`citations.md`](citations.md).

---

### `review`

**Type:** `/paper-review paper/main.tex venue: neurips`

**You get:** the author self-review questions answered, four reviewer personas,
the red team against artifact hypotheses, severity-ranked issues with effort
estimates, seven-dimension scores, and the area-chair meta-review including the
champion sentence.

**Needs:** the full paper. A review of an abstract alone is worth saying no to.

**Phases:** 0, 3, 5, 9-10. **Reference:** [`critical-review.md`](critical-review.md).

**Use it when** there is still time to act on what it finds. Two weeks before the
deadline is the right moment; two days before is too late for the experiments it
will ask for.

---

### `audit` (default)

**Type:** `/research-paper paper/main.tex`

**You get:** a verdict (not ready, borderline, competitive, strong), the accept and
reject cases, fatal and major and minor issues, missing evidence, figure and
reference findings, compliance risks, and the highest-return fixes in order.

**Needs:** the paper. The venue if you have one.

**Phases:** 0, 3, 5, 8-10, 12.

**Difference from `review`:** `audit` answers "is this ready and what do I fix
first." `review` is the adversarial deep pass that tries to reject it.

---

### `rebuttal`

**Type:** `/research-paper reviews.txt rebuttal` (paste the reviews)

**You get:** the decision-critical concerns ranked, a draft response inside the
venue's length limit, the paper changes to promise, and the points deliberately not
addressed with the reason.

**Needs:** the reviews, the paper, and the venue's rebuttal rules (length, whether
new experiments are allowed).

**Phases:** 0, 5, 10-11. **Reference:** [`rebuttal.md`](rebuttal.md).

---

### `camera-ready`

**Type:** `/research-paper paper/ camera-ready`

**You get:** the de-anonymization checklist, required statements, the reviewer
promises to fulfill, reference verification and arXiv upgrades, regenerated figure
and prose checks, and the production checks (fonts, metadata, page size).

**Needs:** the accepted paper, the reviews, and what you promised in the rebuttal.

**Phases:** 0, 3, 8-9, 11-12. **Reference:** [`camera-ready.md`](camera-ready.md).

---

### `resubmit`

**Type:** `/research-paper paper/ resubmit` with the reviews

**You get:** the reviews sorted into fixable and fundamental, the fixes ranked by
what changed the decision, a venue recommendation for the next attempt, and the
objections to patch before anyone raises them again.

**Needs:** the paper and the reviews that rejected it.

**Phases:** 0, 2, 5, 10. **References:** [`targeting.md`](targeting.md),
[`lifecycle.md`](lifecycle.md).

---

## Choosing when the user did not

- A file plus no other signal → `audit`.
- Reviews pasted → `rebuttal`.
- "accepted" anywhere → `camera-ready`.
- "rejected" anywhere → `resubmit`.
- A question about where or when to submit → `target`.
- No draft, only results or an idea → `plan`.
- A named section → `section`.
- The words figure, plot, table, diagram → `figures`.
- The words citation, bibliography, references → `references`.
- Anything asking whether it will get in → `review`.

Say which mode you chose in one line before the output. If the user's request spans
two modes, do the cheaper one and name the other as the obvious next step.
