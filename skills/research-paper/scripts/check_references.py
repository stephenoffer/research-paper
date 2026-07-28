#!/usr/bin/env python3
"""Reference and bibliography integrity checks.

Fabricated and malformed citations are the fastest way to lose a reviewer's trust,
and a large language model in the drafting loop makes them more likely, not less.
This script is the deterministic half of the reference check: bibliography hygiene,
entries that look invented, preprints that probably have a published version, and
citation-key problems the LaTeX build will not surface until it prints '[?]'.

It cannot confirm that a paper exists or that it says what you claim it says. That
part is Phase 8 in references/citations.md, and it needs a search, not a regex.

Usage:
    python3 check_references.py refs.bib
    python3 check_references.py paper/main.tex refs.bib --venue neurips
    python3 check_references.py refs.bib --json --fail-on major
    python3 check_references.py refs.bib --list-unverifiable    # what to check by hand

Exit codes: 0 clean at the chosen threshold, 1 findings at or above it, 2 usage
error or an input that could not be read. Standard library only.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys

SEVERITIES = ("fatal", "major", "minor", "info")

# Guard rails. A bibliography past these bounds is generated or corrupt.
MAX_BIB_BYTES = 20 * 1024 * 1024
MAX_ENTRIES = 20000
MAX_TEX_BYTES = 20 * 1024 * 1024


def read_text(path, limit=MAX_BIB_BYTES):
    """Read without raising and without unbounded memory use."""
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            return fh.read(limit)
    except (OSError, ValueError):
        return None

# Fields a reader needs to find the work again.
REQUIRED_FIELDS = {
    "article": ("author", "title", "journal", "year"),
    "inproceedings": ("author", "title", "booktitle", "year"),
    "conference": ("author", "title", "booktitle", "year"),
    "incollection": ("author", "title", "booktitle", "year"),
    "book": ("author", "title", "publisher", "year"),
    "phdthesis": ("author", "title", "school", "year"),
    "mastersthesis": ("author", "title", "school", "year"),
    "techreport": ("author", "title", "institution", "year"),
    "misc": ("author", "title", "year"),
    "unpublished": ("author", "title", "year"),
}

# Acronyms and proper nouns that BibTeX will lowercase unless they are braced.
CAPS_AT_RISK = (
    "BERT", "GPT", "LSTM", "CNN", "RNN", "GAN", "VAE", "MLP", "SGD", "ADAM",
    "ImageNet", "COCO", "GLUE", "SQuAD", "MNIST", "CIFAR", "NLP", "AI", "ML",
    "LLM", "RL", "GPU", "TPU", "API", "ResNet", "Transformer", "BLEU", "ROUGE",
)

ARXIV_RE = re.compile(r"arxiv", re.IGNORECASE)
DOI_RE = re.compile(r"10\.\d{4,9}/\S{1,200}")
YEAR_RE = re.compile(r"\b(1[89]\d{2}|20\d{2})\b")
CITE_RE = re.compile(
    r"\\(?:no)?cite[a-zA-Z]{0,12}\*?(?:\s*\[[^\]]{0,400}\]){0,3}\s*\{([^}]{0,2000})\}"
)


class Finding:
    __slots__ = ("severity", "code", "message", "location", "fix")

    def __init__(self, severity, code, message, location="", fix=""):
        self.severity = severity
        self.code = code
        self.message = message
        self.location = location
        self.fix = fix

    def as_dict(self):
        return {"severity": self.severity, "code": self.code, "message": self.message,
                "location": self.location, "fix": self.fix}


# --------------------------------------------------------------------------
# A small BibTeX reader. Not a parser for every edge case, and it says so.
# --------------------------------------------------------------------------

def parse_bib(text):
    """Yield {key, type, fields, line} for each entry. Brace-balanced scan."""
    entries = []
    for m in re.finditer(r"@(\w+)\s*\{", text):
        if len(entries) >= MAX_ENTRIES:
            break
        etype = m.group(1).lower()
        if etype in ("comment", "preamble", "string"):
            continue
        start = m.end()
        depth, i = 1, start
        while i < len(text) and depth:
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
            i += 1
        body = text[start:i - 1]
        key, _, rest = body.partition(",")
        entries.append({
            "key": key.strip(),
            "type": etype,
            "fields": parse_fields(rest),
            "raw": body,
            "line": text.count("\n", 0, m.start()) + 1,
        })
    return entries


def parse_fields(body):
    """field = {value} | "value" | bare, split at top-level commas."""
    fields, buf, depth, in_quote = {}, [], 0, False
    for ch in body:
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
        elif ch == '"' and depth == 0:
            in_quote = not in_quote
        if ch == "," and depth == 0 and not in_quote:
            _add_field(fields, "".join(buf))
            buf = []
        else:
            buf.append(ch)
    _add_field(fields, "".join(buf))
    return fields


def _add_field(fields, chunk):
    name, sep, value = chunk.partition("=")
    if not sep:
        return
    value = value.strip().strip(",").strip()
    if value[:1] in "{\"" and value[-1:] in "}\"":
        value = value[1:-1]
    fields[name.strip().lower()] = value.strip()


def strip_braces(s):
    return re.sub(r"[{}]", "", s or "")


# --------------------------------------------------------------------------
# Checks
# --------------------------------------------------------------------------

def check_entry(e, path):
    out = []
    where = "%s:%d (%s)" % (path, e["line"], e["key"])
    fields = e["fields"]
    title = strip_braces(fields.get("title", ""))
    venue = strip_braces(fields.get("booktitle") or fields.get("journal") or "")

    if not e["key"]:
        out.append(Finding("major", "bib-nokey", "Entry with no citation key.", where,
                           "Give it a key, or BibTeX will drop it."))

    required = REQUIRED_FIELDS.get(e["type"], ("author", "title", "year"))
    missing = [f for f in required if not fields.get(f)]
    if missing:
        sev = "major" if "title" in missing or "author" in missing else "minor"
        out.append(Finding(sev, "bib-incomplete",
                           "@%s missing %s." % (e["type"], ", ".join(missing)), where,
                           "A reader cannot find the work without those fields."))

    year = fields.get("year", "")
    if year and not YEAR_RE.search(year):
        out.append(Finding("minor", "bib-year", "Year does not look like a year: %r"
                           % year, where, "Use a four-digit year."))

    # An entry with no venue, no DOI, and no URL cannot be located or verified.
    has_locator = any(fields.get(f) for f in ("doi", "url", "eprint", "isbn"))
    if not venue and not has_locator and e["type"] != "misc":
        out.append(Finding("major", "bib-unlocatable",
                           "No venue, DOI, URL, or eprint: this entry cannot be "
                           "verified by a reader or a reviewer.", where,
                           "Add the venue and a DOI, or drop the citation."))

    # Preprint that probably has a published version by now.
    if ARXIV_RE.search(venue) or ARXIV_RE.search(fields.get("journal", "")) \
            or fields.get("archiveprefix", "").lower() == "arxiv":
        out.append(Finding("minor", "bib-arxiv",
                           "Cited as an arXiv preprint: %r" % (title[:60] or e["key"]),
                           where,
                           "Check for a peer-reviewed version and cite that instead. "
                           "Required at camera-ready for most venues."))

    # Titles that will lose their capitalization when BibTeX styles them. Checked
    # against the raw field, since the braces are exactly what protects them.
    raw_title = fields.get("title", "")
    for token in CAPS_AT_RISK:
        if re.search(r"(?<![{\w])" + re.escape(token) + r"(?![\w}])", raw_title):
            out.append(Finding("minor", "bib-caps",
                               "%r in a title is not brace-protected and many styles "
                               "will lowercase it." % token, where,
                               "Write {%s} in the title field." % token))
            break

    if fields.get("doi") and not DOI_RE.search(fields["doi"]):
        out.append(Finding("minor", "bib-doi",
                           "DOI does not look like a DOI: %r" % fields["doi"][:40], where,
                           "DOIs start with 10. followed by a registrant code."))

    # Author fields that were pasted rather than written.
    author = strip_braces(fields.get("author", ""))
    if re.search(r"\bet\.?\s*al\.?", author, re.IGNORECASE):
        out.append(Finding("major", "bib-etal",
                           "Author field contains 'et al.', so the entry lost its "
                           "author list.", where,
                           "List every author, separated by ' and '."))
    if author and "," not in author and " and " not in author and len(author.split()) > 3:
        out.append(Finding("minor", "bib-authorfmt",
                           "Author field may be malformed: %r" % author[:60], where,
                           "BibTeX expects 'Last, First and Last, First'."))

    # Heuristics for an entry that was invented rather than copied from a source.
    # A missing DOI on its own is normal for older proceedings, so it only counts
    # alongside a venue that is unusable for finding the work.
    risk = []
    acronym_venue = bool(venue) and bool(
        re.fullmatch(r"(?:Proceedings of the )?[A-Z]{2,10}", venue.strip()))
    if not has_locator and (acronym_venue or not venue):
        risk.append("no DOI, URL, or eprint")
        risk.append("venue given only as an acronym" if acronym_venue else "no venue")
    if risk and title and len(title.split()) <= 3:
        risk.append("title is suspiciously short")
    if risk:
        out.append(Finding("major", "bib-unverifiable",
                           "Entry has the shape of an unverified citation (%s)."
                           % "; ".join(risk), where,
                           "Confirm this work exists and the metadata is right before "
                           "submitting. Fabricated citations are misconduct."))
    return out


def check_collection(entries, path):
    out = []
    by_key, by_title = {}, {}
    for e in entries:
        where = "%s:%d (%s)" % (path, e["line"], e["key"])
        if e["key"] in by_key:
            out.append(Finding("fatal", "bib-dupkey",
                               "Duplicate citation key %r (first at line %d)."
                               % (e["key"], by_key[e["key"]]["line"]), where,
                               "BibTeX keeps one entry and silently drops the other."))
        else:
            by_key[e["key"]] = e
        norm = re.sub(r"\W+", " ", strip_braces(e["fields"].get("title", "")).lower()).strip()
        if norm:
            if norm in by_title and by_title[norm]["key"] != e["key"]:
                out.append(Finding("minor", "bib-duptitle",
                                   "Same title cited under two keys: %r and %r."
                                   % (by_title[norm]["key"], e["key"]), where,
                                   "Merge them, or the reference list prints it twice."))
            else:
                by_title[norm] = e
    return out


def check_usage(tex_paths, entries, path):
    """Citation keys used in the sources against the entries defined."""
    out = []
    defined = {e["key"] for e in entries}
    cited = set()
    for tp in tex_paths:
        raw = read_text(tp, MAX_TEX_BYTES)
        if raw is None:
            out.append(Finding("minor", "tex-unreadable",
                               "Could not read the source: %s" % tp, tp,
                               "Citation usage was not checked against it."))
            continue
        text = re.sub(r"(?<!\\)%.*$", "", raw, flags=re.MULTILINE)
        for m in CITE_RE.finditer(text):
            cited.update(k.strip() for k in m.group(1).split(",") if k.strip())
    if not tex_paths:
        return out
    for key in sorted(cited - defined):
        out.append(Finding("fatal", "cite-undefined",
                           "Cited key with no entry: %s" % key, path,
                           "It renders as '[?]'. Add the entry or fix the key."))
    uncited = sorted(defined - cited)
    if uncited:
        out.append(Finding("minor", "bib-uncited",
                           "%d entries are never cited: %s"
                           % (len(uncited), ", ".join(uncited[:10])
                              + (" ..." if len(uncited) > 10 else "")), path,
                           "Check that none of them should have been cited."))
    out.append(Finding("info", "cite-count",
                       "%d distinct keys cited, %d entries defined."
                       % (len(cited), len(defined)), path))
    return out


def unverifiable_list(entries):
    """Entries a human should confirm by hand, most suspect first."""
    scored = []
    for e in entries:
        f = e["fields"]
        score = 0
        if not any(f.get(k) for k in ("doi", "url", "eprint")):
            score += 2
        if not (f.get("booktitle") or f.get("journal")):
            score += 2
        if not f.get("year"):
            score += 1
        if len(strip_braces(f.get("title", "")).split()) <= 3:
            score += 1
        # A missing locator alone is common and harmless for older proceedings, so
        # an entry needs a second problem before it is worth a manual check.
        if score >= 3:
            scored.append((score, e))
    scored.sort(key=lambda t: -t[0])
    return scored


# --------------------------------------------------------------------------
# Driver
# --------------------------------------------------------------------------

def gather(paths):
    bibs, texs, missing = [], [], []
    for p in paths:
        if os.path.isdir(p):
            for root, dirs, names in os.walk(p, onerror=lambda e: None):
                dirs[:] = [d for d in sorted(dirs) if not d.startswith(".")]
                for n in sorted(names):
                    fp = os.path.join(root, n)
                    if n.endswith(".bib"):
                        bibs.append(fp)
                    elif n.endswith((".tex", ".ltx")):
                        texs.append(fp)
        elif not os.path.exists(p):
            missing.append(p)
        elif p.lower().endswith(".bib"):
            bibs.append(p)
        elif p.lower().endswith((".tex", ".ltx")):
            texs.append(p)
    return bibs, texs, missing


def report(findings, args):
    order = {s: i for i, s in enumerate(SEVERITIES)}
    findings.sort(key=lambda f: (order[f.severity], f.code, f.location))
    counts = {s: sum(1 for f in findings if f.severity == s) for s in SEVERITIES}
    if args.json:
        print(json.dumps({"counts": counts,
                          "findings": [f.as_dict() for f in findings]}, indent=2))
    elif not args.quiet:
        if not findings:
            print("clean: no mechanical reference issues found")
        for f in findings:
            if f.severity == "info" and args.no_info:
                continue
            print("[%s] %s" % (f.severity.upper(), f.message))
            if f.location:
                print("    at:  %s" % f.location)
            if f.fix:
                print("    fix: %s" % f.fix)
        print("\n%s" % "  ".join("%s=%d" % (s, counts[s]) for s in SEVERITIES))
        print("Mechanical only. This cannot confirm a paper exists or that it "
              "supports the claim you attached to it: see references/citations.md.")
    threshold = order[args.fail_on]
    return 1 if any(order[f.severity] <= threshold for f in findings) else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("paths", nargs="+", help=".bib and .tex files, or a directory")
    ap.add_argument("--list-unverifiable", action="store_true",
                    help="print the entries most in need of a manual check")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--no-info", action="store_true")
    ap.add_argument("--fail-on", choices=SEVERITIES, default="fatal")
    args = ap.parse_args(argv)

    bibs, texs, missing = gather(args.paths)
    if not bibs:
        sys.stderr.write("no .bib files found in: %s\n" % ", ".join(args.paths))
        if missing:
            sys.stderr.write("these paths do not exist: %s\n" % ", ".join(missing))
        return 2

    findings, all_entries = [], []
    for path in bibs:
        raw = read_text(path)
        if raw is None:
            findings.append(Finding("major", "bib-unreadable",
                                    "Could not read the bibliography: %s" % path, path,
                                    "Check the path and permissions."))
            continue
        entries = parse_bib(raw)
        if not entries and raw.strip():
            findings.append(Finding("minor", "bib-unparsed",
                                    "No BibTeX entries found in a non-empty file.", path,
                                    "Check that it is a .bib file and the entries are "
                                    "brace-balanced."))
        all_entries += entries
        findings += check_collection(entries, path)
        for e in entries:
            findings += check_entry(e, path)
    for p in missing:
        findings.append(Finding("major", "input-missing",
                                "No such file or directory: %s" % p, p,
                                "Check the path. Nothing was checked for it."))
    findings += check_usage(texs, all_entries, bibs[0])

    if args.list_unverifiable:
        rows = unverifiable_list(all_entries)
        if not rows:
            print("every entry carries a venue, a year, and a locator")
        for score, e in rows:
            print("risk %d  %-28s %s" % (score, e["key"],
                                         strip_braces(e["fields"].get("title", ""))[:60]))
        print("\nConfirm each of these against the actual paper: title, authors, "
              "venue, year, and that it supports the claim it is attached to.")
        return 0

    rc = report(findings, args)
    return 2 if missing else rc


def _run_cli(fn, argv):
    """Shared entry-point behavior: a broken pipe (piping into `head`) and a
    Ctrl-C are normal ways to end a CLI run, not crashes."""
    try:
        return fn(argv)
    except BrokenPipeError:
        try:
            sys.stdout.close()
        except Exception:
            pass
        return 0
    except KeyboardInterrupt:
        sys.stderr.write("interrupted\n")
        return 130


if __name__ == "__main__":
    sys.exit(_run_cli(main, None))
