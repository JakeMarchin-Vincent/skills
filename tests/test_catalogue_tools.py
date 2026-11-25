"""Unit checks for the catalogue linter and private-string gate."""

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import lint_skills  # noqa: E402
import private_strings  # noqa: E402


class PrivateStringGateTest(unittest.TestCase):
    # Test inputs are split so the gate does not flag this file itself.
    def scan_text(self, text, names=()):
        with tempfile.NamedTemporaryFile("w", suffix=".md", dir=ROOT, delete=False) as handle:
            handle.write(text)
        rel = Path(handle.name).relative_to(ROOT).as_posix()
        try:
            return private_strings.scan([rel], list(names))
        finally:
            Path(handle.name).unlink()

    def test_flags_public_ip_but_not_documentation_or_loopback(self):
        self.assertTrue(self.scan_text("server 8.8." + "4.4 here"))
        self.assertFalse(self.scan_text("docs 203.0.113.7 and 127.0.0.1"))
        self.assertFalse(self.scan_text("version 1.2.300.4"))

    def test_flags_real_email_but_not_example(self):
        self.assertTrue(self.scan_text("mail someone@" + "gmail.com"))
        self.assertFalse(self.scan_text("mail someone@example.com"))

    def test_flags_home_paths(self):
        self.assertTrue(self.scan_text("cd /ho" + "me/alice/code"))
        self.assertFalse(self.scan_text("cd /home/<you>/code"))

    def test_private_name_is_masked(self):
        hits = self.scan_text("We built this for Acme Widgets.", ["Acme Widgets"])
        self.assertEqual(len(hits), 1)
        self.assertNotIn("Acme", hits[0])


class LinterTest(unittest.TestCase):
    def test_frontmatter_reads_nested_metadata(self):
        meta, body = lint_skills.frontmatter(
            '---\nname: a-b\ndescription: Use when x.\nmetadata:\n  author: "J"\n  org: "E"\n---\n\n# A\n')
        self.assertEqual(meta["name"], "a-b")
        self.assertEqual(meta["metadata"], {"author": "J", "org": "E"})
        self.assertIn("# A", body)

    def test_repository_passes_lint(self):
        self.assertEqual(lint_skills.main(), 0)

    def test_skill_names_unique_for_hermes_short_install(self):
        names = [p.parent.name for p in ROOT.glob("jakemvy-*/skills/*/SKILL.md")]
        self.assertEqual(len(names), len(set(names)))
        self.assertIn("aus-business-finder-mv", names)
        self.assertIn("dusk-outreach-sequencing", names)


if __name__ == "__main__":
    unittest.main()
