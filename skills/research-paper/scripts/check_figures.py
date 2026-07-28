#!/usr/bin/env python3
"""Mechanical checks for paper figures (Phase 6).

Finds the figure problems that are objective: raster where vector belongs,
resolution below print threshold, text that will shrink under the legibility floor
once the figure is scaled into a column, and color pairs that collapse under
red-green color vision deficiency.

It cannot tell you whether a figure earns its space, whether the caption is
self-contained, or whether the axes are honest. Those are in
references/diagrams.md.

Usage:
    python3 check_figures.py paper/figures/
    python3 check_figures.py fig1.pdf --column-width 3.25
    python3 check_figures.py paper/figures/ --json --fail-on major
    python3 check_figures.py --palette "#0072B2,#009E73,#D55E00"

Standard library only. PDF and SVG inspection is best effort: encrypted,
object-stream-heavy, or unusually encoded files degrade to a warning rather than a
wrong answer.
"""

from __future__ import annotations

import argparse
import binascii
import json
import math
import os
import re
import struct
import sys
import zlib

SEVERITIES = ("fatal", "major", "minor", "info")
MIN_PT = 7.0          # smallest legible text at final printed size
MIN_DPI = 300.0       # print threshold for raster content
VECTOR_EXT = (".pdf", ".eps", ".ps", ".svg")
RASTER_EXT = (".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tif", ".tiff")

# Guard rails against files that are hostile rather than merely large.
MAX_FILE_BYTES = 400 * 1024 * 1024   # refuse to slurp more than this
MAX_STREAM_BYTES = 64 * 1024 * 1024  # per decompressed PDF stream (zip-bomb guard)
MAX_STREAMS = 4000                   # streams inspected per PDF
MAX_FILES = 5000                     # figures inspected per run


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
# Color: sRGB -> Lab, and dichromat simulation (Viénot, Brettel & Mollon 1999)
# --------------------------------------------------------------------------

def hex_to_rgb(s):
    s = s.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    if len(s) != 6:
        raise ValueError("bad hex color: %s" % s)
    return tuple(int(s[i:i + 2], 16) / 255.0 for i in (0, 2, 4))


def rgb_to_hex(rgb):
    return "#%02X%02X%02X" % tuple(max(0, min(255, int(round(c * 255)))) for c in rgb)


