#!/usr/bin/env python3
"""Hostile-input tests for the three checkers.

Every case here corresponds to a numbered entry in docs/failure-modes.md. A checker
that crashes, hangs, or lies on a malformed file is a checker people turn off, and
then it catches nothing.

    python3 tests/test_robustness.py        # or: pytest tests/
"""

from __future__ import annotations

import io
import contextlib
import json
import os
import stat
import struct
import subprocess
import sys
import tempfile
import time
import unittest
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SCRIPTS = os.path.join(ROOT, "skills", "research-paper", "scripts")
FIXTURES = os.path.join(HERE, "fixtures")
sys.path.insert(0, SCRIPTS)

import check_figures as cf      # noqa: E402
import check_paper as cp        # noqa: E402
import check_references as cr   # noqa: E402

DOC = "\\documentclass{article}"


def write(d, name, content, binary=False):
    p = os.path.join(d, name)
    with open(p, "wb" if binary else "w") as fh:
        fh.write(content)
    return p


def quiet(fn, *argv):
    """Run a main() with output suppressed, returning the exit code."""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        return fn(list(argv))


def codes(text, camera_ready=False):
    with tempfile.TemporaryDirectory() as d:
        src = cp.Source(write(d, "m.tex", text))
        out = (cp.check_anonymity(src, camera_ready) + cp.check_hidden_text(src)
               + cp.check_placeholders(src) + cp.check_crossrefs(src)
               + cp.check_floats(src) + cp.check_template(src)
               + cp.check_citations(src, []))
        return {f.code for f in out}


# --------------------------------------------------------------------------
# Denial of service: the failures that make a tool unusable rather than wrong
# --------------------------------------------------------------------------

class PerformanceTest(unittest.TestCase):
    def test_long_line_does_not_backtrack(self):
        """F-001: an unbounded prefix before '@' made the email scan quadratic."""
        with tempfile.TemporaryDirectory() as d:
            p = write(d, "big.tex", DOC + "\n" + "x" * 2_000_000)
            start = time.time()
            quiet(cp.main, p, "--quiet")
            self.assertLess(time.time() - start, 20, "check_paper is superlinear again")

    def test_many_unclosed_floats_are_bounded(self):
        """F-014: an unterminated \\begin{figure} must not rescan to EOF each time."""
        with tempfile.TemporaryDirectory() as d:
            body = DOC + "\\begin{figure}\n" * 400 + "y" * 200_000
            start = time.time()
            quiet(cp.main, write(d, "f.tex", body), "--quiet")
            self.assertLess(time.time() - start, 20)

    def test_bib_with_many_entries_completes(self):
        with tempfile.TemporaryDirectory() as d:
            text = "".join("@article{k%d, title={T}, journal={J}, year={2020},"
                           " author={A, B}}\n" % i for i in range(4000))
            start = time.time()
            quiet(cr.main, write(d, "big.bib", text), "--quiet")
            self.assertLess(time.time() - start, 30)

    def test_pdf_stream_decompression_is_bounded(self):
        """F-042: a small Flate stream can expand without limit."""
        bomb = zlib.compress(b"\x00" * (200 * 1024 * 1024))
        data = (b"%PDF-1.4\n/MediaBox [0 0 234 158]\nstream\n" + bomb + b"\nendstream\n")
        with tempfile.TemporaryDirectory() as d:
            p = write(d, "bomb.pdf", data, binary=True)
            start = time.time()
            cf.check_file(p, 3.25)
            self.assertLess(time.time() - start, 30, "zip-bomb guard is gone")


# --------------------------------------------------------------------------
# Malformed and hostile files
# --------------------------------------------------------------------------

