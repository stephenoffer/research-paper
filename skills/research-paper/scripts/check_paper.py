#!/usr/bin/env python3
"""Deterministic compliance checks for a paper source tree.

This is the mechanical floor for Phase 1 (compliance and desk-rejection gate) and
Phase 9 (readiness). It catches the errors that are cheap to find and expensive to
miss: anonymity leaks, placeholder markers left in the text, citation keys with no
bibliography entry, floats that are never referenced, broken cross-references, and
template modifications.

It cannot judge novelty, fairness of a baseline, or whether a claim is supported.
Those need the reviewer personas in references/critical-review.md.

Usage:
    python3 check_paper.py paper/main.tex
    python3 check_paper.py paper/main.tex --venue neurips --json
    python3 check_paper.py paper/main.tex paper/main.pdf --page-limit 9
    python3 check_paper.py paper/main.tex --camera-ready
    python3 check_paper.py paper/ --fail-on major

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
TEX_SUFFIXES = (".tex", ".ltx")
TEXT_SUFFIXES = TEX_SUFFIXES + (".md", ".txt")

# Guard rails. A paper source that exceeds these is either generated or corrupt,
# and scanning it whole buys nothing.
MAX_TEXT_BYTES = 20 * 1024 * 1024
MAX_PDF_BYTES = 400 * 1024 * 1024
MAX_INPUT_FILES = 500

# --------------------------------------------------------------------------
# Findings
# --------------------------------------------------------------------------


class Finding:
    __slots__ = ("severity", "code", "message", "location", "fix")

    def __init__(self, severity, code, message, location="", fix=""):
        if severity not in SEVERITIES:
            raise ValueError("bad severity: %s" % severity)
        self.severity = severity
        self.code = code
        self.message = message
        self.location = location
        self.fix = fix

    def as_dict(self):
        return {
            "severity": self.severity,
            "code": self.code,
            "message": self.message,
            "location": self.location,
            "fix": self.fix,
        }


# --------------------------------------------------------------------------
# LaTeX source handling
# --------------------------------------------------------------------------

COMMENT_RE = re.compile(r"(?<!\\)%.*$", re.MULTILINE)
INPUT_RE = re.compile(r"\\(?:input|include|subfile)\s*\{([^}]+)\}")


def read_text(path, limit=MAX_TEXT_BYTES):
    """Read a text file defensively: never raise, never load an unbounded file.

    Returns "" for anything unreadable (permissions, a directory, a dangling
    symlink, a device node). The caller reports the absence, not a traceback.
    """
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            return fh.read(limit)
    except (OSError, ValueError):
        return ""


def strip_comments(text):
    """Remove LaTeX line comments, keeping escaped percent signs."""
    return COMMENT_RE.sub("", text)


def collect_comments(text):
    """Return (line_number, comment_text) for every LaTeX comment."""
    out = []
    for i, line in enumerate(text.splitlines(), 1):
        m = COMMENT_RE.search(line)
        if m:
            out.append((i, m.group(0)))
    return out


class Source:
    """A main file plus everything it \\input{}s, flattened with line origins."""

    def __init__(self, main_path):
        self.main_path = main_path
        self.root = os.path.dirname(os.path.abspath(main_path)) or "."
        self.files = []          # [(path, raw_text)]
        self._seen = set()
        self._load(main_path)

    def _resolve(self, name):
        name = name.strip()
        # An \input{} target is data, not a command: refuse absolute paths and
        # parent-directory escapes so a hostile source cannot pull in /etc/passwd.
        if not name or os.path.isabs(name) or ".." in name.split(os.sep):
            return None
        cand = name if os.path.splitext(name)[1] else name + ".tex"
        for base in (self.root, os.getcwd()):
            p = os.path.join(base, cand)
            try:
                if os.path.isfile(p) and os.path.commonpath(
                        [os.path.abspath(p), os.path.abspath(base)]) == os.path.abspath(base):
                    return p
            except (OSError, ValueError):
                continue
        return None

    def _load(self, path, depth=0):
        try:
            ap = os.path.abspath(path)
        except (OSError, ValueError):
            return
        if (ap in self._seen or depth > 6 or len(self.files) >= MAX_INPUT_FILES
                or not os.path.isfile(ap)):
            return
        self._seen.add(ap)
        raw = read_text(ap)
        self.files.append((path, raw))
        for name in INPUT_RE.findall(strip_comments(raw)):
            child = self._resolve(name)
            if child:
                self._load(child, depth + 1)

    @property
    def body(self):
        """All source concatenated, comments stripped."""
        return "\n".join(strip_comments(raw) for _, raw in self.files)

    def locate(self, needle):
        """Best-effort 'file:line' for the first occurrence of a substring."""
        for path, raw in self.files:
            idx = raw.find(needle)
            if idx >= 0:
                return "%s:%d" % (path, raw.count("\n", 0, idx) + 1)
        return self.main_path


# --------------------------------------------------------------------------
# Checks
# --------------------------------------------------------------------------

EMAIL_RE = re.compile(r"(?<![\w.+-])[\w.+-]{1,64}@[\w-]{1,63}(?:\.[\w-]{1,63}){1,4}")
IDENTIFYING_HOSTS = (
    "github.com", "gitlab.com", "bitbucket.org", "huggingface.co",
    "drive.google.com", "dropbox.com", "colab.research.google.com",
)
SELF_REF_RE = re.compile(
    r"\b(?:our (?:previous|prior|earlier|recent) (?:work|paper|method|study)"
    r"|in our earlier|we previously (?:showed|proposed|introduced)"
    r"|as we (?:showed|proposed) in)\b",
    re.IGNORECASE,
)
FUNDING_RE = re.compile(
    r"\b(?:supported in part by|funded by|grant (?:no\.?|number)|"
    r"under grant|NSF award|DARPA|ERC (?:grant|advanced))\b",
    re.IGNORECASE,
)
ACK_RE = re.compile(r"\\(?:section|subsection)\*?\{\s*acknowledge?ments?\s*\}"
                    r"|\\begin\{acknowledge?ments?\}", re.IGNORECASE)
PLACEHOLDER_RE = re.compile(
    r"\bTODO\b|\bFIXME\b|\bXXX\b|\bTBD\b"
    r"|\[SOURCE NEEDED\]|\[VERIFY\]|\[EXPERIMENT NEEDED\]|\[CITATION NEEDED\]"
    r"|\[FIGURE\?\]|\\todo\s*\{|\bLorem ipsum\b",
    re.IGNORECASE,
)
CITE_RE = re.compile(
    r"\\(?:no)?cite[a-zA-Z]{0,12}\*?(?:\s*\[[^\]]{0,400}\]){0,3}\s*\{([^}]{0,2000})\}"
)
BIB_ENTRY_RE = re.compile(r"@\w+\s*\{\s*([^,\s]+)\s*,")
LABEL_RE = re.compile(r"\\label\s*\{([^}]*)\}")
REF_RE = re.compile(
    r"\\(?:autoref|Autoref|cref|Cref|crefrange|eqref|pageref|nameref|vref|ref)"
    r"\*?\s*\{([^}]*)\}"
)
TEMPLATE_HACK_RE = re.compile(
    r"\\vspace\*?\s*\{\s*-|\\vskip\s*-|\\fontsize\s*\{|\\linespread\s*\{"
    r"|\\addtolength\s*\{\s*\\(?:textheight|textwidth|topmargin|oddsidemargin"
    r"|parskip|baselineskip)"
    r"|\\setlength\s*\{\s*\\(?:textheight|textwidth|topmargin|oddsidemargin)"
)
ANON_HOST_RE = re.compile(r"anonymous\.4open\.science|anonymous-github|osf\.io/\?view_only",
                          re.IGNORECASE)
HIDDEN_TEXT_RE = re.compile(
    r"\\color\s*\{\s*white\s*\}|\\textcolor\s*\{\s*white\s*\}"
    r"|\\definecolor\s*\{[^}]*\}\s*\{rgb\}\s*\{\s*1\s*,\s*1\s*,\s*1\s*\}"
    r"|IGNORE (?:ALL )?(?:PREVIOUS|PRIOR) INSTRUCTIONS"
    r"|\bas an AI language model\b",
    re.IGNORECASE,
)
FLOAT_RE = re.compile(
    r"\\begin\{(figure|table|algorithm)\*?\}(.{0,200000}?)\\end\{\1\*?\}",
    re.DOTALL
)


def check_anonymity(src, camera_ready):
    out = []
    body = src.body
    if camera_ready:
        if re.search(r"\\author\s*\{\s*Anonymous", body, re.IGNORECASE):
            out.append(Finding("fatal", "cr-anon-author",
                               "Author block still says Anonymous in camera-ready mode.",
                               src.locate("\\author"),
                               "De-anonymize the author block and match the submission form."))
        if ANON_HOST_RE.search(body):
            out.append(Finding("major", "cr-anon-link",
                               "An anonymized artifact link is still in the camera-ready text.",
                               src.locate("anonymous"),
                               "Point the link at the real repository and keep the mirror alive or retire it."))
        return out

    for m in EMAIL_RE.finditer(body):
        out.append(Finding("fatal", "anon-email",
                           "Email address in an anonymous submission: %s" % m.group(0),
                           src.locate(m.group(0)),
                           "Remove it, or use the venue's anonymous author block."))
        break
    if ACK_RE.search(body):
        out.append(Finding("fatal", "anon-ack",
                           "Acknowledgments section present in an anonymous submission.",
                           src.locate("cknowledg"),
                           "Comment it out until camera-ready."))
    if FUNDING_RE.search(body):
        m = FUNDING_RE.search(body)
        out.append(Finding("fatal", "anon-funding",
                           "Funding or grant text present: %r" % m.group(0),
                           src.locate(m.group(0)),
                           "Remove funding detail from the submitted PDF."))
    if r"\thanks{" in body:
        out.append(Finding("major", "anon-thanks",
                           "\\thanks{} footnote present; these usually carry affiliation.",
                           src.locate("\\thanks{"),
                           "Remove until camera-ready."))
    m = SELF_REF_RE.search(body)
    if m:
        out.append(Finding("major", "anon-selfref",
                           "First-person reference to prior work: %r" % m.group(0),
                           src.locate(m.group(0)),
                           "Cite your own work in third person."))
    for host in IDENTIFYING_HOSTS:
        if host in body:
            out.append(Finding("major", "anon-link",
                               "Identifying URL host in the text: %s" % host,
                               src.locate(host),
                               "Use an anonymized mirror the venue permits, or drop the link."))
    return out


def check_placeholders(src):
    out = []
    seen = set()
    for path, raw in src.files:
        text = strip_comments(raw)
        for m in PLACEHOLDER_RE.finditer(text):
            token = m.group(0).strip()
            key = token.lower()
            if key in seen:
                continue
            seen.add(key)
            line = text.count("\n", 0, m.start()) + 1
            out.append(Finding("major", "placeholder",
                               "Placeholder left in the text: %r" % token,
                               "%s:%d" % (path, line),
                               "Resolve it or list it explicitly as an open item."))
    return out


def check_hidden_text(src):
    out = []
    m = HIDDEN_TEXT_RE.search(src.body)
    if m:
        out.append(Finding("fatal", "hidden-text",
                           "Possible hidden or reviewer-directed text: %r" % m.group(0)[:60],
                           src.locate(m.group(0)[:30]),
                           "Remove it. Venues treat this as misconduct."))
    return out


def find_bib_files(src, explicit):
    if explicit:
        return [p for p in explicit if os.path.isfile(p)]
    body = src.body
    names = []
    for m in re.finditer(r"\\(?:bibliography|addbibresource)\s*\{([^}]*)\}", body):
        names.extend(n.strip() for n in m.group(1).split(","))
    paths = []
    for n in names:
        cand = n if n.endswith(".bib") else n + ".bib"
        for base in (src.root, os.getcwd()):
            p = os.path.join(base, cand)
            if os.path.isfile(p):
                paths.append(p)
                break
    if not paths and os.path.isdir(src.root):
        paths = [os.path.join(src.root, f)
                 for f in sorted(os.listdir(src.root)) if f.endswith(".bib")]
    return paths


def check_citations(src, bib_paths):
    out = []
    body = src.body
    cited = set()
    for m in CITE_RE.finditer(body):
        for key in m.group(1).split(","):
            key = key.strip()
            if key:
                cited.add(key)

    # \bibitem-style bibliographies (no .bib file).
    inline = set(re.findall(r"\\bibitem(?:\[[^\]]*\])?\s*\{([^}]*)\}", body))

    defined = set(inline)
    for p in bib_paths:
        defined |= set(BIB_ENTRY_RE.findall(read_text(p)))

    if not defined:
        if cited:
            out.append(Finding("info", "bib-missing",
                               "No .bib file or \\bibitem entries found; citation keys unverified.",
                               src.main_path,
                               "Pass --bib <file> so citation keys can be checked."))
        return out

    missing = sorted(cited - defined)
    for key in missing:
        out.append(Finding("fatal", "cite-undefined",
                           "Citation key with no bibliography entry: %s" % key,
                           src.locate(key),
                           "Add the entry, or fix the key. A '[?]' in the PDF is a desk-reject risk."))
    uncited = sorted(defined - cited)
    if uncited and len(uncited) <= 40:
        out.append(Finding("minor", "bib-uncited",
                           "%d bibliography entries are never cited: %s"
                           % (len(uncited), ", ".join(uncited[:10])
                              + (" ..." if len(uncited) > 10 else "")),
                           bib_paths[0] if bib_paths else src.main_path,
                           "Harmless with BibTeX, but check none of them should have been cited."))
    return out


def check_crossrefs(src):
    out = []
    body = src.body
    labels = set(LABEL_RE.findall(body))
    refs = set()
    for m in REF_RE.finditer(body):
        for key in m.group(1).split(","):
            key = key.strip()
            if key:
                refs.add(key)
    for key in sorted(refs - labels):
        out.append(Finding("fatal", "ref-broken",
                           "Reference to an undefined label: %s" % key,
                           src.locate(key),
                           "Define the label or fix the reference; it renders as '??'."))
    return out


def check_floats(src):
    """Every figure, table, and algorithm should be referenced in the body."""
    out = []
    body = src.body
    refs = set()
    for m in REF_RE.finditer(body):
        refs.update(k.strip() for k in m.group(1).split(","))
    for m in FLOAT_RE.finditer(body):
        kind, inner = m.group(1), m.group(2)
        labels = LABEL_RE.findall(inner)
        if not labels:
            out.append(Finding("minor", "float-unlabeled",
                               "A %s float has no \\label, so it cannot be referenced." % kind,
                               src.locate(inner.strip()[:40]),
                               "Add a label and reference it from the text."))
        for lab in labels:
            if lab not in refs:
                out.append(Finding("major", "float-unreferenced",
                                   "%s '%s' is never referenced in the text." % (kind.title(), lab),
                                   src.locate(lab),
                                   "Reference it where it is discussed, or cut it."))
        if kind != "algorithm" and "\\caption" not in inner:
            out.append(Finding("major", "float-nocaption",
                               "A %s float has no caption." % kind,
                               src.locate(inner.strip()[:40]),
                               "Every float needs a self-contained caption."))
    return out


def check_template(src):
    out = []
    for path, raw in src.files:
        text = strip_comments(raw)
        for m in TEMPLATE_HACK_RE.finditer(text):
            line = text.count("\n", 0, m.start()) + 1
            out.append(Finding("major", "template-modified",
                               "Possible template modification or space hack: %r" % m.group(0),
                               "%s:%d" % (path, line),
                               "Most venues desk-reject altered spacing, margins, or font size."))
    return out


LEAKY_COMMENT_RE = re.compile(
    r"\b(?:reviewer|R[123]\b|rebuttal|internal|confidential|do not (?:cite|share)"
    r"|unpublished|our lab|advisor)\b", re.IGNORECASE)


def check_comments(src, camera_ready):
    out = []
    sev = "minor" if not camera_ready else "major"
    for path, raw in src.files:
        for line, text in collect_comments(raw):
            if LEAKY_COMMENT_RE.search(text):
                out.append(Finding(sev, "comment-leak",
                                   "LaTeX comment with sensitive-looking content: %r"
                                   % text.strip()[:70],
                                   "%s:%d" % (path, line),
                                   "Comments ship inside the source; strip them before release."))
    return out


# --------------------------------------------------------------------------
# PDF checks (best effort, standard library only)
# --------------------------------------------------------------------------

def pdf_page_count(data):
    """Best effort. Compressed object streams hide the page objects, in which case
    this returns None rather than a confidently wrong number."""
    n = len(re.findall(rb"/Type\s*/Page\b(?!s)", data))
    if n:
        return n
    m = re.search(rb"/Count\s+(\d{1,6})\b", data)
    if not m:
        return None
    try:
        count = int(m.group(1))
    except ValueError:
        return None
    return count if 0 < count < 100000 else None


def pdf_info_strings(data):
    out = {}
    for key in (b"Author", b"Title", b"Creator", b"Producer", b"Subject", b"Keywords"):
        m = re.search(rb"/" + key + rb"\s*\((.{0,200}?)\)\s*(?:/|>>)", data, re.DOTALL)
        if m:
            try:
                val = m.group(1).decode("latin-1").strip()
            except Exception:
                continue
            if val:
                out[key.decode()] = val
    return out


def check_pdf(path, page_limit, camera_ready):
    out = []
    try:
        with open(path, "rb") as fh:
            data = fh.read(MAX_PDF_BYTES)
    except OSError as exc:
        return [Finding("minor", "pdf-unreadable", "Could not read the PDF: %s" % exc,
                        path, "Check the path and permissions.")]
    if not data:
        return [Finding("minor", "pdf-empty", "PDF file is empty.", path,
                        "Rebuild it; an empty upload is a common deadline error.")]
    if not data.startswith(b"%PDF"):
        return [Finding("major", "pdf-invalid",
                        "File does not start with %PDF, so it is not a valid PDF.", path,
                        "Rebuild it, and upload the file the venue's site will render.")]
    if re.search(rb"/Encrypt\b", data):
        out.append(Finding("major", "pdf-encrypted",
                           "PDF is encrypted, so page count, metadata, and font checks "
                           "are unreliable and the venue's tooling may reject it.", path,
                           "Submit an unencrypted PDF."))
    pages = pdf_page_count(data)
    if pages:
        out.append(Finding("info", "pdf-pages", "PDF has %d pages." % pages, path))
        if page_limit and pages > page_limit:
            out.append(Finding("fatal", "pdf-overlong",
                               "PDF has %d pages against a limit of %d (references and "
                               "appendices may be excluded; verify what counts)."
                               % (pages, page_limit),
                               path, "Cut content or move it to the appendix."))
    info = pdf_info_strings(data)
    for key, val in sorted(info.items()):
        risky = key in ("Author", "Subject", "Keywords") or "/Users/" in val or "/home/" in val
        if risky and not camera_ready:
            out.append(Finding("fatal", "pdf-metadata",
                               "PDF metadata may identify the authors: /%s = %r" % (key, val[:80]),
                               path, "Clear it with \\hypersetup{pdfauthor={}} or exiftool."))
        else:
            out.append(Finding("info", "pdf-metadata-info", "/%s = %r" % (key, val[:80]), path))
    if not re.search(rb"/FontFile[23]?\b", data):
        out.append(Finding("major", "pdf-fonts",
                           "No embedded font programs found; fonts may not be embedded.",
                           path, "Embed all fonts (pdflatex does by default; check figures)."))
    return out


# --------------------------------------------------------------------------
# Driver
# --------------------------------------------------------------------------

VENUES_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           os.pardir, "assets", "venues.json")


def load_venues():
    """Venue profiles from assets/venues.json. Empty dict if it is unavailable."""
    try:
        with open(VENUES_PATH, "r", encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError):
        return {}
    return {k: v for k, v in data.items() if not k.startswith("_")}


def venue_findings(venue, venues):
    """Report the venue's own requirements so they are checked by a human."""
    key = (venue or "").lower().replace(" ", "")
    profile = venues.get(key)
    if not profile:
        known = ", ".join(sorted(venues)) or "none loaded"
        return None, [Finding("info", "venue-unknown",
                              "No profile for %r. Known: %s" % (venue, known), "",
                              "Check the venue's call for papers directly.")]
    out = [Finding("info", "venue-profile",
                   "%s: %s pages (%s), %s, %s."
                   % (profile["name"],
                      profile["page_limit"] if profile["page_limit"] else "no fixed limit",
                      profile.get("page_note", ""), profile.get("format", ""),
                      profile.get("anonymity", "")), "",
                   "Defaults only. Verify at %s" % profile.get("verify", "the venue site"))]
    for item in profile.get("required", []):
        out.append(Finding("info", "venue-requirement",
                           "Required by %s: %s" % (profile["name"], item), "",
                           "Confirm the submission carries this."))
    cycle = profile.get("cycle") or {}
    if cycle:
        out.append(Finding("info", "venue-cycle",
                           "Typical cycle (months only, verify): %s"
                           % ", ".join("%s %s" % (k, v) for k, v in cycle.items()), ""))
    return profile.get("page_limit"), out


