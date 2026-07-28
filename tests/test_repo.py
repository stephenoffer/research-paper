#!/usr/bin/env python3
"""Repo consistency tests.

Documentation drift is the most likely way this plugin breaks: a renamed phase, a
mode that exists in the skill but not in any command, a script path in a code block
that no longer resolves, a reference file nobody links to. None of that shows up in
a unit test of the checkers, and all of it wastes a reader's time.

    python3 tests/test_repo.py        # or: pytest tests/
"""

from __future__ import annotations

import ast
import json
import os
import re
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SKILL_DIR = os.path.join(ROOT, "skills", "research-paper")
SCRIPTS = os.path.join(SKILL_DIR, "scripts")


def read(path):
    with open(path, "r", encoding="utf-8") as fh:
        return fh.read()


def markdown_files():
    out = []
    for base, dirs, names in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in (".git", "__pycache__")]
        for n in names:
            if n.endswith(".md"):
                out.append(os.path.join(base, n))
    return sorted(out)


def frontmatter(text):
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end < 0:
        return {}
    out = {}
    for line in text[3:end].splitlines():
        if ":" in line and not line.startswith((" ", "\t", "#")):
            k, _, v = line.partition(":")
            out[k.strip()] = v.strip()
    return out


class LinksTest(unittest.TestCase):
    def test_relative_links_resolve(self):
        bad = []
        for md in markdown_files():
            for m in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", read(md)):
                target = m.group(1)
                if target.startswith(("http", "#", "mailto:")):
                    continue
                path = os.path.join(os.path.dirname(md), target.split("#")[0])
                if not os.path.exists(path):
                    bad.append("%s -> %s" % (os.path.relpath(md, ROOT), target))
        self.assertEqual(bad, [], "broken relative links")

    def test_code_block_script_paths_exist(self):
        """Every `python3 <path>` in the docs points at a file that exists."""
        bad = []
        pat = re.compile(r"python3\s+(?:\"?\$\{?\w+\}?\"?/)?([\w./-]+\.py)")
        for md in markdown_files():
            if "skills/human-voice" in md:
                continue          # vendored; its paths are relative to its own repo
            for m in pat.finditer(read(md)):
                rel = m.group(1)
                if rel.startswith("scripts/") or "/" not in rel:
                    continue      # documented relative to the skill dir
                if not os.path.exists(os.path.join(ROOT, rel)):
                    bad.append("%s -> %s" % (os.path.relpath(md, ROOT), rel))
        self.assertEqual(bad, [], "documented script paths that do not exist")


class SkillTest(unittest.TestCase):
    def setUp(self):
        self.skill = read(os.path.join(SKILL_DIR, "SKILL.md"))
        self.fm = frontmatter(self.skill)

    def test_frontmatter_complete(self):
        for key in ("name", "description", "when_to_use", "argument-hint", "license"):
            self.assertIn(key, self.fm, "SKILL.md frontmatter missing %s" % key)
        self.assertEqual(self.fm["name"], "research-paper")
        self.assertLess(len(self.fm["description"]), 1024)

    def test_phases_are_numbered_contiguously(self):
        nums = [int(m.group(1)) for m in re.finditer(r"^### Phase (\d+) ", self.skill, re.M)]
        self.assertTrue(nums, "no phases found")
        self.assertEqual(nums, sorted(nums), "phases out of order")
        self.assertEqual(nums, list(range(nums[0], nums[0] + len(nums))), "gap in phases")

    def test_phase_cross_references_exist(self):
        defined = {int(m.group(1)) for m in re.finditer(r"^### Phase (\d+) ", self.skill, re.M)}
        referenced = {int(m.group(1)) for m in re.finditer(r"Phase (\d+)\b", self.skill)}
        self.assertTrue(referenced <= defined,
                        "SKILL.md references phases that do not exist: %s"
                        % sorted(referenced - defined))

    def test_every_reference_file_is_linked(self):
        ref_dir = os.path.join(SKILL_DIR, "references")
        linked = set(re.findall(r"references/([\w-]+\.md)", self.skill))
        # A reference may also be reached from another reference.
        for name in os.listdir(ref_dir):
            if name.endswith(".md"):
                linked |= set(re.findall(r"\(([\w-]+\.md)\)", read(os.path.join(ref_dir, name))))
        for name in sorted(os.listdir(ref_dir)):
            if name.endswith(".md"):
                self.assertIn(name, linked, "%s is not linked from anywhere" % name)

    def test_modes_table_matches_modes_reference(self):
        table = set(re.findall(r"^\| `([\w-]+)`", self.skill, re.M))
        modes_md = read(os.path.join(SKILL_DIR, "references", "modes.md"))
        documented = set(re.findall(r"^### `([\w-]+)`", modes_md, re.M))
        self.assertEqual(table, documented,
                         "modes in SKILL.md and modes.md disagree: %s"
                         % (table ^ documented))

    def test_argument_hint_lists_every_mode(self):
        table = set(re.findall(r"^\| `([\w-]+)`", self.skill, re.M))
        hint = self.fm.get("argument-hint", "")
        missing = [m for m in table if m not in hint]
        self.assertEqual(missing, [], "argument-hint omits modes: %s" % missing)