class MalformedInputTest(unittest.TestCase):
    def test_empty_and_binary_sources(self):
        with tempfile.TemporaryDirectory() as d:
            for name, content, binary in [("e.tex", "", False),
                                          ("b.tex", b"\x00\xff" * 500, True),
                                          ("n.md", "# notes", False)]:
                rc = quiet(cp.main, write(d, name, content, binary), "--quiet")
                self.assertIn(rc, (0, 1, 2), name)

    def test_unreadable_file_is_reported_not_raised(self):
        with tempfile.TemporaryDirectory() as d:
            p = write(d, "x.tex", DOC)
            os.chmod(p, 0)
            try:
                self.assertIn(quiet(cp.main, p, "--quiet"), (0, 1, 2))
            finally:
                os.chmod(p, stat.S_IRUSR | stat.S_IWUSR)

    def test_missing_path_is_a_finding_not_a_silent_pass(self):
        with tempfile.TemporaryDirectory() as d:
            _, _, missing = cp.discover_inputs([os.path.join(d, "ghost.tex")])
            self.assertTrue(missing)
            # Exit 2: the run was incomplete, which must not read as "clean".
            self.assertEqual(quiet(cp.main, os.path.join(d, "ghost.tex"), "--quiet"), 2)
            self.assertEqual(quiet(cf.main, os.path.join(d, "ghost.pdf"), "--quiet"), 2)

    def test_directory_named_like_a_file(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "trap.tex"))
            self.assertIn(quiet(cp.main, os.path.join(d, "trap.tex"), "--quiet"), (0, 1, 2))

    def test_input_cycle_terminates(self):
        with tempfile.TemporaryDirectory() as d:
            p = write(d, "cyc.tex", DOC + "\\input{cyc}")
            self.assertEqual(len(cp.Source(p).files), 1)

    def test_input_cannot_escape_the_paper_directory(self):
        """F-011: \\input{} is data. It must not read /etc/passwd or ../secrets."""
        with tempfile.TemporaryDirectory() as d:
            src = cp.Source(write(d, "m.tex", DOC + "\\input{/etc/passwd}\\input{../x}"))
            self.assertEqual(len(src.files), 1)
            self.assertIsNone(src._resolve("/etc/passwd"))
            self.assertIsNone(src._resolve("../outside"))

    def test_pdf_that_is_not_a_pdf(self):
        with tempfile.TemporaryDirectory() as d:
            fs = cp.check_pdf(write(d, "f.pdf", "hello"), None, False)
            self.assertIn("pdf-invalid", {f.code for f in fs})

    def test_encrypted_pdf_is_flagged(self):
        with tempfile.TemporaryDirectory() as d:
            data = b"%PDF-1.4\n/Encrypt 9 0 R\n/Type /Page\n"
            fs = cp.check_pdf(write(d, "e.pdf", data, binary=True), None, False)
            self.assertIn("pdf-encrypted", {f.code for f in fs})

    def test_truncated_and_degenerate_images(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertIsNone(cf.png_size(b"\x89PNG\r\n\x1a\n"))          # header only
            self.assertIsNone(cf.jpeg_size(b"not a jpeg"))
            self.assertIsNone(cf.pdf_geometry(b"%PDF-1.4 /MediaBox [0 0 0 0]"))
            self.assertIsNone(cf.pdf_geometry(b"%PDF-1.4 /MediaBox [0 0 99999 99999]"))
            for name, content in [("a.png", b"not a png"), ("b.jpg", b"\xff\xd8bad"),
                                  ("c.pdf", b"%PDF-1.4"), ("d.svg", "<svg><x/></svg>")]:
                cf.check_file(write(d, name, content, binary=not name.endswith(".svg")), 3.25)

    def test_empty_figure_file(self):
        with tempfile.TemporaryDirectory() as d:
            fs = cf.check_file(write(d, "empty.pdf", ""), 3.25)
            self.assertIn("fig-empty", {f.code for f in fs})

    def test_unbalanced_bib_entry(self):
        entries = cr.parse_bib("@article{k, title={Broken")
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["key"], "k")

    def test_bib_string_and_comment_entries_are_skipped(self):
        entries = cr.parse_bib('@string{icml="ICML"}\n@comment{x}\n'
                               '@article{a, title={T}, journal={J}, year={2020}, author={A, B}}')
        self.assertEqual([e["key"] for e in entries], ["a"])

    def test_bib_quoted_values_with_commas(self):
        e = cr.parse_bib('@article{a, title = "A Title, With Comma", year="2020"}')[0]
        self.assertEqual(e["fields"]["title"], "A Title, With Comma")

    def test_unparsed_bib_is_reported(self):
        with tempfile.TemporaryDirectory() as d:
            rc = quiet(cr.main, write(d, "x.bib", "this is not bibtex at all"), "--quiet")
            self.assertIn(rc, (0, 1))


