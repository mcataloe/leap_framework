"""Regression checks for pinned workspace onboarding."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/setup_workspace.py"


class WorkspaceSetupTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="leap-workspace-test-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.project = self.root / "project"
        self.project.mkdir()
        subprocess.run(["git", "init", "--quiet"], cwd=self.project, check=True)
        self.rules = self.project / "AGENTS.md"
        self.original_rules = b"# Project rules: preserve these instructions.\n"
        self.rules.write_bytes(self.original_rules)
        self.workspace = self.project / ".leap/workspace"

    def cli(self, channel="orchestrator session", project=None):
        return subprocess.run([
            sys.executable, "-B", str(SCRIPT), "--project", str(project or self.project),
            "--ref", "HEAD", "--tracker", "https://github.com/example/project/issues",
            "--decision-channel", channel,
        ], cwd=self.root, capture_output=True, text=True)

    def test_installs_pinned_onboarding_and_preserves_project_rules(self):
        result = self.cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        config = json.loads((self.workspace / "workspace.json").read_text(encoding="utf-8"))
        pin = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
        self.assertEqual(config["framework"]["commit"], pin)
        self.assertEqual(config["project_rules"], "AGENTS.md")
        self.assertEqual(config["tracker"], "https://github.com/example/project/issues")
        self.assertEqual(config["decision_channel"], "orchestrator session")
        self.assertEqual(self.rules.read_bytes(), self.original_rules)
        self.assertTrue((self.workspace / "ORCHESTRATOR.md").is_file())
        self.assertTrue((self.workspace / "ARCHITECT.md").is_file())
        reference = "docs/agent-orchestration.md"
        pinned_bytes = subprocess.check_output(["git", "show", f"{pin}:{reference}"], cwd=ROOT)
        self.assertEqual((self.workspace / "framework" / reference).read_bytes(), pinned_bytes)
        self.assertFalse((self.workspace / "framework/tests").exists())
        original = (self.workspace / "workspace.json").read_bytes()
        again = self.cli()
        self.assertEqual(again.returncode, 0, again.stderr)
        self.assertIn("Verified existing workspace", again.stdout)
        changed = self.cli("different decision channel")
        self.assertEqual(changed.returncode, 1)
        self.assertIn("existing workspace differs", changed.stderr)
        self.assertEqual((self.workspace / "workspace.json").read_bytes(), original)

    def test_missing_project_rules_stops_without_creating_workspace(self):
        self.rules.unlink()
        result = self.cli()
        self.assertEqual(result.returncode, 1)
        self.assertIn("missing regular project rules file", result.stderr)
        self.assertFalse(self.workspace.parent.exists())

    def test_rejects_linked_workspace_parent(self):
        outside = self.root / "outside"
        outside.mkdir()
        try:
            self.workspace.parent.symlink_to(outside, target_is_directory=True)
        except OSError as error:
            self.skipTest(f"symlinks unavailable: {error}")
        result = self.cli()
        self.assertEqual(result.returncode, 1)
        self.assertIn("workspace path includes a symlink", result.stderr)
        self.assertEqual(list(outside.iterdir()), [])