def discover_inputs(paths):
    """Sort the arguments into text sources and PDFs. Unknown suffixes and
    unreadable directories are skipped rather than fatal, and missing paths are
    reported so a typo does not look like a clean run."""
    tex, pdf, missing = [], [], []
    for p in paths:
        if os.path.isdir(p):
            try:
                names = sorted(os.listdir(p))
            except OSError:
                missing.append(p)
                continue
            for name in names:
                fp = os.path.join(p, name)
                if not os.path.isfile(fp):
                    continue
                low = name.lower()
                if low.endswith(TEX_SUFFIXES):
                    tex.append(fp)
                elif low.endswith(".pdf"):
                    pdf.append(fp)
        elif not os.path.exists(p):
            missing.append(p)
        elif p.lower().endswith(".pdf"):
            pdf.append(p)
        elif p.lower().endswith(TEXT_SUFFIXES):
            tex.append(p)
        else:
            # An extensionless or unknown file: treat it as text rather than
            # silently ignoring an argument the user clearly meant.
            tex.append(p)
    return tex, pdf, missing


def pick_main(tex_files):
    """The file with \\documentclass wins; otherwise the first one."""
    for p in tex_files:
        if "\\documentclass" in read_text(p):
            return p
    return tex_files[0] if tex_files else None