# --------------------------------------------------------------------------
# Accuracy: false positives cost more than misses, because they get the tool
# turned off
# --------------------------------------------------------------------------

class AccuracyTest(unittest.TestCase):
    def test_no_email_false_positive(self):
        for text in (DOC + " $a@b$", DOC + " see the @ symbol", DOC + "\n% me@x.com\n"):
            self.assertNotIn("anon-email", codes(text), text)

    def test_email_still_detected(self):
        self.assertIn("anon-email", codes(DOC + " a.b+c@sub.dept.example.edu"))

    def test_no_selfref_false_positive(self):
        self.assertNotIn("anon-selfref", codes(DOC + " our previous section explains"))

    def test_no_funding_false_positive(self):
        self.assertNotIn("anon-funding", codes(DOC + " we granted access to reviewers"))

    def test_positive_vspace_is_not_a_template_hack(self):
        self.assertNotIn("template-modified", codes(DOC + " \\vspace{2mm}"))
        self.assertIn("template-modified", codes(DOC + " \\vspace{-2mm}"))

    def test_cref_family_is_understood(self):
        for cmd in ("\\ref", "\\cref", "\\Cref", "\\autoref", "\\eqref"):
            self.assertNotIn("ref-broken", codes(DOC + "\\label{a}%s{a}" % cmd), cmd)
        self.assertNotIn("ref-broken", codes(DOC + "\\label{a}\\label{b}\\cref{a,b}"))

    def test_cite_with_two_optional_arguments(self):
        self.assertNotIn("cite-undefined",
                         codes(DOC + "\\citep[see][p.~3]{k}\\bibitem{k}"))

    def test_starred_floats_are_checked(self):
        self.assertIn("float-unreferenced",
                      codes(DOC + "\\begin{figure*}\\caption{c}\\label{f}\\end{figure*}"))

    def test_braced_acronym_is_not_flagged(self):
        e = cr.parse_bib("@article{a, title={The {BERT} Model}, journal={J}, "
                         "year={2020}, author={A, B}}")[0]
        self.assertNotIn("bib-caps", {f.code for f in cr.check_entry(e, "x.bib")})

    def test_unbraced_acronym_is_flagged(self):
        e = cr.parse_bib("@article{a, title={The BERT Model}, journal={J}, "
                         "year={2020}, author={A, B}}")[0]
        self.assertIn("bib-caps", {f.code for f in cr.check_entry(e, "x.bib")})

    def test_conference_entry_without_doi_is_not_called_unverifiable(self):
        """F-063: a normal proceedings entry has no DOI; that alone proves nothing."""
        e = cr.parse_bib("@inproceedings{a, title={A Real Paper}, author={A, B}, "
                         "booktitle={Proceedings of the International Conference on "
                         "Machine Learning}, year={2020}}")[0]
        self.assertNotIn("bib-unverifiable", {f.code for f in cr.check_entry(e, "x.bib")})

    def test_okabe_ito_has_no_collapsing_pair(self):
        palette = [cf.hex_to_rgb(h) for h in
                   ("#000000", "#E69F00", "#56B4E9", "#009E73", "#F0E442",
                    "#0072B2", "#D55E00", "#CC79A7")]
        severe = [f for f in cf.check_palette(palette) if f.severity == "major"]
        self.assertEqual(severe, [], "the reference palette must not trip the major tier")


# --------------------------------------------------------------------------
# CLI contract
# --------------------------------------------------------------------------

