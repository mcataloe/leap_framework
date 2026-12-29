"""Regression checks for orchestrator workspaces: in the companion since 0.19.0, never in the project."""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/setup_workspace.py"
sys.path.insert(0, str(ROOT / "scripts"))

from setup_workspace import workspace_files  # noqa: E402


def snapshot(folder):
    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob("*")
            if p.is_file() and ".git" not in p.relative_to(folder).parts}


class WorkspaceSetupTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="leap-workspace-test-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.project = self.root / "project"
        self.project.mkdir()
        subprocess.run(["git", "init", "--quiet"], cwd=self.project, check=True)
        self.rules = self.project / "AGENTS.md"
        self.original_rules = b"# Project rules: preserve these instructions.\n"
        self.rules.write_bytes(self.original_rules)
        self.workspace = self.project / ".leap/workspace"

    def cli(self, channel="orchestrator session", project=None, *, script=SCRIPT, ref="HEAD"):
        return subprocess.run([
            sys.executable, "-B", str(script), "--project", str(project or self.project),
            "--ref", ref, "--tracker", "https://github.com/example/project/issues",
            "--decision-channel", channel,
        ], cwd=self.root, capture_output=True, text=True)

    def run_tool(self, script, *args):
        result = subprocess.run(
            [sys.executable, "-B", str(script), *map(str, args)],
            cwd=self.root, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return result.stdout.strip()

    def commit_fixture(self, checkout, message):
        subprocess.run(["git", "add", "--all"], cwd=checkout, check=True)
        subprocess.run([
            "git", "-c", "user.name=LEAP test", "-c", "user.email=leap@example.invalid",
            "-c", "commit.gpgsign=false", "commit", "--quiet", "-m", message,
        ], cwd=checkout, check=True)
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=checkout, text=True).strip()

    def earlier_workspace(self, channel="orchestrator session"):
        """Lay out the workspace an earlier LEAP version created in the project."""
        files = workspace_files(ROOT, "HEAD", "AGENTS.md", "https://github.com/example/project/issues", channel)
        for relative, content in files.items():
            path = self.workspace / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)

    def test_refuses_to_create_a_workspace_in_the_project(self):
        before = snapshot(self.project)
        result = self.cli()
        self.assertEqual(result.returncode, 1)
        self.assertIn("companion repository", result.stderr)
        self.assertIn("nothing was written", result.stderr)
        self.assertIn("setup_repos.py orchestration", result.stderr)
        self.assertEqual(snapshot(self.project), before)
        self.assertFalse((self.project / ".leap").exists())

    def test_verifies_a_workspace_an_earlier_version_created_and_leaves_it_in_place(self):
        self.earlier_workspace()
        handoff = self.project / ".leap/handoffs/example.md"
        handoff.parent.mkdir()
        handoff.write_bytes(b"# Existing project handoff\n")
        before = snapshot(self.project)
        again = self.cli()
        self.assertEqual(again.returncode, 0, again.stderr)
        self.assertIn("Verified existing workspace", again.stdout)
        self.assertIn("history", again.stdout)
        changed = self.cli("different decision channel")
        self.assertEqual(changed.returncode, 1)
        self.assertIn("existing workspace differs", changed.stderr)
        self.assertEqual(snapshot(self.project), before)
        self.assertEqual(self.rules.read_bytes(), self.original_rules)

    def test_candidate_companion_pin_upgrades_to_release_and_rolls_back(self):
        # Rehearse against a scratch Framework repository, a project and its companion.
        framework = self.root / "framework"
        shutil.copytree(ROOT, framework, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        subprocess.run(["git", "init", "--quiet"], cwd=framework, check=True)
        self.commit_fixture(framework, "Fixture")
        release = framework / "scripts/release.py"
        repos = framework / "scripts/setup_repos.py"
        packager = framework / "scripts/package_leap.py"
        candidate_version = self.run_tool(release, "current")
        if "-candidate." not in candidate_version:
            candidate_version = self.run_tool(release, "candidate", "--next", "patch")
        self.assertEqual(self.run_tool(release, "tag"), "")
        self.run_tool(release, "check")

        changelog = framework / "CHANGELOG.md"
        intro, heading, sections = changelog.read_text(encoding="utf-8").partition("\n## ")
        self.assertTrue(heading)
        changelog.write_text(
            intro + "\n## Unreleased - Workspace lifecycle test\n\nSynthetic release notes.\n\nTo upgrade: nothing to do.\n"
            + heading + sections, encoding="utf-8",
        )
        candidate_commit = self.commit_fixture(framework, "Candidate fixture")

        # A project that already has history from an earlier version keeps it untouched.
        handoff = self.project / ".leap/handoffs/example.md"
        handoff.parent.mkdir(parents=True)
        handoff.write_bytes(b"# Existing project handoff\n")
        project_before = snapshot(self.project)

        companion = self.root / "project-companion"
        self.run_tool(repos, "companion", "--path", companion, "--ref", candidate_commit,
                      "--source", framework, "--project", self.project, "--owner", "Test")
        lock = json.loads((companion / ".leap/lock.json").read_bytes())
        self.assertEqual(lock["framework"]["commit"], candidate_commit)
        self.assertEqual(lock["framework"]["version"], candidate_version)
        self.assertTrue((companion / "orchestration/bindings.md").is_file())
        self.assertIn("PASS", self.run_tool(repos, "check", "--repo", companion))
        pinned_before = snapshot(companion / ".leap/framework")

        candidate_output = self.root / "candidate"
        self.run_tool(packager, "--ref", candidate_commit, "--output", candidate_output)
        candidate_names = {
            f"leap-{provider}-{candidate_version}-{candidate_commit[:12]}.zip"
            for provider in ("codex", "claude")
        }
        self.assertEqual({path.name for path in candidate_output.glob("*.zip")}, candidate_names)

        release_version = self.run_tool(release, "release")
        self.assertEqual(release_version, candidate_version.split("-candidate.", 1)[0])
        self.run_tool(release, "check")
        self.assertIn("Synthetic release notes.", self.run_tool(release, "notes"))
        self.assertTrue(self.run_tool(release, "notes", "--agent-pack"))
        tag = self.run_tool(release, "tag")
        self.assertEqual(tag, f"leap-framework-v{release_version}")
        release_commit = self.commit_fixture(framework, "Release fixture")
        subprocess.run(["git", "-c", "tag.gpgsign=false", "tag", tag], cwd=framework, check=True)
        release_ref = "refs/tags/" + tag

        self.run_tool(repos, "update", "--repo", companion, "--ref", release_ref,
                      "--source", framework, "--apply")
        lock = json.loads((companion / ".leap/lock.json").read_bytes())
        self.assertEqual((lock["framework"]["commit"], lock["framework"]["version"]),
                         (release_commit, release_version))
        self.assertIn("PASS", self.run_tool(repos, "check", "--repo", companion))

        release_output = self.root / "release"
        self.run_tool(packager, "--ref", release_ref, "--output", release_output)
        manifest_paths = {
            "codex": ".codex-plugin/plugin.json",
            "claude": ".claude-plugin/plugin.json",
        }
        for provider, manifest in manifest_paths.items():
            with self.subTest(provider=provider):
                name = f"leap-{provider}-{release_version}-{release_commit[:12]}.zip"
                with ZipFile(release_output / name) as bundle:
                    prefix = "leap-native/"
                    source = json.loads(bundle.read(prefix + "SOURCE.json"))
                    self.assertEqual((source["commit"], source["version"]), (release_commit, release_version))
                    self.assertEqual(json.loads(bundle.read(prefix + manifest))["version"], release_version)
                    reference = "docs/agent-orchestration.md"
                    self.assertEqual(
                        bundle.read(prefix + reference),
                        (companion / ".leap/framework" / reference).read_bytes(),
                    )
                    self.assertFalse(any(path.startswith(prefix + "tests/") for path in bundle.namelist()))

        # Roll back to the candidate pin.
        self.run_tool(repos, "update", "--repo", companion, "--ref", candidate_commit,
                      "--source", framework, "--apply")
        lock = json.loads((companion / ".leap/lock.json").read_bytes())
        self.assertEqual(lock["framework"]["commit"], candidate_commit)
        self.assertEqual(snapshot(companion / ".leap/framework"), pinned_before)
        self.assertEqual(snapshot(self.project), project_before)
        self.assertEqual(self.rules.read_bytes(), self.original_rules)

        rebuilt_output = self.root / "rebuilt-candidate"
        self.run_tool(packager, "--ref", candidate_commit, "--output", rebuilt_output)
        self.assertEqual(
            {path.name: path.read_bytes() for path in candidate_output.glob("*.zip")},
            {path.name: path.read_bytes() for path in rebuilt_output.glob("*.zip")},
        )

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


if __name__ == "__main__":
    unittest.main()
