"""Regression checks for the leap-orchestrator Skill's preflight: it finds the companion or refuses, and only reads."""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from test_setup_repos import framework_fixture, git, snapshot

ROOT = Path(__file__).resolve().parents[1]
PREFLIGHT = "skills/leap-orchestrator/scripts/preflight.py"


class OrchestratorPreflightTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        shared = tempfile.TemporaryDirectory(prefix="leap-preflight-shared-")
        cls.addClassCleanup(shared.cleanup)
        cls.original = Path(shared.name) / "framework"
        cls.commit = framework_fixture(cls.original)

    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="leap-preflight-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.project = self.root / "project"
        self.project.mkdir()
        git(self.project, "init", "--quiet")
        git(self.project, "remote", "add", "origin", "https://example.com/team/project.git")
        (self.project / "README.md").write_text("project\n")
        git(self.project, "add", "README.md")
        git(self.project, "commit", "--quiet", "-m", "Start")
        self.companion = self.root / "project-companion"

    def setup_repos(self, *args):
        result = subprocess.run([sys.executable, "-B", str(self.original / "scripts/setup_repos.py"), *map(str, args)],
                                cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def create(self, path=None):
        path = path or self.companion
        self.setup_repos("companion", "--path", path, "--ref", self.commit, "--project", self.project, "--owner", "Test")
        return path

    def preflight(self, *args, cwd, ok=True):
        """Run the preflight from the committed fixture, and prove it wrote nothing anywhere under the test root."""
        script = self.original / PREFLIGHT
        before = snapshot(self.root)
        result = subprocess.run([sys.executable, "-B", str(script), "--json", *map(str, args)],
                                cwd=cwd, capture_output=True, text=True, env={"PATH": "/usr/bin:/bin", "HOME": str(self.root)})
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        self.assertEqual(snapshot(self.root), before, "the preflight wrote a file")
        return json.loads(result.stdout)

    def test_starts_in_the_companion_and_lists_what_is_still_tbd(self):
        self.create()
        found = self.preflight(cwd=self.companion / "dossiers")
        self.assertEqual(Path(found["companion"]), self.companion)
        self.assertEqual(found["found"], "started in the companion")
        self.assertTrue(found["state_ready"])
        self.assertEqual(found["projects"], [str(self.project)])
        for key in ("tracker", "closeout-record-dir", "closeout-record-content", "closeout-record-timing"):
            self.assertIn(key, found["unset"])
        self.assertTrue((self.companion / ".leap/framework" / PREFLIGHT).is_file())
        self.assertEqual(git(self.project, "status", "--porcelain"), "")

    def test_finds_the_companion_from_the_project_and_from_its_worktree(self):
        self.create()
        found = self.preflight(cwd=self.project)
        self.assertEqual(Path(found["companion"]), self.companion)
        self.assertEqual(found["identity"], "example.com/team/project")
        # Without a remote, the companion's recorded checkout path still matches a worktree of it.
        git(self.project, "remote", "remove", "origin")
        git(self.project, "worktree", "add", "--quiet", str(self.root / "project-wt"), "-b", "ITEM-1-lane")
        found = self.preflight(cwd=self.root / "project-wt")
        self.assertEqual(Path(found["companion"]), self.companion)
        self.assertEqual(found["identity"], "project-wt (local only)")

    def test_finds_the_companion_from_a_worktree_kept_elsewhere(self):
        self.create()
        worktree = self.root / "worktrees/ITEM-2"
        git(self.project, "worktree", "add", "--quiet", str(worktree), "-b", "ITEM-2-lane")
        self.assertEqual(self.preflight(cwd=worktree)["companion"], str(self.companion))

    def test_finds_a_companion_elsewhere_through_the_personal_repository(self):
        elsewhere = self.create(self.root / "elsewhere/project-companion")
        personal = self.root / "personal"
        self.setup_repos("personal", "--path", personal, "--ref", self.commit)
        index = personal / "companions.md"
        index.write_text(index.read_text() + f"| project | `{elsewhere}` | `example.com/team/project` |\n")
        found = self.preflight("--personal", personal, cwd=self.project)
        self.assertEqual(Path(found["companion"]), elsewhere)
        self.assertEqual(found["found"], "the personal repository's companions.md")

    def test_refuses_without_leap_and_says_how_to_set_it_up(self):
        bare = self.root / "no-leap"
        bare.mkdir()
        refused = self.preflight(cwd=bare, ok=False)["refused"]
        self.assertIn("neither a LEAP companion nor a project checkout", refused)
        self.assertIn("setup_repos.py companion", refused)
        refused = self.preflight(cwd=self.project, ok=False)["refused"]
        self.assertIn("No LEAP companion lists the project example.com/team/project", refused)
        self.assertIn("writes nothing into the project", refused)

    def test_refuses_a_companion_without_the_orchestrator_or_its_bindings(self):
        self.create()
        (self.companion / "orchestration/bindings.md").unlink()
        refused = self.preflight(cwd=self.companion, ok=False)["refused"]
        self.assertIn("bindings.md is missing", refused)
        self.assertIn("setup_repos.py orchestration", refused)
        shutil.rmtree(self.companion / ".leap/framework/skills/leap-orchestrator")
        refused = self.preflight(cwd=self.companion, ok=False)["refused"]
        self.assertIn("predates the orchestrator", refused)
        self.assertIn("update --repo", refused)

    def test_refuses_a_personal_repository_and_an_ambiguous_project(self):
        personal = self.root / "personal"
        self.setup_repos("personal", "--path", personal, "--ref", self.commit)
        self.assertIn("LEAP personal repository", self.preflight(cwd=personal, ok=False)["refused"])
        self.create()
        self.create(self.root / "project-companion-2")
        self.assertIn("Several companions", self.preflight(cwd=self.project, ok=False)["refused"])
        found = self.preflight("--companion", self.companion, cwd=self.project)
        self.assertEqual(found["found"], "named with --companion")


if __name__ == "__main__":
    unittest.main()