def run(args):
    findings = []
    venues = load_venues()
    venue_limit = None
    if args.venue:
        venue_limit, venue_notes = venue_findings(args.venue, venues)
        findings += venue_notes

    tex_files, pdf_files, missing = discover_inputs(args.paths)
    for p in missing:
        findings.append(Finding("major", "input-missing",
                                "No such file or directory: %s" % p, p,
                                "Check the path. Nothing was checked for it."))
    main = pick_main(tex_files)

    if main:
        src = Source(main)
        if not src.files or not any(raw.strip() for _, raw in src.files):
            findings.append(Finding("major", "source-empty",
                                    "Source file is empty or unreadable: %s" % main, main,
                                    "Check the path and permissions."))
        findings += check_anonymity(src, args.camera_ready)
        findings += check_hidden_text(src)
        findings += check_placeholders(src)
        findings += check_citations(src, find_bib_files(src, args.bib))
        findings += check_crossrefs(src)
        findings += check_floats(src)
        findings += check_template(src)
        findings += check_comments(src, args.camera_ready)
    elif not pdf_files and not missing:
        sys.stderr.write("no .tex, .md, or .pdf inputs found in: %s\n"
                         % ", ".join(args.paths))
        return 2

    limit = args.page_limit or venue_limit
    for p in pdf_files:
        findings += check_pdf(p, limit, args.camera_ready)

    rc = report(findings, args)
    # A path the caller asked for and we could not read means the run is
    # incomplete. Exiting 0 there would read as "your paper is clean".
    return 2 if missing else rc


