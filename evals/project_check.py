"""Local checks only. Run with python evals/project_check.py."""
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ProjectTests(unittest.TestCase):
    def test_lightweight(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf8")
        self.assertLessEqual(len(skill.split()), 420)
        self.assertIn("references/field-guide.md", skill)
        cases = json.loads((ROOT / "evals/project.json").read_text(encoding="utf8"))
        self.assertEqual(len(cases), 12)
        self.assertEqual(len(dict(cases)), len(cases))

    def test_discovery_and_docs(self):
        import re
        cases = json.loads((ROOT / "evals/discovery.json").read_text(encoding="utf8"))
        self.assertEqual(len(cases), len(dict(cases)))
        self.assertEqual(len(cases), 10)
        for filename in ("SKILL.md", "README.md", "README.zh-CN.md"):
            page = (ROOT / filename).read_text(encoding="utf8")
            for link in re.findall(r"\]\(([^)]+)\)", page):
                if not link.startswith("https://"):
                    self.assertTrue((ROOT / link).is_file(), link)

    @unittest.skipUnless(shutil.which("git"), "Git unavailable")
    def test_recover_baseline_without_overwriting_edits(self):
        with tempfile.TemporaryDirectory() as folder:
            def git(*args):
                return subprocess.check_output(
                    ["git", "-c", "user.name=Example", "-c", "user.email=test@example.invalid",
                     "-c", "commit.gpgsign=false", "-c", "core.autocrlf=false",
                     "-c", "core.hooksPath=disabled-hooks", *args], cwd=folder)
            git("init", "-q")
            src = Path(folder, "main.c")
            good = b"void loop(void) { buzzer(button()); }\n"
            src.write_bytes(good)
            git("add", "main.c")
            git("commit", "-qm", "Save working button")
            src.write_bytes(b"void loop(void) { display(); }\n")
            self.assertEqual(git("show", "HEAD:main.c"), good)
            self.assertNotEqual(src.read_bytes(), good)


if __name__ == "__main__":
    unittest.main()
