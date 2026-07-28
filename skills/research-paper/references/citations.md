# Reference and citation integrity

A fabricated citation ends a paper's credibility in one sentence, and most venues
treat it as misconduct rather than sloppiness. Reviewers check. Area chairs check
the ones reviewers flag. This phase makes the bibliography survive that.

Three separate questions, and the tooling only answers the first.

1. **Does the entry exist and is the metadata right?** Mechanical, mostly.
2. **Does the cited work support the claim it is attached to?** Judgment, requires
   reading the cited paper.
3. **Is the coverage right?** Are the closest works cited, and is anything cited
   that should not be?

## Step 1: Bibliography hygiene

```bash
python3 skills/research-paper/scripts/check_references.py refs.bib paper/main.tex
python3 skills/research-paper/scripts/check_references.py refs.bib --list-unverifiable
```

The checker reports duplicate keys, entries missing the fields a reader needs,
`et al.` collapsed into an author field, unbraced acronyms that BibTeX will
lowercase (`{BERT}`), malformed DOIs and years, arXiv preprints that probably have
a published version, cited keys with no entry, and entries with the shape of a
citation nobody verified.

`--list-unverifiable` ranks the entries most in need of a manual look. Work that
list top down.

## Step 2: Verify existence, one entry at a time

For every entry you did not personally read and download:

- Search the exact title. It should resolve on the venue's proceedings site, the
  publisher's site, arXiv, Semantic Scholar, DBLP, or the ACL Anthology.
- Confirm the **author list**, the **year**, and the **venue**. An entry that
  exists but sits at the wrong venue or year is still an error a reviewer notices.
- Confirm the **version you are citing**. A v1 preprint and the camera-ready often
  differ in the number you are quoting.
- If a work cannot be found, do not adjust the metadata until it looks plausible.
  Remove it, or mark it `[CITATION NEEDED: <what claim it was supporting>]` and
  list it in the report.

**Never write a citation you have not confirmed.** If a plausible-sounding paper
comes to mind but you cannot locate it, that is exactly the failure mode this
section exists to catch. Emit `[VERIFY: does <work> exist and report <claim>?]`
instead of an entry.

## Step 3: Verify support, not just existence

The more common error in a real paper is a citation that exists but does not say
what the sentence claims. For every citation attached to a factual or comparative
claim:

- Read the specific result being cited, not the abstract.
- Confirm the number, the setting, and the direction. "X reports 71.2 on the full
  split" is a different claim from "X reports 71.2 on the subset they curated."
- Confirm the framing. Citing a paper as an example of a failure mode when the
  authors present it as a success will be noticed, usually by that author.
- Do not stack citations to make a weak claim look supported. Three vague citations
  after a sentence is a tell that none of them says it directly.
- Quote sparingly, and verbatim when you do.

Mark each verified claim-citation pair in your working notes. The pairs you cannot
verify are findings, not details.

## Step 4: Coverage

Gaps in coverage cost more score than any formatting error, because a missing
closest-work citation reads as either ignorance or concealment.

- **The closest two to four works are cited and differentiated in the text**, not
  just listed. See [`architecture.md`](architecture.md).
- **Concurrent work is acknowledged.** For anything posted within a few months of
  your submission, cite it and state the relationship. Most venues do not require
  you to compare against it experimentally, and all of them notice when you ignore
  it.
- **Citation-graph sweep.** For each closest work: read who it cites in your area,
  and who cites it since. Two hops usually surfaces the paper you missed.
- **Search by method, task, and phenomenon**, not only by keyword. The same idea
  gets three names across subfields.
- **Check the venue's own recent proceedings.** Reviewers are drawn from there and
  will notice their community's work missing.
- **Do not pad.** Citations added for coverage that no sentence uses are visible in
  the reference list and dilute the ones that matter.

## Step 5: Anonymity and self-citation

Under double-blind review:

- Cite your own prior work in the third person, exactly as you would cite a
  stranger's. Never "our previous work [12]" or "we extend our earlier method."
- Do not remove your own citations to hide identity. Missing the closest prior work
  because it is yours is worse than the anonymity risk.
- Check acknowledgments, funding, and repository links separately, per
  [`venues.md`](venues.md).

## Step 6: Style and mechanics

- One citation style, applied everywhere, matching the venue's `.bst`.
- Consistent venue names: either full names or standard abbreviations, not both.
- Author names as the authors write them, including diacritics, which need proper
  UTF-8 or the right LaTeX escapes.
- Brace-protect capitalization: `{BERT}`, `{ImageNet}`, `{T}ransformer`.
- Page numbers or article IDs where the style expects them.
- No duplicate entries for the same work under different keys.
- `\citet` for a citation used as a noun ("Smith et al. (2020) show"), `\citep`
  for a parenthetical, when the style provides both.
- Upgrade arXiv entries to the published version. Required at camera-ready by most
  venues, and it signals that the bibliography was maintained rather than dumped.

## What to report

```text
## Reference Check — <paper>
Entries: <n>   Cited: <n>   Uncited: <n>
Mechanical findings: fatal <n> / major <n> / minor <n>   (check_references.py)

Verified existence: <n>/<n>
Unverified, listed for the author:
  - <key>: <why it could not be confirmed>
Claim-support checks:
  - <claim> -> <citation>: confirmed / mismatched / unverified
Coverage gaps:
  - <area or work that should be cited, and why>
Concurrent work to acknowledge: <list, or "none found">
Anonymity: self-citations in third person ✓ / ✗
arXiv entries to upgrade before camera-ready: <list>
```

Any entry that reaches submission unverified is named in the report. A bibliography
whose accuracy nobody checked is a bibliography that will embarrass someone, and it
is cheaper to say which entries those are than to be asked later.