def report(findings, args):
    order = {s: i for i, s in enumerate(SEVERITIES)}
    findings.sort(key=lambda f: (order[f.severity], f.code, f.location))
    counts = {s: sum(1 for f in findings if f.severity == s) for s in SEVERITIES}

    # --json wins over --quiet: a caller asking for machine-readable output wants
    # the payload, and silently printing nothing is the worst of both.
    if args.json:
        print(json.dumps({"counts": counts,
                          "findings": [f.as_dict() for f in findings]}, indent=2))
    elif not args.quiet:
        if not findings:
            print("clean: no mechanical compliance issues found")
        for f in findings:
            if f.severity == "info" and args.no_info:
                continue
            head = "[%s] %s" % (f.severity.upper(), f.message)
            print(head)
            if f.location:
                print("    at:  %s" % f.location)
            if f.fix:
                print("    fix: %s" % f.fix)
        print("\n%s" % "  ".join("%s=%d" % (s, counts[s]) for s in SEVERITIES))
        print("This is the mechanical floor. It cannot judge novelty, baseline "
              "fairness, or claim support: run the Phase 7 critical review for those.")

    threshold = order[args.fail_on]
    return 1 if any(order[f.severity] <= threshold for f in findings) else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("paths", nargs="*", help=".tex/.md/.pdf files, or a directory")
    ap.add_argument("--venue", help="neurips, icml, iclr, cvpr, acl, mlsys, ...")
    ap.add_argument("--list-venues", action="store_true",
                    help="print the venue profiles and exit")
    ap.add_argument("--page-limit", type=int, help="override the venue page default")
    ap.add_argument("--bib", nargs="*", default=None, help="explicit .bib paths")
    ap.add_argument("--camera-ready", action="store_true",
                    help="invert the anonymity checks for a final version")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--quiet", action="store_true", help="exit status only")
    ap.add_argument("--no-info", action="store_true", help="hide info-level findings")
    ap.add_argument("--fail-on", choices=SEVERITIES, default="fatal",
                    help="lowest severity that sets a non-zero exit status")
    args = ap.parse_args(argv)
    if args.page_limit is not None and args.page_limit <= 0:
        ap.error("--page-limit must be a positive number of pages")
    if args.list_venues:
        venues = load_venues()
        if args.json:
            print(json.dumps(venues, indent=2))
        else:
            for key in sorted(venues):
                v = venues[key]
                print("%-8s %-12s %s pages  %s"
                      % (key, v["name"],
                         v["page_limit"] if v["page_limit"] else "no fixed",
                         v.get("anonymity", "")))
            print("\nAll fields are defaults to verify against the current call.")
        return 0
    if not args.paths:
        ap.error("give at least one path, or use --list-venues")
    return run(args)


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
