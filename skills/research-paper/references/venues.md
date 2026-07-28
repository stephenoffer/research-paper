# Venue rules and defaults

Treat everything here as a **default to verify**, never as the current rule. Venue
policies change every year: page limits move, checklists get added, LLM-disclosure
rules appear, supplementary-material policies flip. Before giving final compliance
advice for a specific submission, check the official call for papers, author guide,
reviewer guide, and template for that exact year.

When live verification is not possible, say which defaults you used and flag them
as unverified.

## What to verify, every time

1. Page limit for the main text, and what counts against it (figures, tables,
   references, checklist, impact statement, appendices).
2. Template version and whether the style file was modified.
3. Anonymity policy, including arXiv preprints, social media, and code links.
4. Required sections and statements: checklist, limitations, broader impact,
   reproducibility, ethics, conflicts, funding, LLM use.
5. Supplementary material policy, and whether reviewers are required to read it.
6. Dual-submission and concurrent-submission windows.
7. Rebuttal length, format, and whether new experiments or revisions are allowed.
8. Artifact policy: code, data, model release, licenses, anonymized hosting.
9. Camera-ready extras: additional page, de-anonymization requirements, metadata.
10. Deadlines in the venue's own timezone, including abstract-registration
    deadlines that precede the full paper deadline.

## NeurIPS-style main track

- Main text is typically 9 content pages including figures and tables. References,
  optional appendices, and the mandatory checklist sit outside that count.
- The paper checklist is part of the submission, not an afterthought. Answer it
  honestly and point each answer at a section.
- Technical appendices and code support reproducibility, but the core claims and
  their evidence belong in the main paper.
- Contribution types (general, theory, use-inspired, concept and feasibility,
  negative result) shape what reviewers expect. Write to the type you selected.
- Code and data are anonymized during review, de-anonymized on acceptance when
  appropriate.
- Prompt injection, fabricated citations, and manipulative review behavior are
  prohibited and are grounds for rejection.
- Discuss limitations and potential negative societal impact honestly. Transparency
  about a limitation should not, by itself, cost the paper.

## CVPR / ICCV / ECCV-style vision venues

- Main paper is commonly 8 pages excluding references. Figures and tables count.
- Use the official two-column style. Do not alter spacing, margins, fonts, caption
  format, or reference format.
- The submission must be self-contained. Supplementary material can help, but
  reviewers may not open it.
- Avoid external links that expand content or threaten anonymity unless the current
  rules explicitly permit them.
- Strong vision papers carry both quantitative benchmarks and qualitative visual
  evidence that shows failure modes, not only cherry-picked successes.
- Report compute, model size, training detail, datasets, licenses, and robustness
  where relevant.
- Dataset contributions need release readiness, documentation, consent, licensing,
  and an evaluation protocol, all explicit.
- Rebuttals are short and often capped at one page with strict formatting. Do not
  introduce major new contributions unless the rules allow it.

## ICML-style venues

- Main body is commonly 8 pages, followed by references and appendices in one PDF.
- Reviewers may ignore appendices, so all critical evidence goes in the main body.
- Code submission and easy reproducibility can move decisions. Anonymize code and
  repositories during review.
- Author responses should be polite, targeted, and aimed at misunderstandings and
  high-impact concerns rather than every minor suggestion.
- Camera-ready versions often allow one extra page and may require impact
  statements, conflict disclosures, and verified references.

## ICLR-style venues

- OpenReview discussion is central. Write the paper and the responses so the claims
  survive public questioning by people who are not your assigned reviewers.
- Submissions are double-blind and typically permit arXiv preprints, but
  self-citations must preserve anonymity in the submitted PDF.
- Appendices can be effectively unlimited. Reviewers are still not required to read
  them, so the main body must stand alone.
- Ethics and reproducibility statements are often recommended or required depending
  on the year and track.
- Substantial LLM contribution to ideation or writing may require disclosure.
- Revisions during discussion are allowed in some cycles. Large or poorly explained
  revisions can be ignored by reviewers and area chairs, so communicate the diff.

## ACL / EMNLP / NAACL

- Emphasize linguistic and task grounding, data-contamination checks, statistical
  testing, human-evaluation design, annotator demographics and pay, dataset
  documentation, responsible-NLP considerations, and a required limitations
  section.
- The limitations section is typically mandatory and typically outside the page
  limit. Write it as real scientific scope, not as a formality.
- Reviewer forms often ask directly about reproducibility and about whether the
  claims are supported by the experiments.

## AAAI / IJCAI

- Emphasize broad AI significance, clean problem formulation, strong baselines, and
  motivation that lands outside a narrow subfield.
- Abstract-registration deadlines usually precede the paper deadline by a week or
  more, and missing one ends the submission.

## AISTATS / COLT

- Emphasize theorem precision, explicit assumptions, proof clarity, sharpness of
  bounds, counterexamples, and the relationship to prior theory.
- Reviewers check proofs. An unproven lemma in the appendix is a rejection risk,
  not a formality.

## MLSys / OSDI / SOSP-style systems venues

- Emphasize end-to-end throughput, latency, memory, scaling behavior, hardware
  detail, implementation realism, and comparison against optimized systems rather
  than naive baselines.
- Report the full configuration: hardware, interconnect, software versions, batch
  sizes, precision, parallelism strategy, and what was tuned for whom.
- A speedup against an untuned baseline is the classic systems-paper rejection.
  Tune the baseline, or state exactly how it was configured and why that is fair.

## KDD / SIGIR / WebConf

- Emphasize real-world scale, deployment or user relevance, data quality, leakage
  controls, fairness and privacy handling, and industrial-strength baselines.
- Online A/B results strengthen the paper, and their statistical treatment is
  scrutinized: state the traffic, duration, unit of randomization, and correction
  for multiple comparisons.

## Anonymity checklist (double-blind venues)

Run this before every submission where anonymity applies.

- No author names, emails, or affiliations in the PDF body or metadata.
- No acknowledgments, funding sources, or grant numbers.
- No "our previous work [12]" phrasing. Cite your own work in third person.
- No links to personal, lab, or company repositories, project pages, or demos.
  Use an anonymized host if the venue allows one.
- No identifying dataset names, internal system names, or product names that map to
  one organization, unless the paper is about that public system and the venue
  permits it.
- No identifying strings in filenames, zip structure, PDF producer metadata, LaTeX
  comments, or figure source files.
- No identifying detail in an anonymized code repository: git history, LICENSE with
  a name, README badges, CI configuration, or absolute paths from a home directory.

`scripts/check_paper.py --venue <venue>` catches the mechanical subset of this
list. It cannot tell that "the ACME internal cluster" identifies your employer.

## LLM-use disclosure

Several venues now require disclosure when a large language model contributed
materially to ideation, experimentation, or writing. The safe default is to
disclose in the form the venue specifies, describe what the model did and what the
authors verified, and keep responsibility with the authors. Using an LLM to polish
prose is usually acceptable and often does not require disclosure; using one to
generate research ideas, code, or analysis usually does. Verify per venue, per
year. Never claim a model was not used when it was.
