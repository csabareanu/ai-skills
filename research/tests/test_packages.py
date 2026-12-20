"""Portable package and runnable tutorial checks, using standard library only."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

FAMILY = Path(__file__).resolve().parents[1]
SKILLS = FAMILY / ".agents/skills"


class Packages(unittest.TestCase):
    def test_isolated_helpers(self):
        for skill in SKILLS.iterdir():
            with self.subTest(skill=skill.name):
                for script in (skill / "scripts").glob("*.py"):
                    subprocess.run([sys.executable, "-IBS", script, "--help"],
                                   cwd=skill, check=True, capture_output=True)
        for skill in ("experiment", "train"):
            plan = json.loads((SKILLS / skill / "assets/plan.json").read_text())
            self.assertEqual(plan, json.loads((SKILLS / "experiment/assets/plan.json").read_text()))

    def test_document_links(self):
        for doc in FAMILY.rglob("*.md"):
            text = doc.read_text()
            prose = re.sub(r"^```.*?^```", "", text, flags=re.M | re.S)
            for url in re.findall(r"\]\(([^ )]+)\)", prose):
                if "://" in url:
                    continue
                path, _, anchor = url.partition("#")
                target = (doc.parent / path).resolve() if path else doc
                self.assertTrue(target.is_file(), f"{doc} -> {url}")
                if doc.is_relative_to(SKILLS):
                    package = SKILLS / doc.relative_to(SKILLS).parts[0]
                    self.assertTrue(target.is_relative_to(package), url)
                if anchor:
                    headings = re.findall("^#+ (.+)$", target.read_text(), re.M)
                    anchors = [re.sub(r"[^a-z0-9 -]", "", h.lower()).replace(" ", "-")
                               for h in headings]
                    self.assertIn(anchor, anchors, url)

    def test_shell_walkthrough(self):
        chapter = (FAMILY / "TUTORIAL.md").read_text().split("## 2. ")[1].split("## 3. ")[0]
        commands = re.findall(r"^```bash\n(.*?)^```", chapter, re.S | re.M)
        with tempfile.TemporaryDirectory() as temp:
            p = subprocess.run(["bash", "-eu", "-c", "\n".join(commands)],
                               cwd=FAMILY.parent, env=dict(os.environ, TMPDIR=temp),
                               capture_output=True, text=True, timeout=15)
            self.assertEqual(p.returncode, 0, p.stderr)
            index, = Path(temp).glob("*/research/index.md")
            self.assertIn("Area pilot", index.read_text())
            self.assertIn("RUN-0001/manifest.json · completed", index.read_text())