class CLIContractTest(unittest.TestCase):
    def test_json_output_is_valid_and_stable(self):
        for fn, argv in [(cp.main, [os.path.join(FIXTURES, "bad_paper.tex"), "--json"]),
                         (cr.main, [os.path.join(FIXTURES, "messy.bib"), "--json"]),
                         (cf.main, ["--palette", "#FF0000,#00A000", "--json"])]:
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
                fn(argv)
            obj = json.loads(buf.getvalue())
            self.assertEqual(set(obj), {"counts", "findings"})
            for f in obj["findings"]:
                self.assertEqual(set(f), {"severity", "code", "message", "location", "fix"})

    def test_invalid_arguments_exit_two(self):
        for fn, argv in [(cp.main, ["x.tex", "--page-limit", "0"]),
                         (cf.main, ["--column-width", "0"]),
                         (cf.main, ["--column-width", "-3"]),
                         (cf.main, ["--column-width", "100"])]:
            with self.assertRaises(SystemExit) as ctx:
                quiet(fn, *argv)
            self.assertEqual(ctx.exception.code, 2)

    def test_bad_palette_is_a_usage_error(self):
        self.assertEqual(quiet(cf.main, "--palette", "notacolor", "--quiet"), 2)

    def test_fail_on_thresholds(self):
        clean = os.path.join(FIXTURES, "clean_paper.tex")
        self.assertEqual(quiet(cp.main, clean, "--quiet", "--bib",
                               os.path.join(FIXTURES, "refs.bib")), 0)
        self.assertEqual(quiet(cp.main, clean, "--quiet", "--fail-on", "info"), 1)
        self.assertEqual(quiet(cp.main, os.path.join(FIXTURES, "bad_paper.tex"), "--quiet"), 1)

    def test_help_exits_zero_for_every_script(self):
        for name in ("check_paper.py", "check_figures.py", "check_references.py"):
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, name), "--help"],
                               capture_output=True, timeout=60)
            self.assertEqual(r.returncode, 0, name)

    def test_piping_into_head_does_not_traceback(self):
        """F-078: BrokenPipeError on `... | head` is a normal end, not a crash."""
        cmd = "%s %s %s | head -2" % (sys.executable,
                                      os.path.join(SCRIPTS, "check_paper.py"),
                                      os.path.join(FIXTURES, "bad_paper.tex"))
        r = subprocess.run(cmd, shell=True, capture_output=True, timeout=60)
        self.assertNotIn(b"Traceback", r.stderr)

    def test_runs_from_any_working_directory(self):
        r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "check_paper.py"),
                            os.path.join(FIXTURES, "clean_paper.tex"), "--venue", "iclr",
                            "--quiet"], capture_output=True, cwd="/", timeout=60)
        self.assertIn(r.returncode, (0, 1))


# --------------------------------------------------------------------------
# Venue registry
# --------------------------------------------------------------------------

class RegistryResilienceTest(unittest.TestCase):
    def test_missing_or_corrupt_registry_degrades(self):
        original = cp.VENUES_PATH
        try:
            cp.VENUES_PATH = "/nonexistent/venues.json"
            self.assertEqual(cp.load_venues(), {})
            _, fs = cp.venue_findings("neurips", cp.load_venues())
            self.assertEqual({f.code for f in fs}, {"venue-unknown"})
            with tempfile.TemporaryDirectory() as d:
                cp.VENUES_PATH = write(d, "bad.json", "{not json")
                self.assertEqual(cp.load_venues(), {})
        finally:
            cp.VENUES_PATH = original

    def test_venue_name_is_case_and_space_insensitive(self):
        for name in ("NeurIPS", "neurips", " NEURIPS "):
            limit, _ = cp.venue_findings(name, cp.load_venues())
            self.assertEqual(limit, 9, name)

    def test_unknown_venue_lists_the_known_ones(self):
        _, fs = cp.venue_findings("nonexistent", cp.load_venues())
        self.assertIn("neurips", fs[0].message)


if __name__ == "__main__":
    unittest.main(verbosity=2)