def _srgb_to_linear(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def rgb_to_lab(rgb):
    r, g, b = (_srgb_to_linear(c) for c in rgb)
    x = 0.4124 * r + 0.3576 * g + 0.1805 * b
    y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    z = 0.0193 * r + 0.1192 * g + 0.9505 * b
    xn, yn, zn = 0.95047, 1.0, 1.08883

    def f(t):
        return t ** (1.0 / 3.0) if t > 0.008856 else (7.787 * t + 16.0 / 116.0)

    fx, fy, fz = f(x / xn), f(y / yn), f(z / zn)
    return (116.0 * fy - 16.0, 500.0 * (fx - fy), 200.0 * (fy - fz))


def delta_e(c1, c2):
    """CIE76 difference. Crude next to CIEDE2000, and adequate for 'do these two
    colors collapse into each other', which is all this check claims."""
    a, b = rgb_to_lab(c1), rgb_to_lab(c2)
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def simulate_cvd(rgb, kind):
    """Simulate dichromacy with the standard Viénot/Brettel/Mollon matrices.

    Applied to gamma-encoded RGB, as in the widely used reference implementation.
    An approximation: real color vision deficiency is a spectrum, and anomalous
    trichromacy (the common case) is milder than the dichromat simulated here.
    """
    r, g, b = rgb
    L = 17.8824 * r + 43.5161 * g + 4.11935 * b
    M = 3.45565 * r + 27.1554 * g + 3.86714 * b
    S = 0.0299566 * r + 0.184309 * g + 1.46709 * b

    if kind == "protanopia":
        L = 2.02344 * M - 2.52581 * S
    elif kind == "deuteranopia":
        M = 0.494207 * L + 1.24827 * S
    elif kind == "tritanopia":
        S = -0.395913 * L + 0.801109 * M
    else:
        raise ValueError(kind)

    r2 = 0.0809444479 * L - 0.130504409 * M + 0.116721066 * S
    g2 = -0.0102485335 * L + 0.0540193266 * M - 0.113614708 * S
    b2 = -0.000365296938 * L - 0.00412161469 * M + 0.693511405 * S
    return tuple(max(0.0, min(1.0, c)) for c in (r2, g2, b2))


def check_palette(colors, location=""):
    """Flag pairs that are distinct to normal vision but converge under CVD.

    Two tiers, because the model is crude. A simulated difference under
    COLLAPSE_DE means the two colors are effectively the same to a dichromat.
    Between that and NARROW_DE they separate mostly by lightness, which survives
    thin lines and small markers poorly; that is an advisory, not a verdict. The
    Okabe-Ito palette itself trips the advisory tier on its weakest pair, which is
    accurate rather than a bug: pair color with dash pattern or marker shape and
    the ambiguity goes away.
    """
    collapse_de, narrow_de, distinct_de = 12.0, 25.0, 60.0
    out = []
    seen = []
    for c in colors:
        # Drop near-white, near-black, and near-gray: those are structure, not encoding.
        mx, mn = max(c), min(c)
        if mx > 0.95 and mn > 0.95:
            continue
        if mx < 0.12:
            continue
        if mx - mn < 0.08:
            continue
        if all(delta_e(c, s) > 4 for s in seen):
            seen.append(c)
    if len(seen) < 2:
        return out
    if len(seen) > 12:
        seen = seen[:12]
        out.append(Finding("info", "palette-truncated",
                           "More than 12 distinct colors found; checking the first 12.",
                           location))
    for i in range(len(seen)):
        for j in range(i + 1, len(seen)):
            a, b = seen[i], seen[j]
            base = delta_e(a, b)
            if base < distinct_de:
                continue        # already similar to normal vision; not a CVD finding
            worst_kind, worst_de = None, None
            for kind in ("deuteranopia", "protanopia"):
                d = delta_e(simulate_cvd(a, kind), simulate_cvd(b, kind))
                if worst_de is None or d < worst_de:
                    worst_kind, worst_de = kind, d
            if worst_de < collapse_de:
                out.append(Finding(
                    "major", "palette-cvd",
                    "%s and %s are clearly different normally (dE %.0f) but collapse "
                    "under %s (dE %.0f)."
                    % (rgb_to_hex(a), rgb_to_hex(b), base, worst_kind, worst_de),
                    location,
                    "Switch to the Okabe-Ito palette, and pair color with dash pattern, "
                    "marker shape, or a direct label."))
            elif worst_de < narrow_de:
                out.append(Finding(
                    "minor", "palette-narrow",
                    "%s and %s separate mainly by lightness under %s (dE %.0f, was %.0f)."
                    % (rgb_to_hex(a), rgb_to_hex(b), worst_kind, worst_de, base),
                    location,
                    "Fine if the two series also differ in dash pattern or marker; "
                    "risky if color is the only encoding."))
    return out


# --------------------------------------------------------------------------
# Format readers
# --------------------------------------------------------------------------

def read_bytes(path, limit=MAX_FILE_BYTES):
    """Read a binary file without raising and without unbounded memory use."""
    try:
        with open(path, "rb") as fh:
            return fh.read(limit)
    except OSError:
        return None


def png_size(data):
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    w, h = struct.unpack(">II", data[16:24])
    if not w or not h:
        return None
    dpi = None
    idx = data.find(b"pHYs")
    if idx > 0 and len(data) >= idx + 13:
        px, py, unit = struct.unpack(">IIB", data[idx + 4:idx + 13])
        if unit == 1 and px:            # pixels per meter
            dpi = px * 0.0254
    return w, h, dpi


def jpeg_size(data):
    i, n = 2, len(data)
    dpi = None
    if data[:2] != b"\xff\xd8":
        return None
    if data[6:10] == b"JFIF" and len(data) >= 16:
        units, xd = struct.unpack(">BH", data[13:16])
        if units == 1:
            dpi = float(xd)
        elif units == 2:
            dpi = xd * 2.54
    while i < n - 9:
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        seglen = struct.unpack(">H", data[i + 2:i + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                      0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            if len(data) < i + 9:
                return None
            h, w = struct.unpack(">HH", data[i + 5:i + 9])
            if not w or not h:
                return None
            return w, h, dpi
        i += 2 + seglen
    return None


def pdf_streams(data):
    """Yield decoded content streams. Flate only; anything else is skipped.

    Decompression is bounded: a small stream can expand to gigabytes, and a
    checker that dies on a crafted PDF is a checker people turn off.
    """
    for i, m in enumerate(re.finditer(rb"stream\r?\n", data)):
        if i >= MAX_STREAMS:
            return
        start = m.end()
        end = data.find(b"endstream", start)
        if end < 0:
            continue
        raw = data[start:end]
        try:
            yield zlib.decompressobj().decompress(raw, MAX_STREAM_BYTES)
        except (zlib.error, MemoryError):
            yield raw[:MAX_STREAM_BYTES]   # uncompressed or an unsupported filter


def pdf_geometry(data):
    """Width and height in inches from the first MediaBox."""
    m = re.search(rb"/MediaBox\s*\[\s*([\d.+-]+)\s+([\d.+-]+)\s+([\d.+-]+)\s+([\d.+-]+)",
                  data)
    if not m:
        return None
    try:
        x0, y0, x1, y1 = (float(v) for v in m.groups())
    except (TypeError, ValueError):
        return None
    w_in, h_in = abs(x1 - x0) / 72.0, abs(y1 - y0) / 72.0
    if w_in <= 0 or h_in <= 0 or w_in > 400 or h_in > 400:
        return None      # a degenerate or absurd page box tells us nothing
    return (w_in, h_in)


TF_RE = re.compile(rb"/[A-Za-z0-9+._-]{1,40}\s+([\d.]+)\s+Tf")
RG_RE = re.compile(rb"([\d.]{1,12})\s+([\d.]{1,12})\s+([\d.]{1,12})\s+(rg|RG)\b")


def pdf_text_sizes(data):
    sizes = []
    for stream in pdf_streams(data):
        for m in TF_RE.finditer(stream):
            try:
                v = float(m.group(1))
            except ValueError:
                continue
            if 0.5 < v < 200:
                sizes.append(v)
    return sizes


def pdf_colors(data):
    colors = []
    for stream in pdf_streams(data):
        for m in RG_RE.finditer(stream):
            try:
                rgb = tuple(min(1.0, max(0.0, float(m.group(i)))) for i in (1, 2, 3))
            except ValueError:
                continue
            colors.append(rgb)
    return colors


SVG_LEN_RE = re.compile(r'(?:width|height)\s*=\s*"([\d.]{1,12})([a-z%]{0,4})"')
SVG_HEX_RE = re.compile(r'(?:fill|stroke|stop-color)\s*[:=]\s*"?\s*(#[0-9a-fA-F]{3,6})')
SVG_FONT_RE = re.compile(r'font-size\s*[:=]\s*"?\s*([\d.]{1,10})\s*(px|pt|em|)')


def svg_info(text):
    m = re.search(r"<svg\b[^>]*>", text, re.DOTALL)
    head = m.group(0) if m else ""
    dims = SVG_LEN_RE.findall(head)
    width_in = None
    if dims:
        val, unit = dims[0]
        val = float(val)
        width_in = {"in": val, "pt": val / 72.0, "mm": val / 25.4,
                    "cm": val / 2.54, "px": val / 96.0, "": val / 96.0}.get(unit)
    fonts = []
    for val, unit in SVG_FONT_RE.findall(text):
        v = float(val)
        fonts.append(v * 0.75 if unit in ("px", "") else v)      # px -> pt at 96dpi
    colors = []
    for h in SVG_HEX_RE.findall(text):
        try:
            colors.append(hex_to_rgb(h))
        except ValueError:
            pass
    has_raster = "<image" in text and "base64" in text
    return width_in, fonts, colors, has_raster


# --------------------------------------------------------------------------
# Per-file checks
# --------------------------------------------------------------------------

def check_file(path, target_in):
    out = []
    if target_in <= 0:
        raise ValueError("column width must be positive")
    ext = os.path.splitext(path)[1].lower()
    try:
        size_mb = os.path.getsize(path) / 1e6
    except OSError as exc:
        return [Finding("minor", "fig-unreadable", "Could not stat the file: %s" % exc,
                        path, "Check the path and permissions.")]
    if size_mb == 0:
        return [Finding("major", "fig-empty", "Figure file is empty.", path,
                        "Regenerate it; an empty include breaks the LaTeX build.")]
    if size_mb > 10:
        out.append(Finding("minor", "fig-large",
                           "Figure is %.1f MB; the whole PDF has a submission size limit."
                           % size_mb, path,
                           "Downsample the raster content or convert it to vector."))

    if ext in RASTER_EXT:
        data = read_bytes(path)
        if data is None:
            return out + [Finding("minor", "fig-unreadable", "Could not read the file.",
                                  path, "Check permissions.")]
        dims = png_size(data) if ext == ".png" else (jpeg_size(data)
                                                     if ext in (".jpg", ".jpeg") else None)
        sev = "major" if ext in (".png", ".gif", ".bmp") else "minor"
        out.append(Finding(sev, "fig-raster",
                           "Raster figure (%s). Plots and diagrams should be vector PDF."
                           % ext.lstrip("."), path,
                           "Export PDF from matplotlib or TikZ. Keep raster only for "
                           "photographs and rendered image grids."))
        if ext in (".jpg", ".jpeg"):
            out.append(Finding("minor", "fig-jpeg",
                               "JPEG compression artifacts are visible around text and lines.",
                               path, "Use PNG for rendered images, PDF for anything drawn."))
        if dims:
            w, h, dpi = dims
            eff = w / target_in
            out.append(Finding("info", "fig-dims",
                               "%dx%d px; %.0f DPI at %.2f in wide." % (w, h, eff, target_in),
                               path))
            if eff < MIN_DPI:
                out.append(Finding("major", "fig-dpi",
                                   "Only %.0f DPI when placed at %.2f in wide (want %d+)."
                                   % (eff, target_in, int(MIN_DPI)), path,
                                   "Re-render at %d px wide or switch to vector."
                                   % int(MIN_DPI * target_in)))
            if dpi and dpi < 150:
                out.append(Finding("minor", "fig-dpi-meta",
                                   "Embedded resolution metadata says %.0f DPI." % dpi, path))
        return out

    if ext == ".pdf":
        data = read_bytes(path)
        if data is None:
            return out + [Finding("minor", "fig-unreadable", "Could not read the file.",
                                  path, "Check permissions.")]
        if not data.startswith(b"%PDF"):
            return out + [Finding("major", "fig-invalid",
                                  "File has a .pdf name but is not a PDF.", path,
                                  "Regenerate it; LaTeX will fail on this include.")]
        if re.search(rb"/Encrypt\b", data):
            out.append(Finding("minor", "fig-encrypted",
                               "Figure PDF is encrypted; text and color checks are "
                               "unreliable.", path,
                               "Export without encryption."))
        geo = pdf_geometry(data)
        scale = 1.0
        if geo:
            w_in, h_in = geo
            scale = target_in / w_in if w_in else 1.0
            out.append(Finding("info", "fig-geometry",
                               "%.2f x %.2f in natural size; scale %.2f to fit %.2f in."
                               % (w_in, h_in, scale, target_in), path))
            if scale < 0.8:
                out.append(Finding("major", "fig-oversized",
                                   "Natural width %.2f in must shrink to %.0f%% to fit the "
                                   "column, shrinking all text with it."
                                   % (w_in, scale * 100), path,
                                   "Regenerate at %.2f in wide and include at scale 1.0."
                                   % target_in))
            elif scale > 1.6:
                out.append(Finding("minor", "fig-undersized",
                                   "Natural width %.2f in will be enlarged %.0f%%, which "
                                   "coarsens line widths." % (w_in, scale * 100), path,
                                   "Regenerate at the target width."))
        sizes = pdf_text_sizes(data)
        if sizes:
            smallest = min(sizes) * scale
            out.append(Finding("info", "fig-text",
                               "%d text size operators; smallest %.1f pt after scaling."
                               % (len(sizes), smallest), path))
            if smallest < MIN_PT:
                out.append(Finding("major", "fig-text-small",
                                   "Smallest text is about %.1f pt at final size (floor is "
                                   "%.0f pt)." % (smallest, MIN_PT), path,
                                   "Raise the font size in the plotting script, or generate "
                                   "the figure at the final width."))
        if re.search(rb"/Subtype\s*/Image", data):
            out.append(Finding("minor", "fig-embedded-raster",
                               "PDF contains an embedded raster image.", path,
                               "Fine for photographs; for a plot it means the vector data "
                               "was rasterized before export."))
        if not re.search(rb"/FontFile[23]?\b", data) and sizes:
            out.append(Finding("major", "fig-fonts",
                               "Text present but no embedded font program found.", path,
                               "Embed fonts (matplotlib: pdf.fonttype 42) or the venue's "
                               "PDF check will fail."))
        out += check_palette(pdf_colors(data), path)
        return out

    if ext == ".svg":
        raw = read_bytes(path)
        if raw is None:
            return out + [Finding("minor", "fig-unreadable", "Could not read the file.",
                                  path, "Check permissions.")]
        text = raw.decode("utf-8", errors="replace")
        w_in, fonts, colors, has_raster = svg_info(text)
        scale = (target_in / w_in) if w_in else 1.0
        if w_in:
            out.append(Finding("info", "fig-geometry",
                               "%.2f in natural width; scale %.2f." % (w_in, scale), path))
        if fonts:
            smallest = min(fonts) * scale
            if smallest < MIN_PT:
                out.append(Finding("major", "fig-text-small",
                                   "Smallest text about %.1f pt at final size." % smallest,
                                   path, "Raise the font size before export."))
        if has_raster:
            out.append(Finding("minor", "fig-embedded-raster",
                               "SVG embeds a base64 raster image.", path,
                               "Keep the vector path data instead where possible."))
        out += check_palette(colors, path)
        out.append(Finding("info", "fig-svg",
                           "SVG is vector, but most LaTeX pipelines want PDF.", path,
                           "Convert with a vector export rather than a screenshot."))
        return out

    if ext in (".eps", ".ps"):
        head = read_bytes(path, 65536)
        if head is None:
            return out + [Finding("minor", "fig-unreadable", "Could not read the file.",
                                  path, "Check permissions.")]
        m = re.search(rb"%%BoundingBox:\s*([\d.-]+)\s+([\d.-]+)\s+([\d.-]+)\s+([\d.-]+)", head)
        if m:
            x0, y0, x1, y1 = (float(v) for v in m.groups())
            w_in = abs(x1 - x0) / 72.0
            out.append(Finding("info", "fig-geometry",
                               "%.2f in natural width (EPS bounding box)." % w_in, path))
        out.append(Finding("minor", "fig-eps",
                           "EPS works with latex+dvips but not with pdflatex directly.", path,
                           "Convert to PDF unless the venue's build requires EPS."))
        return out

    return out


# --------------------------------------------------------------------------
# Driver
# --------------------------------------------------------------------------

def gather(paths):
    """Figure files from the arguments. Unreadable directories are skipped, and
    a path that does not exist is returned so the caller can say so."""
    files, missing = [], []
    for p in paths:
        if os.path.isdir(p):
            for root, dirs, names in os.walk(p, onerror=lambda e: None):
                dirs[:] = [d for d in sorted(dirs) if not d.startswith(".")]
                for n in sorted(names):
                    if os.path.splitext(n)[1].lower() in VECTOR_EXT + RASTER_EXT:
                        files.append(os.path.join(root, n))
                        if len(files) >= MAX_FILES:
                            return files, missing
        elif os.path.isfile(p):
            files.append(p)
        else:
            missing.append(p)
    return files, missing


def report(findings, args):
    order = {s: i for i, s in enumerate(SEVERITIES)}
    findings.sort(key=lambda f: (order[f.severity], f.location, f.code))
    counts = {s: sum(1 for f in findings if f.severity == s) for s in SEVERITIES}
    if args.json:
        print(json.dumps({"counts": counts,
                          "findings": [f.as_dict() for f in findings]}, indent=2))
    elif not args.quiet:
        if not findings:
            print("clean: no mechanical figure issues found")
        for f in findings:
            if f.severity == "info" and args.no_info:
                continue
            print("[%s] %s" % (f.severity.upper(), f.message))
            if f.location:
                print("    at:  %s" % f.location)
            if f.fix:
                print("    fix: %s" % f.fix)
        print("\n%s" % "  ".join("%s=%d" % (s, counts[s]) for s in SEVERITIES))
        print("Mechanical checks only: legibility, resolution, and color safety. "
              "Whether the figure earns its space is a judgment call.")
    threshold = order[args.fail_on]
    return 1 if any(order[f.severity] <= threshold for f in findings) else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("paths", nargs="*", help="figure files or a directory")
    ap.add_argument("--column-width", type=float, default=3.25,
                    help="target width in inches at final size (default 3.25, a "
                         "two-column column; use ~7.0 for a full-width float)")
    ap.add_argument("--palette", help="comma-separated hex colors to check on their own")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--no-info", action="store_true")
    ap.add_argument("--fail-on", choices=SEVERITIES, default="fatal")
    args = ap.parse_args(argv)
    if args.column_width <= 0:
        ap.error("--column-width must be a positive width in inches")
    if args.column_width > 40:
        ap.error("--column-width is in inches; %g is not a page width" % args.column_width)

    findings = []
    if args.palette:
        try:
            colors = [hex_to_rgb(c) for c in args.palette.split(",") if c.strip()]
        except ValueError as exc:
            sys.stderr.write("%s\n" % exc)
            return 2
        findings += check_palette(colors, "--palette")
        if not findings:
            findings.append(Finding("info", "palette-ok",
                                    "Palette stays distinguishable under deuteranopia and "
                                    "protanopia simulation.", "--palette"))

    files, missing = gather(args.paths)
    for p in missing:
        findings.append(Finding("major", "input-missing",
                                "No such file or directory: %s" % p, p,
                                "Check the path. Nothing was checked for it."))
    if not files and not args.palette and not missing:
        sys.stderr.write("no figure files found in: %s\n" % ", ".join(args.paths or ["."]))
        return 2
    for path in files:
        try:
            findings += check_file(path, args.column_width)
        except (OSError, struct.error, binascii.Error, ValueError) as exc:
            findings.append(Finding("minor", "fig-unreadable",
                                    "Could not inspect: %s" % exc, path))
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
