# Failure modes

Everything found by hammering this plugin with hostile, malformed, and merely
awkward input, plus the ways the skill itself can mislead. Each entry is marked:

- **fixed** — it was really broken; the fix and its regression test are named.
- **guarded** — cannot happen, or is already handled by design.
- **limit** — a real limitation, accepted and documented rather than fixed.

Tests: `tests/test_robustness.py` (hostile input), `tests/test_repo.py` (docs and
config drift), `tests/test_checks.py` (behavior). Run all three with `make test`.

The rule behind the fixes: **a checker that crashes, hangs, or lies gets turned
off, and then it catches nothing.** False positives cost more than misses.

## 1. Performance and denial of service

| # | Failure | Status |
|---|---|---|
| F-001 | A 2 MB single line makes the email regex backtrack quadratically; `check_paper.py` hangs forever | **fixed**: bounded quantifiers (`{1,64}`), verified linear to 8 MB |
| F-002 | `\cite[a][b][c]...{k}` nests an unbounded repetition inside a repetition | **fixed**: bounded to 3 optional args of 400 chars |
| F-003 | Unterminated `\begin{figure}` makes the float regex scan to EOF once per occurrence | **fixed**: inner match capped at 200k chars |
| F-004 | A long run of digits makes the PDF color regex backtrack | **fixed**: `[\d.]{1,12}` |
| F-005 | SVG `width="999999999999..."` backtracks | **fixed**: bounded numeric classes |
| F-006 | A 4 GB `.tex` file is read into memory | **fixed**: 20 MB read cap |
| F-007 | A 4 GB PDF is read into memory | **fixed**: 400 MB cap, and the checker says what it saw |
| F-008 | A 100 KB Flate stream expands to 200 GB (zip bomb) | **fixed**: `decompressobj().decompress(raw, 64 MB)` |
| F-009 | A PDF with a million streams | **fixed**: 4000-stream cap |
| F-010 | A directory with 200k figures | **fixed**: 5000-file cap |
| F-011 | `\input{}` chain of 10k files | **fixed**: 500-file and depth-6 caps |
| F-012 | `\input{self}` recursion | **guarded**: visited-set on absolute paths |
| F-013 | Mutually recursive `\input` between two files | **guarded**: same visited-set |
| F-014 | A bibliography with 500k entries | **fixed**: 20k-entry cap |
| F-015 | Symlink loop in a figure directory | **guarded**: `os.walk` does not follow symlinked dirs by default |

## 2. Malformed input

