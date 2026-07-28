# Camera-ready workflow

The paper is accepted. The remaining work is the part that gets rushed and then
lives forever.

## De-anonymize

- Author names, ordering, and affiliations, in the form the venue's metadata form
  expects, matching the PDF exactly.
- Acknowledgments and funding, including grant numbers.
- Code, data, model, and project-page links, now pointing at the real repository
  rather than the anonymized mirror.
- First-person references to your own prior work, restored where they read better.
- Check that the anonymized artifact host is either updated or retired, so a reader
  does not land on a dead link.

## Add what the venue now requires

- Impact, ethics, reproducibility, conflict-of-interest, LLM-use, and funding
  statements in the required form and location.
- The checklist, answered honestly, with section pointers rather than bare yes/no.
- A lay summary if the venue asks for one.
- The extra page many venues grant, used for the reviewer-requested clarifications
  rather than for new claims.

## Fold in the reviews

- Make every change you promised in the rebuttal. Area chairs and reviewers do
  check, and unfulfilled promises are remembered.
- Add the clarifications reviewers asked for, in the sections they asked about.
- Do not change the essential contribution that was accepted. A camera-ready that
  reads as a different paper is a real problem, not a stylistic one.
- Keep a list of what changed since the reviewed version, for your own record and
  for any required change summary.

## Verify the references

- Every citation exists, with correct authors, title, venue, and year.
- Replace arXiv preprints with the peer-reviewed version where one now exists.
- Fix the classic BibTeX damage: lost capitalization in titles ("bert" for
  "BERT"), wrong venue names, duplicate entries, missing DOIs.
- Check that every reference is cited and every citation resolves.
- Confirm no citation was added to support a claim it does not actually make.

## Artifacts

- Code, data, and model links are live, accessible without a login, and versioned.
- License files present and compatible with what the paper promises.
- README documents the exact commands that reproduce the paper's main tables.
- Dataset documentation includes provenance, consent, and known limitations.
- Archive a snapshot (Zenodo, a tagged release) so the link survives a repository
  reorganization.

## Rebuild the figures and prose

Re-run Phase 6 and Phase 8 on the final text:

- Figures regenerated at final size with the final numbers. A camera-ready figure
  showing pre-rebuttal numbers is a common and embarrassing error.
- Consistent palette and terminology across the added content.
- Prose pass over the new sections, which were written fast and under deadline, and
  usually carry the most filler in the paper.

## Production checks

- PDF page size, font embedding (all fonts, including in included figures), and
  file size within the venue's limit.
- Figure resolution at print scale; no raster text.
- Hyperlinks resolve; no `[?]` cross-references; no overfull boxes at the margin.
- Title, abstract, and author list in the PDF match the submission form character
  for character.
- No leftover LaTeX comments containing internal discussion, reviewer complaints,
  or unpublished results.
- No draft watermark, line numbers, or `\vspace` hacks that violate the template.
- PDF metadata: title and authors correct, and no producer-tool string that leaks
  a private path.

## Final gate

Run `skills/research-paper/scripts/check_paper.py <paper> --camera-ready` for the mechanical subset, then read
the PDF end to end on a screen and once on paper. Printing catches figure legibility
and layout problems that no checker sees.
