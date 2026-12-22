import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent


class Checker(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(dir=HERE)
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / 'repo'
        self.root.mkdir()
        self.doc = self.root / 'README.md'

    def run_cli(self, status, *args):
        result = subprocess.run([sys.executable, HERE.parent / 'tools' / 'check_docs.py', self.root, *args],
                                capture_output=True, text=True, timeout=5)
        self.assertEqual(result.returncode, status, result.stdout + result.stderr)
        self.assertNotIn('Traceback', result.stderr)
        return result.stdout + result.stderr

    def test_valid(self):
        sub = self.root / 'docs'
        sub.mkdir()
        (self.root / 'a b(1).png').touch()
        (sub / 'guide.MD').write_text(
            '[pic](../a%20b(1).png?raw=true#x) [dir](/docs/) [anchor](#x)\n'
            '[id]: <../a b(1).png> "title"\n[web](https://example.invalid)\n'
            '`[sample](missing)`\n~~~md\n[x](missing)\n~~~\n')
        self.assertIn('1 Markdown files; 0 findings', self.run_cli(0))

    def test_boundary(self):
        other = self.root.parent / 'other.md'
        other.write_text('[hidden](never-read)')
        (self.root / 'alias.md').symlink_to(other)
        (self.root / 'jump').symlink_to(self.root.parent)
        self.doc.write_text('[x](../other.md)\n[id]: %2E%2E/other.md\n'
                            '[x](alias.md) [x](jump/other.md)')
        report = self.run_cli(1)
        self.assertEqual(report.count('outside root'), 2)
        self.assertIn('1 Markdown files; 4 findings', report)
        self.assertNotIn('never-read', report)

    def test_retired(self):
        retired = self.root.parent / 'list.txt'
        retired.write_text('fictional-orbit/old-moon\n')
        self.doc.write_text('https://github.com/Fictional-Orbit/OLD-MOON/issues/2\n'
                            'ssh://github.com/fictional-orbit/old-moon.git\n'
                            'fictional-orbit/old-moon#1\n'
                            'https://github.com/fictional-orbit/old-moon-new\n'
                            'https://example.invalid/fictional-orbit/old-moon\n')
        self.run_cli(0)
        report = self.run_cli(1, '--retired', retired)
        self.assertEqual(report.count('retired'), 3)
        retired.write_text('not-a-pair')
        self.assertIn('owner/repo', self.run_cli(2, '--retired', retired))

    def test_missing(self):
        self.doc.write_text('[ok](README.md)\n![image](missing.png)')
        self.assertIn('README.md:2: broken', self.run_cli(1))

class Catalogue(unittest.TestCase):
    def test_checkout(self):
        root = HERE.parent
        result = subprocess.run([sys.executable, root / 'tools/check_docs.py', root],
                                capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
