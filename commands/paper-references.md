---
description: Check a paper's bibliography and citations: entries that do not exist, citations that do not support the claim attached to them, coverage gaps, and BibTeX hygiene.
argument-hint: <bib file | paper directory> [--fix-hygiene] [venue: neurips|icml|acl|...]
---

# Reference check

Run Phase 9 of the `research-paper` skill, following
`skills/research-paper/references/citations.md`.

The user's request: $ARGUMENTS

1. Run the checker for the mechanical layer:
   ```bash
   RP="${CLAUDE_PLUGIN_ROOT:-.}/skills/research-paper/scripts"
   python3 "$RP/check_references.py" refs.bib paper/main.tex
   python3 "$RP/check_references.py" refs.bib --list-unverifiable
   ```
2. **Verify existence** for every entry on the unverifiable list, and for anything
   you did not personally read: exact title, author list, venue, and year. Anything
   you cannot confirm becomes `[CITATION NEEDED: <claim it supported>]`, never a
   corrected-looking guess.
3. **Verify support** for every citation attached to a factual or comparative
   claim. Read the cited result, not the abstract. Confirm the number, the setting,
   and the direction. Report mismatches with both what the paper says and what the
   cited work says.
4. **Check coverage**: the closest two to four works cited and differentiated,
   concurrent work acknowledged, a two-hop citation-graph sweep for what is missing,
   and no padding citations.
5. **Check anonymity**: self-citations in third person, no "our previous work."
6. Return the reference-check template from `references/templates.md`.

Never assert that a paper exists, or that it reports a number, unless you have
confirmed it. Flag it `[VERIFY]` and say what needs checking. A confident wrong
citation is the single most damaging thing this command can produce.
