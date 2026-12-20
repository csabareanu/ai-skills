"""Exercise the installed initializer against disposable project directories."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SKILL = Path(__file__).resolve().parents[1]
FORK = SKILL.parents[2]
SCRIPT = Path("scripts/init_blueprint.py")
STARTERS = {
    "project-plan.md", "build-plan.md",
    "context/ai-interaction.md", "context/coding-standards.md",
    "context/current-feature.md", "context/findings.md", "context/project-overview.md",
    "history/features/README.md", "history/fixes/README.md", "history/rollbacks/README.md",
    "README.md", "USAGE.md", "FORK.md", "LICENSE",
}


class OnboardTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.project = self.root / "early project"
        self.state = self.project / "blueprint"
        self.installed = self.project / ".agents/skills/onboard"
        self.installed.parent.mkdir(parents=True)
        self.installed.symlink_to(SKILL, target_is_directory=True)

    def invoke(self, *args, error=None):
        result = subprocess.run(
            [sys.executable, "-B", self.installed / SCRIPT, ".", *args],
            cwd=self.project, capture_output=True, text=True, timeout=5,
        )
        if error is None:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0, result.stdout)
            self.assertIn(error, result.stderr)
        return result.stdout

    def snapshot(self):
        return {p.relative_to(self.state).as_posix(): (p.read_bytes(), p.stat().st_mtime_ns)
                for p in self.state.rglob("*") if p.is_file()}

    def copied_skill(self):
        self.installed.unlink()
        module = self.installed / SCRIPT
        module.parent.mkdir(parents=True)
        shutil.copyfile(SKILL / SCRIPT, module)

    def test_linked_skill_preview_then_initialize(self):
        self.assertIn("would create", self.invoke("--dry-run"))
        self.assertFalse(self.state.exists())
        self.invoke()
        self.assertEqual(set(self.snapshot()), STARTERS)
        for name in STARTERS:
            self.assertEqual((self.state / name).read_bytes(), (FORK / name).read_bytes())
            self.assertFalse((self.state / name).samefile(FORK / name))
        self.assertFalse((self.project / "AGENTS.md").exists())

    def test_preserve_approved_plan_custom_state_and_archives_across_repeated_runs(self):
        for name in ("project-plan.md", "context/current-feature.md", "context/findings.md",
                     "history/features/01-first.md", "README.md", "notes.md"):
            path = self.state / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("custom " + name)
        (self.project / "AGENTS.md").write_text("local instructions")
        before = self.snapshot()
        report = self.invoke()
        self.assertIn("preserved", report)
        self.assertIn("created", report)
        after = self.snapshot()
        self.assertTrue(before.items() <= after.items())
        self.assertEqual(set(after), STARTERS | set(before))
        self.invoke()
        self.assertEqual(self.snapshot(), after)
        self.assertEqual((self.project / "AGENTS.md").read_text(), "local instructions")

    def test_copied_skill_needs_external_source_only_for_missing_state(self):
        self.copied_skill()
        self.invoke(error="--source")
        self.assertFalse(self.state.exists())
        self.invoke("--source", FORK)
        before = self.snapshot()
        self.invoke()
        self.assertEqual(self.snapshot(), before)
        (self.state / "USAGE.md").unlink()
        self.assertIn("skipped", self.invoke())

    def test_explicit_source_inventory_excludes_unrelated_history_and_context(self):
        source = self.root / "templates"
        shutil.copytree(FORK, source, ignore=shutil.ignore_patterns(".agents"))
        (source / "history/features/12-private.md").write_text("private")
        (source / "context/custom.md").write_text("custom")
        self.invoke("--source", source)
        self.assertEqual(set(self.snapshot()), STARTERS)

    def test_missing_required_source_fails_before_first_write(self):
        source = self.root / "templates"
        shutil.copytree(FORK, source, ignore=shutil.ignore_patterns(".agents"))
        (source / "history/rollbacks/README.md").unlink()
        self.invoke("--source", source, error="rollbacks/README.md")
        self.assertFalse(self.state.exists())

    def test_source_links_are_not_copied_or_followed(self):
        source = self.root / "templates"
        shutil.copytree(FORK, source, ignore=shutil.ignore_patterns(".agents"))
        file = source / "context/findings.md"
        file.unlink()
        file.symlink_to(FORK / "context/findings.md")
        self.invoke("--source", source, error="findings.md")
        self.assertFalse(self.state.exists())

    def test_directory_in_place_of_file_blocks_all_writes(self):
        conflict = self.state / "build-plan.md"
        conflict.mkdir(parents=True)
        self.invoke(error="build-plan.md")
        self.assertEqual(list(self.state.iterdir()), [conflict])
        self.assertFalse(list(conflict.iterdir()))

    def test_file_in_place_of_directory_blocks_all_writes(self):
        self.state.mkdir()
        conflict = self.state / "history"
        conflict.write_text("keep")
        self.invoke(error="history")
        self.assertEqual(list(self.state.iterdir()), [conflict])
        self.assertEqual(conflict.read_text(), "keep")

    def test_refuse_linked_state_including_nested_and_dangling_links(self):
        outside = self.root / "outside"
        outside.mkdir()
        for name in ("", "history/features", "context", "context/ai-interaction.md", "LICENSE"):
            with self.subTest(path=name):
                link = self.state / name
                link.parent.mkdir(parents=True, exist_ok=True)
                link.symlink_to(outside / "missing" if "." in name else outside)
                self.invoke(error="symlink")
                self.assertTrue(link.is_symlink())
                self.assertFalse(list(outside.iterdir()))
                self.assertFalse(self.snapshot())
                link.unlink()

    def test_defer_workflow_readme_for_migration(self):
        root_readme = self.project / "README.md"
        root_readme.write_text("# AI Coding Blueprint\nExisting workflow")
        self.invoke("--defer-readme")
        self.assertEqual(set(self.snapshot()), STARTERS - {"README.md"})
        root_readme.rename(self.state / "README.md")
        self.invoke()
        self.assertIn("Existing workflow", (self.state / "README.md").read_text())


if __name__ == "__main__":
    unittest.main()
