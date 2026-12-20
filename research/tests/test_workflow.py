"""Integration tests in disposable consuming projects, with real subprocesses."""
import hashlib
import json
from pathlib import Path
import shutil
import signal
import time
import subprocess
import sys
import tempfile
import unittest

FAMILY = Path(__file__).resolve().parents[1]
SKILLS = FAMILY / ".agents/skills"
FIXTURES = FAMILY / "tests/fixtures"
EXP = "EXP-0001-pilot"
RUN = "RUN-0001"
TOOLS = {"protocol": "experiment", "run": "train", "inventory": "evaluate", "index": "research-log"}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Project(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.state = self.root / "research"
        self.exp = self.state / "experiments" / EXP
        self.protocol = self.exp / "protocols/v001"
        self.run_dir = self.exp / "runs" / RUN
        self.out = self.state / "artifacts" / EXP / RUN
        self.scripts = SKILLS
        (self.root / "spec.md").write_text("# Pilot\nEstimate an area by sampling.\n")
        (self.root / "job.py").write_text("print('no output')\n")
        self.plan = {
            "kind": "exploratory", "wall_seconds": 30, "max_runs": 1,
            "max_retries": 1, "inputs": ["job.py"],
            "runs": {RUN: {"command": [sys.executable, "job.py"],
                           "config": {"seed": 17, "samples": 1000}}}
        }

    def tool(self, tool, *args, error=None):
        path = self.scripts / TOOLS[tool] / "scripts" / (tool + ".py")
        p = subprocess.run([sys.executable, "-B", path, *args], cwd=self.root,
                           capture_output=True, text=True, timeout=12)
        if error is None:
            self.assertEqual(p.returncode, 0, p.stderr + p.stdout)
        else:
            self.assertNotEqual(p.returncode, 0, p.stdout)
            self.assertIn(error, p.stderr + p.stdout)
        return p.stdout

    def freeze(self, version="v001", **kw):
        (self.root / "plan.json").write_text(json.dumps(self.plan))
        return self.tool("protocol", "freeze", EXP, version, "spec.md", "plan.json", **kw)

    def test_workspace_and_immutable_protocol(self):
        self.tool("protocol", "init", "--dry-run")
        self.assertFalse(self.state.exists())
        self.tool("protocol", "init")
        self.assertEqual((self.state / ".gitignore").read_text().splitlines()[0], "*")
        self.tool("protocol", "init", error="exists")
        self.freeze()
        original = sha(self.protocol / "spec.md")
        (self.root / "spec.md").write_text("changed")
        self.freeze(error="exists")
        self.freeze("v002")
        self.assertEqual(sha(self.protocol / "spec.md"), original)
        self.assertNotEqual(sha(self.exp / "protocols/v002/spec.md"), original)
        self.tool("protocol", "freeze", "../bad", "v003", "spec.md", "plan.json", error="ID")

    def test_unowned_state_and_invalid_plan(self):
        self.state.mkdir()
        self.tool("protocol", "init", error="exists")
        self.freeze(error="workspace")
        self.state.rmdir()
        self.tool("protocol", "init", "--track-metadata")
        self.assertIn("/artifacts/", (self.state / ".gitignore").read_text())
        self.plan["wall_seconds"] = -1
        self.freeze(error="wall_seconds")
        self.assertFalse(self.protocol.exists())
        (self.state / "research.json").write_text('{"schema":999}')
        self.freeze(error="workspace")

    def prepare(self, action=None):
        shutil.copy(FIXTURES / "job.py", self.root)
        self.plan["runs"][RUN]["config"]["action"] = action
        self.tool("protocol", "init")
        self.freeze()

    def launch(self, *args, run=RUN, **kw):
        return self.tool("run", EXP, "v001", run, "--execute",
                         sha(self.protocol / "protocol.json"), *args, **kw)

    def manifest(self):
        return json.loads((self.run_dir / "manifest.json").read_text())

    def test_simulation_and_duplicate(self):
        self.prepare()
        self.tool("run", EXP, "v001", RUN)
        self.assertFalse(self.run_dir.exists())
        self.launch()
        m = self.manifest()
        self.assertEqual(m["status"], "completed")
        self.assertAlmostEqual(m["attempts"][0]["metrics"]["area"], 3.14, delta=0.2)
        self.launch(error="completed")
        self.assertEqual(len(self.manifest()["attempts"]), 1)

    def test_resume_and_drift(self):
        self.prepare("interrupt")
        self.launch(error="interrupted")
        checkpoint = self.out / "001/checkpoint.bin"
        digest = sha(checkpoint)
        checkpoint.write_text("0")
        self.launch("--resume", digest, error="checkpoint")
        checkpoint.write_text("41")
        job = self.root / "job.py"
        job.write_text(job.read_text() + "# drift")
        self.launch("--resume", digest, error="drift")
        shutil.copy(FIXTURES / "job.py", self.root)
        self.launch("--resume", digest)
        attempts = self.manifest()["attempts"]
        self.assertEqual([a["status"] for a in attempts], ["interrupted", "completed"])
        self.assertEqual(attempts[1]["metrics"]["steps"], 42)

    def test_memory_failure_and_retry_limit(self):
        self.prepare("oom")
        self.launch(error="failed")
        self.launch("--retry", error="failed")
        self.launch("--retry", error="retry limit")
        self.assertIn("SIMULATED CUDA", (self.out / "001/output.log").read_text())
        self.assertEqual(len(self.manifest()["attempts"]), 2)

    def test_shared_time_limit(self):
        self.plan.update(wall_seconds=1, max_runs=2)
        self.plan["runs"]["RUN-0002"] = dict(self.plan["runs"][RUN])
        self.prepare("stall")
        self.launch(error="budget-exhausted")
        self.launch(run="RUN-0002", error="budget-exhausted")
        self.assertFalse((self.exp / "runs/RUN-0002").exists())

    def test_invalid_result(self):
        self.prepare("nan")
        self.launch(error="failed")
        self.assertIn("metrics", self.manifest()["attempts"][0]["reason"])

    def test_frozen_plan_drift(self):
        self.prepare()
        (self.protocol / "plan.json").write_text("{}")
        self.launch(error="drift")
        self.assertFalse(self.run_dir.exists())

    def test_inventory_leakage_and_missing_evidence(self):
        self.prepare()
        self.launch()
        before = sha(self.run_dir / "manifest.json")
        splits = self.root / "splits.json"
        splits.write_text('{"train":["deal1"],"test":["deal1","deal2"]}')
        self.tool("inventory", EXP, "v001", "--groups", splits, error="overlap")
        splits.write_text('{"train":["deal1"],"test":["deal2"]}')
        self.assertIn("area", self.tool("inventory", EXP, "v001", "--groups", splits))
        (self.out / "001/result.json").write_text("{}")
        self.tool("inventory", EXP, "v001", error="result")
        self.assertEqual(sha(self.run_dir / "manifest.json"), before)

    def test_resumption_and_corrections(self):
        self.prepare()
        self.launch()
        log = self.state / "log/2025"
        log.mkdir(parents=True)
        old = log / "2025-01-02-area.md"
        old.write_text("# Area estimate\n\nTopics: geometry\n")
        update = log / "2025-06-05-area.md"
        update.write_text("# Correction\n\nCorrects [old](2025-01-02-area.md)\n")
        original = sha(old)
        self.assertIn("Correction", self.tool("index"))
        index = self.state / "index.md"
        self.assertFalse(index.exists())
        self.tool("index", "--write")
        self.assertIn("2025-01-02-area.md", index.read_text())
        self.assertIn(RUN, index.read_text())
        self.assertEqual(sha(old), original)
        index.write_text("Personal notes")
        self.tool("index", "--write", error="handwritten")
        self.assertEqual(index.read_text(), "Personal notes")
        update.write_text("# Bad link\n[old](missing.md)")
        self.tool("index", error="missing.md")

    def test_games(self):
        shutil.copy(FIXTURES / "games.py", self.root)
        self.plan.update(max_runs=3, inputs=["games.py"])
        for i, (game, hidden) in enumerate([("whist", 0), ("whist", 5), ("bandit", 0)], 1):
            self.plan["runs"][f"RUN-{i:04}"] = {
                "command": [sys.executable, "games.py"],
                "config": {"seed": 17, "game": game, "hidden": hidden}}
        (self.root / "spec.md").write_text("Smoke test two bidding predictors and one bandit.")
        self.tool("protocol", "init")
        self.freeze()
        for name in self.plan["runs"]:
            self.launch(run=name)
        self.tool("inventory", EXP, "v001")
        outputs = self.out.parent
        labels = []
        for name in [RUN, "RUN-0002"]:
            values = json.loads((outputs / name / "001/predictions.json").read_text())
            self.assertEqual(len(values), 300)
            labels.append([y for p, y in values])
        self.assertEqual(*labels)
        metrics = json.loads((outputs / "RUN-0003/001/result.json").read_text())["metrics"]
        self.assertEqual(metrics["constant"], 1.)
        self.assertEqual(metrics["alternating"], .5)
        self.assertLess(metrics["biased_random"], .5)

    def test_symlink_and_copy_installations(self):
        for style in ["link", "copy"]:
            dest = self.root / style
            dest.mkdir()
            for skill in TOOLS.values():
                if style == "link":
                    (dest / skill).symlink_to(SKILLS / skill)
                else:
                    shutil.copytree(SKILLS / skill, dest / skill)
            self.scripts = dest
            for tool in TOOLS:
                self.tool(tool, "--help")
            if style == "link":
                self.prepare()
                self.launch()
            else:
                self.tool("inventory", EXP, "v001")
                self.tool("index", "--write")

    def test_symlink_escape(self):
        self.prepare()
        target = self.root / "unrelated"
        target.mkdir()
        (self.state / "artifacts").symlink_to(target)
        self.launch(error="symlink")
        self.assertEqual(list(target.iterdir()), [])

    def test_negative_result_is_complete(self):
        shutil.copy(FIXTURES / "games.py", self.root)
        self.plan.update(max_runs=2, inputs=["games.py"])
        for i, hidden in enumerate([0, 5], 1):
            self.plan["runs"][f"RUN-{i:04}"] = {
                "command": [sys.executable, "games.py"],
                "config": {"seed": 1, "game": "whist", "hidden": hidden}}
        (self.root / "spec.md").write_text("Compare log loss on common deals.")
        self.tool("protocol", "init")
        self.freeze()
        losses = []
        for name in self.plan["runs"]:
            self.launch(run=name)
            path = self.exp / "runs" / name / "manifest.json"
            record = json.loads(path.read_text())
            self.assertEqual(record["status"], "completed")
            losses.append(record["attempts"][0]["metrics"]["log_loss"])
        self.assertGreater(losses[1], losses[0])
        self.launch("--retry", run="RUN-0002", error="completed")

    def test_ctrl_c_and_exclusive_execution(self):
        self.prepare("signal")
        cmd = [sys.executable, "-B", self.scripts / "train/scripts/run.py",
               EXP, "v001", RUN, "--execute", sha(self.protocol / "protocol.json")]
        with subprocess.Popen(cmd, cwd=self.root, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE, text=True) as job:
            try:
                checkpoint = self.out / "001/checkpoint.bin"
                for _ in range(100):
                    if checkpoint.exists() or job.poll() is not None:
                        break
                    time.sleep(.025)
                self.assertTrue(checkpoint.exists())
                self.launch(error="temporarily unavailable")
                job.send_signal(signal.SIGINT)
                stdout, stderr = job.communicate(timeout=5)
                self.assertNotEqual(job.returncode, 0)
                self.assertIn("interrupted", stdout + stderr)
            finally:
                if job.poll() is None:
                    job.send_signal(signal.SIGINT)
        self.launch("--resume", sha(checkpoint))
        self.assertEqual(self.manifest()["attempts"][-1]["metrics"], {"steps": 42})

    def test_inconsistent_attempt_status_cannot_retry(self):
        self.prepare()
        self.launch()
        m = self.manifest()
        m["status"] = "failed"
        (self.run_dir / "manifest.json").write_text(json.dumps(m))
        self.launch("--retry", error="inconsistent")
        self.assertFalse((self.out / "002").exists())

    def test_do_not_mix_input_snapshots(self):
        self.plan["max_runs"] = 2
        self.plan["runs"]["RUN-0002"] = dict(self.plan["runs"][RUN])
        self.prepare()
        self.launch()
        with (self.root / "job.py").open("a") as source:
            source.write("# different source snapshot")
        self.launch(run="RUN-0002", error="input drift")