| # | Failure | Status |
|---|---|---|
| F-016 | Empty `.tex` file | **fixed**: reported as `source-empty`, not silence |
| F-017 | Binary garbage named `.tex` | **guarded**: decoded with `errors="replace"` |
| F-018 | UTF-8 BOM at the start of the source | **guarded**: BOM is a character, not a parse break |
| F-019 | CRLF line endings | **guarded**: line splitting handles both |
| F-020 | Latin-1 or Shift-JIS source | **guarded**: replacement characters, no crash |
| F-021 | Emoji or CJK in titles, labels, filenames | **guarded**: tested |
| F-022 | File without a trailing newline | **guarded** |
| F-023 | A path that does not exist | **fixed**: `input-missing` finding **and exit 2**, so it cannot read as "clean" |
| F-024 | A directory named `paper.tex` | **fixed**: skipped with a usage message |
| F-025 | `/dev/null` as input | **guarded**: empty read |
| F-026 | A named pipe or device node as input | **guarded**: read is bounded and wrapped |
| F-027 | File with no read permission | **fixed**: reported, not raised |
| F-028 | Dangling symlink | **fixed**: treated as missing |
| F-029 | File deleted between listing and reading | **fixed**: every read is wrapped |
| F-030 | Filename with spaces, quotes, or newlines | **guarded**: no shell interpolation anywhere |
| F-031 | Zero-byte figure file | **fixed**: `fig-empty` |
| F-032 | A `.pdf` that is not a PDF | **fixed**: `pdf-invalid` / `fig-invalid` |
| F-033 | A `.png` that is a JPEG | **guarded**: magic bytes are checked, not the extension |
| F-034 | Truncated PNG (header only) | **fixed**: length checks before `struct.unpack` |
| F-035 | PNG with zero width or height | **fixed**: returns None instead of dividing by zero |
| F-036 | Truncated `pHYs` chunk | **fixed**: length check |
| F-037 | JPEG with no SOF marker | **guarded**: loop terminates, returns None |
| F-038 | Progressive JPEG | **guarded**: SOF2 is in the marker set |
| F-039 | PDF with no MediaBox | **guarded**: geometry checks are skipped, not guessed |
| F-040 | MediaBox `[0 0 0 0]` | **fixed**: rejected as degenerate |
| F-041 | MediaBox with negative or absurd values | **fixed**: `abs()` plus a 400-inch sanity bound |
| F-042 | Encrypted PDF | **fixed**: flagged; downstream checks marked unreliable |
| F-043 | PDF using object streams (compressed xref) | **limit**: page count returns None rather than a wrong number |
| F-044 | PDF with LZW or JBIG2 streams | **limit**: stream skipped, no false claim |
| F-045 | `/Count` in a form XObject rather than the page tree | **fixed**: bounded and sanity-checked |
| F-046 | SVG with no `width` attribute | **guarded**: scale defaults to 1.0 and is not reported |
| F-047 | SVG sized in `%` or with only a `viewBox` | **limit**: percentage widths are not resolvable; no claim made |
| F-048 | SVG with a malformed hex color | **guarded**: skipped |
| F-049 | EPS with no `%%BoundingBox` | **guarded** |
| F-050 | BibTeX entry with an unbalanced brace | **guarded**: scan stops at EOF, entry still parsed |
| F-051 | `@string` and `@comment` entries | **guarded**: skipped |
| F-052 | Quoted BibTeX values containing commas | **guarded**: quote-aware field splitter |
| F-053 | Nested braces in a title (`{The {BERT} Model}`) | **guarded**: depth-aware |
| F-054 | Entry with no key | **fixed**: `bib-nokey` |
| F-055 | `.bib` file that contains no entries | **fixed**: `bib-unparsed` rather than a false "clean" |
| F-056 | Unicode author names with diacritics | **guarded** |
| F-057 | `crossref` inheritance | **limit**: inherited fields are not resolved, so a crossref entry may report a missing field |

## 3. Accuracy: false positives (the expensive kind)

| # | Failure | Status |
|---|---|---|
| F-058 | `$a@b$` in math flagged as an email address | **fixed**: the pattern requires a plausible domain |
| F-059 | A lone `@` flagged | **fixed** |
| F-060 | An email inside a comment flagged | **guarded**: comments are stripped first |
| F-061 | "our previous section" flagged as a self-citation | **guarded**: the pattern requires work/paper/method/study |
| F-062 | "we granted access" flagged as funding | **guarded**: phrase-level patterns |
| F-063 | A normal proceedings entry with no DOI called an unverified citation | **fixed**: a missing locator now only counts alongside an unusable venue |
| F-064 | `{BERT}` (already brace-protected) flagged for capitalization | **fixed**: the check reads the raw field, not the brace-stripped one |
| F-065 | Positive `\vspace{2mm}` flagged as a template hack | **guarded**: only negative values match |
| F-066 | "XXXth century" flagged as a placeholder | **guarded**: word boundaries |
| F-067 | `\cref`, `\Cref`, `\autoref`, `\eqref` treated as undefined references | **fixed**: the whole family is parsed |
| F-068 | `\cref{a,b}` multi-key references | **fixed** |
| F-069 | `\citep[see][p. 3]{k}` two-optional-argument citations | **fixed** |
| F-070 | `figure*` and `table*` starred floats ignored | **fixed** |
| F-071 | A caption inside a nested environment reported missing | **guarded** |
| F-072 | Okabe-Ito, the palette the docs recommend, tripping its own major tier | **fixed**: two severity tiers; the reference palette only reaches the advisory tier |
| F-073 | Every uncited bibliography entry reported as an error | **guarded**: minor, with the reason it is usually harmless |
| F-074 | Grayscale and near-white colors reported as a colorblind collision | **guarded**: filtered before pairing |

## 4. Accuracy: misses