class CommandsTest(unittest.TestCase):
    def test_command_frontmatter(self):
        cmd_dir = os.path.join(ROOT, "commands")
        for name in sorted(os.listdir(cmd_dir)):
            if not name.endswith(".md"):
                continue
            fm = frontmatter(read(os.path.join(cmd_dir, name)))
            self.assertIn("description", fm, "%s missing description" % name)
            self.assertLess(len(fm["description"]), 400, "%s description too long" % name)

    def test_commands_reference_the_skill(self):
        cmd_dir = os.path.join(ROOT, "commands")
        for name in sorted(os.listdir(cmd_dir)):
            if name.endswith(".md"):
                text = read(os.path.join(cmd_dir, name))
                self.assertIn("research-paper", text, "%s does not name the skill" % name)

    def test_command_phase_numbers_match_the_skill(self):
        """A renumbered phase must not leave a command pointing at the old one."""
        skill = read(os.path.join(SKILL_DIR, "SKILL.md"))
        titles = {int(m.group(1)): m.group(2).strip()
                  for m in re.finditer(r"^### Phase (\d+) — (.+)$", skill, re.M)}
        expected = {"paper-review.md": "review", "paper-figures.md": "figure",
                    "paper-references.md": "eference"}
        cmd_dir = os.path.join(ROOT, "commands")
        for name, keyword in expected.items():
            text = read(os.path.join(cmd_dir, name))
            m = re.search(r"Run Phase (\d+)", text)
            self.assertIsNotNone(m, "%s does not name a phase" % name)
            num = int(m.group(1))
            self.assertIn(num, titles, "%s points at phase %d, which does not exist"
                          % (name, num))
            self.assertIn(keyword.lower(), titles[num].lower(),
                          "%s points at phase %d (%s), which is the wrong phase"
                          % (name, num, titles[num]))

    def test_scripts_are_invoked_through_the_plugin_root(self):
        """An installed plugin does not sit at the user's working directory."""
        cmd_dir = os.path.join(ROOT, "commands")
        for name in sorted(os.listdir(cmd_dir)):
            if not name.endswith(".md"):
                continue
            text = read(os.path.join(cmd_dir, name))
            if ".py" in text:
                self.assertIn("CLAUDE_PLUGIN_ROOT", text,
                              "%s runs a script without resolving the plugin root" % name)


class PluginTest(unittest.TestCase):
    def test_plugin_metadata_parses_and_agrees(self):
        plugin = json.loads(read(os.path.join(ROOT, ".claude-plugin", "plugin.json")))
        market = json.loads(read(os.path.join(ROOT, ".claude-plugin", "marketplace.json")))
        self.assertEqual(plugin["name"], "research-paper")
        self.assertEqual(market["plugins"][0]["name"], plugin["name"])
        self.assertEqual(market["plugins"][0]["version"], plugin["version"],
                         "plugin.json and marketplace.json versions disagree")

    def test_changelog_covers_the_current_version(self):
        plugin = json.loads(read(os.path.join(ROOT, ".claude-plugin", "plugin.json")))
        self.assertIn("## %s" % plugin["version"], read(os.path.join(ROOT, "CHANGELOG.md")),
                      "CHANGELOG has no entry for version %s" % plugin["version"])


class VenueRegistryTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(read(os.path.join(SKILL_DIR, "assets", "venues.json")))

    def test_schema(self):
        for key, v in self.data.items():
            if key.startswith("_"):
                continue
            for field in ("name", "full_name", "page_limit", "format", "anonymity",
                          "required", "emphasis", "verify"):
                self.assertIn(field, v, "%s missing %s" % (key, field))
            self.assertTrue(v["page_limit"] is None or isinstance(v["page_limit"], int))
            self.assertIsInstance(v["required"], list, key)
            self.assertTrue(v["verify"].startswith("http"), key)
            self.assertEqual(key, key.lower(), "venue keys must be lowercase")

    def test_names_are_unique(self):
        names = [v["name"] for k, v in self.data.items() if not k.startswith("_")]
        self.assertEqual(len(names), len(set(names)), "duplicate venue names")

    def test_warning_present(self):
        self.assertIn("VERIFY", self.data["_meta"]["warning"].upper(),
                      "the registry must say its fields need verification")


