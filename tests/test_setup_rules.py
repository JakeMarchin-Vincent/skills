"""The starter rules install safely and never go live with blanks in them."""
import pathlib
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL = next(ROOT.glob("**/skills/setup-mastery"))


class StarterRules(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = pathlib.Path(tmp.name).resolve()
        self.rules = self.home / "rules"
        self.rules.mkdir()
        for f in (SKILL / "assets/rules").glob("*.md"):
            (self.rules / f.name).write_text(f.read_text(encoding="utf-8"), encoding="utf-8")
        self.target = self.home / ".claude/CLAUDE.md"
        self.target.parent.mkdir()
        self.target.write_text("old rules\n")

    def run_it(self, *args):
        return subprocess.run([sys.executable, SKILL / "scripts/install_rules.py", "--home", self.home, "--rules", self.rules,
                               "--computer", "laptop", *args], capture_output=True, text=True)

    def fill(self):
        for f in self.rules.glob("*.md"):
            f.write_text(re.sub(r"\[\[.+?\]\]", "filled", f.read_text()))

    def test_blanks_stop_it(self):
        r = self.run_it("--apply")
        self.assertEqual(r.returncode, 1)
        self.assertIn("[[your name]]", r.stdout)
        self.assertEqual(self.target.read_text(), "old rules\n")

    def test_shows_then_switches_with_backup(self):
        self.fill()
        self.assertIn("Nothing changed", self.run_it().stdout)
        self.assertEqual(self.target.read_text(), "old rules\n")
        self.run_it("--apply")
        self.assertEqual(self.target.read_text(), "@~/rules/shared.md\n@~/rules/laptop.md\n")
        self.assertEqual([p.read_text() for p in self.target.parent.glob("CLAUDE.md.before-shared-*")], ["old rules\n"])
        self.assertIn("Already", self.run_it("--apply").stdout)


if __name__ == "__main__":
    unittest.main()