| # | Failure | Status |
|---|---|---|
| F-075 | `TODO` inside a `verbatim` block flagged | **limit**: the parser is not a TeX engine; a placeholder in verbatim is still worth seeing |
| F-076 | Identity leaked by content, not syntax ("the ACME internal cluster") | **limit**: stated in the docs; the Phase 3 human read covers it |
| F-077 | A fabricated citation with perfect-looking metadata | **limit**: no offline check can confirm existence; `--list-unverifiable` plus the Phase 9 protocol |
| F-078 | Page count when the PDF hides its page tree | **limit**: returns None rather than guessing |
| F-079 | Font size distorted by a text matrix rather than the `Tf` operand | **limit**: the reported size is a heuristic, and the docs say so |
| F-080 | A `\newcommand` that renames `\cite` | **limit**: macro expansion is out of scope |
| F-081 | Anonymity leak in an included image's EXIF | **limit**: not inspected; named in the artifacts checklist |
| F-082 | Overfull `\hbox` warnings | **limit**: needs the LaTeX log, which the checker does not build |

## 5. CLI contract

| # | Failure | Status |
|---|---|---|
| F-083 | `--column-width 0` divides by zero | **fixed**: usage error |
| F-084 | `--column-width -3` | **fixed**: usage error |
| F-085 | `--column-width 100` (someone passed points, not inches) | **fixed**: usage error with the unit named |
| F-086 | `--page-limit 0` or negative | **fixed**: usage error |
| F-087 | `--palette "notacolor"` | **fixed**: usage error, not a traceback |
| F-088 | `--palette ""` | **guarded** |
| F-089 | `--json` with `--quiet` printing nothing | **fixed**: `--json` wins, documented in the code |
| F-090 | Piping into `head` raises `BrokenPipeError` | **fixed**: shared `_run_cli` wrapper |
| F-091 | Ctrl-C prints a traceback | **fixed**: exit 130 |
| F-092 | No arguments at all | **guarded**: argparse usage, exit 2 |
| F-093 | `--list-venues` with no paths | **fixed**: `paths` is optional when listing |
| F-094 | Exit code 0 when nothing was actually checked | **fixed**: exit 2 on missing inputs |
| F-095 | JSON shape changing between runs | **guarded**: tested contract (`counts`, `findings`, five keys per finding) |
| F-096 | Findings ordering unstable between runs | **guarded**: sorted by severity, then code, then location |
| F-097 | `--fail-on` not affecting the exit code | **guarded**: tested at every threshold |
| F-098 | Running from a different working directory | **guarded**: the registry path is resolved relative to the script |
| F-099 | Two runs racing on the same directory | **guarded**: every script is read-only |
| F-100 | A checker writing to the user's paper | **guarded**: no script writes any file, ever |

## 6. Venue registry

| # | Failure | Status |
|---|---|---|
| F-101 | `venues.json` missing after a partial install | **fixed**: degrades to an empty registry with a clear message |
| F-102 | `venues.json` corrupt | **fixed**: same |
| F-103 | `--venue NeurIPS` versus `neurips` versus `" NEURIPS "` | **fixed**: normalized |
| F-104 | An unknown venue name | **fixed**: lists the known ones |
| F-105 | A venue with no fixed page limit (TMLR, JMLR) treated as zero pages | **guarded**: `null` is handled everywhere |
| F-106 | Registry fields drifting from the schema | **guarded**: `test_repo.py` validates every entry |
| F-107 | Stale page limits and deadlines quoted as fact | **limit**: every field is labeled verify-first, in the file, in the output, and in the docs |
| F-108 | Cycle months read as announced dates | **limit**: labeled "typical months only, verify" in the output line itself |

## 7. Documentation and configuration drift