class ScriptsTest(unittest.TestCase):
    def scripts(self):
        return [os.path.join(SCRIPTS, n) for n in sorted(os.listdir(SCRIPTS))
                if n.endswith(".py")]

    def test_scripts_parse_and_have_shebang_and_docstring(self):
        for p in self.scripts():
            text = read(p)
            self.assertTrue(text.startswith("#!/usr/bin/env python3"), p)
            tree = ast.parse(text, filename=p)
            self.assertTrue(ast.get_docstring(tree), "%s has no module docstring" % p)

    def test_scripts_import_only_stdlib(self):
        allowed = {"argparse", "ast", "binascii", "csv", "json", "math", "os", "random",
                   "re", "statistics", "struct", "subprocess", "sys", "tempfile",
                   "unittest", "zlib", "__future__"}
        for p in self.scripts():
            for node in ast.walk(ast.parse(read(p), filename=p)):
                if isinstance(node, ast.Import):
                    for a in node.names:
                        self.assertIn(a.name.split(".")[0], allowed, "%s imports %s" % (p, a.name))
                elif isinstance(node, ast.ImportFrom) and node.module:
                    self.assertIn(node.module.split(".")[0], allowed, p)

    def test_help_exits_zero(self):
        for p in self.scripts():
            r = subprocess.run([sys.executable, p, "--help"], capture_output=True, timeout=60)
            self.assertEqual(r.returncode, 0, "%s --help failed" % p)
            self.assertIn(b"usage", r.stdout.lower())

    def test_scripts_are_documented(self):
        docs = "".join(read(p) for p in markdown_files() if "human-voice" not in p)
        for p in self.scripts():
            self.assertIn(os.path.basename(p), docs,
                          "%s is not mentioned in any doc" % os.path.basename(p))


class VendoredSkillTest(unittest.TestCase):
    def test_human_voice_linter_runs(self):
        linter = os.path.join(ROOT, "skills", "human-voice", "scripts",
                              "detect_ai_prose.py")
        self.assertTrue(os.path.isfile(linter), "the vendored linter is missing")
        r = subprocess.run([sys.executable, linter, "--quiet",
                            os.path.join(ROOT, "README.md")],
                           capture_output=True, timeout=120)
        self.assertIn(r.returncode, (0, 1), r.stderr.decode()[:200])
        self.assertTrue(r.stdout.strip(), "the linter printed no score")

    def test_vendored_provenance_is_recorded(self):
        text = read(os.path.join(ROOT, "skills", "human-voice", "VENDORED.md"))
        self.assertIn("Commit", text)
        self.assertTrue(re.search(r"`[0-9a-f]{40}`", text),
                        "VENDORED.md must pin an upstream commit")


class StarterKitTest(unittest.TestCase):
    def test_starter_files_exist(self):
        starter = os.path.join(SKILL_DIR, "assets", "starter")
        for name in ("main.tex", "refs.bib", "Makefile", "README.md",
                     "paper-ci.yml", os.path.join("figures", "plot.py")):
            self.assertTrue(os.path.exists(os.path.join(starter, name)), name)

    def test_starter_tex_is_anonymous_and_clean(self):
        """The skeleton must pass the checker it ships with."""
        sys.path.insert(0, SCRIPTS)
        import check_paper as cp
        starter = os.path.join(SKILL_DIR, "assets", "starter", "main.tex")
        src = cp.Source(starter)
        fatal = [f for f in cp.check_anonymity(src, False) + cp.check_hidden_text(src)
                 if f.severity == "fatal"]
        self.assertEqual(fatal, [], "the starter skeleton trips its own checker")

    def test_starter_plot_generates_at_column_width(self):
        text = read(os.path.join(SKILL_DIR, "assets", "starter", "figures", "plot.py"))
        self.assertIn("figsize=(3.25", text, "the example must be at final size")


class DocsTest(unittest.TestCase):
    def test_no_unresolved_placeholders_in_our_own_docs(self):
        """The skill tells authors to resolve placeholders; so must the repo."""
        pat = re.compile(r"\bTODO\b|\bFIXME\b|\[SOURCE NEEDED\]")
        bad = []
        for md in markdown_files():
            if "human-voice" in md or "examples" in md or "failure-modes" in md:
                continue
            text = read(md)
            for m in pat.finditer(text):
                line = text.count("\n", 0, m.start()) + 1
                # The checkers' own documentation quotes these markers on purpose.
                context = text[max(0, m.start() - 90):m.start() + 40]
                if any(w in context for w in ("placeholder", "marker", "flags", "reports",
                                              "Placeholder", "detects", "catches")):
                    continue
                bad.append("%s:%d" % (os.path.relpath(md, ROOT), line))
        self.assertEqual(bad, [], "unresolved placeholders in the repo's own docs")

    def test_readme_is_short_enough_to_read(self):
        lines = read(os.path.join(ROOT, "README.md")).count("\n")
        self.assertLess(lines, 170, "README is %d lines; keep the front door short" % lines)


if __name__ == "__main__":
    unittest.main(verbosity=2)