| # | Failure | Status |
|---|---|---|
| F-109 | A phase renamed in SKILL.md but not in the references | **fixed**: `test_repo.py` checks phase numbering and cross-references |
| F-110 | A mode in SKILL.md that `modes.md` does not document | **fixed**: tested for equality both ways |
| F-111 | A mode missing from `argument-hint` | **fixed**: tested |
| F-112 | A broken relative markdown link | **fixed**: tested across every `.md` |
| F-113 | A documented `python3 <path>` that does not exist | **fixed**: tested |
| F-114 | A reference file nobody links to | **fixed**: tested |
| F-115 | A script nobody documents | **fixed**: tested |
| F-116 | `plugin.json` and `marketplace.json` versions disagreeing | **fixed**: tested |
| F-117 | A CHANGELOG with no entry for the current version | **fixed**: tested |
| F-118 | Malformed skill or command frontmatter | **fixed**: tested for required keys |
| F-119 | A README that grows until nobody reads it | **fixed**: tested at under 170 lines |
| F-120 | Placeholder markers left in the repo's own docs | **fixed**: tested |
| F-121 | A script importing a third-party package | **fixed**: tested against an allowlist |
| F-122 | A script losing its shebang or docstring | **fixed**: tested |
| F-123 | The vendored `human-voice` drifting from upstream silently | **guarded**: `VENDORED.md` records the commit; `make sync-human-voice` re-pulls |
| F-124 | Someone editing the vendored skill in place | **limit**: documented in `VENDORED.md` and `CONTRIBUTING.md`; not enforced |

## 8. Environment and portability

| # | Failure | Status |
|---|---|---|
| F-125 | Python 3.9 versus 3.13 differences | **guarded**: CI runs 3.9, 3.11, 3.13; standard library only |
| F-126 | `make` unavailable | **guarded**: every target is a one-line command anyone can run directly |
| F-127 | Windows path separators | **guarded**: `os.path` throughout, no hardcoded `/` |
| F-128 | A non-UTF-8 locale | **guarded**: explicit encodings on every read |
| F-129 | Read-only checkout | **guarded**: nothing writes |
| F-130 | No network access | **guarded**: no script makes a request |
| F-131 | Plugin installed outside the repo, so `skills/...` paths do not resolve | **fixed**: commands resolve `${CLAUDE_PLUGIN_ROOT}` first and fall back to the repo layout |
| F-132 | `python3` missing but `python` present | **limit**: documented; the scripts need Python 3.9+ |
| F-133 | Very old TeX Live in the user's build | **guarded**: the shipped TikZ styles use long-standing libraries |
| F-134 | matplotlib absent | **guarded**: only the style sheet is shipped, and it is optional |

## 9. Skill behavior (the model, not the scripts)

These are the failure modes that matter most, and none of them is caught by a test.

| # | Failure | Status |
|---|---|---|
| F-135 | Inventing a citation that sounds plausible | **guarded**: principle 1 and Phase 9; the rule is to emit `[CITATION NEEDED]` |
| F-136 | Inventing a number to fill a table | **guarded**: principle 2, placeholders enumerated in every report |
| F-137 | The prose pass widening a claim while smoothing a sentence | **guarded**: the Phase 11 gate is a claim-inventory diff that must be all zeros |
| F-138 | The prose pass deleting a real scientific hedge | **guarded**: hedges that carry uncertainty are on the invariant list |
| F-139 | A critical review that returns only polite suggestions | **guarded**: the skill must state whether that is strength or a shallow pass |
| F-140 | Recommending a comparison against a paper that may not exist | **guarded**: flag as `[VERIFY]`, never assert |
| F-141 | Quoting a venue deadline as fact | **guarded**: verify-first is a principle, a registry field, and an output line |
| F-142 | Running the full pipeline on someone who asked a one-line question | **fixed**: the cheapest-mode rule, and thirteen modes so the cheap one exists |
| F-143 | Silently choosing a mode the user did not want | **fixed**: the skill must name the mode it picked in one line |
| F-144 | Rewriting the user's paper into a different project | **guarded**: principle 8 |
| F-145 | Breaking anonymity while improving prose | **guarded**: anonymity is a Phase 11 invariant |
| F-146 | Declaring the paper clean when placeholders remain | **guarded**: any output holding a placeholder is draft-pending |

## What is deliberately not defended

- **A malicious `.tex` designed to exploit the checker.** These are read-only regex
  scanners with no shell, no eval, and no network, but they are not a sandbox. Do
  not run them on untrusted input as a security boundary.
- **Being a TeX parser.** Macro expansion, conditionals, and package semantics are
  out of scope. The checkers work on the source text, and they say so.
- **Being a PDF library.** Object streams, encryption, and exotic filters degrade to
  "cannot tell" rather than to a wrong answer.
- **Replacing judgment.** Every script prints a line saying what it cannot see.
