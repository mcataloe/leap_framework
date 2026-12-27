"""Regression checks for pinned workspace onboarding."""

import json
import subprocess
import sys
import tempfile
import unittest
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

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

    def cli(self, channel="orchestrator session", project=None, *, script=SCRIPT, ref="HEAD"):
        return subprocess.run([
            sys.executable, "-B", str(script), "--project", str(project or self.project),
            "--ref", ref, "--tracker", "https://github.com/example/project/issues",
            "--decision-channel", channel,
        ], cwd=self.root, capture_output=True, text=True)

    def run_tool(self, script, *args):
        result = subprocess.run(
            [sys.executable, "-B", str(script), *args],
            cwd=self.root, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return result.stdout.strip()

    def commit_fixture(self, checkout, message):
        subprocess.run(["git", "add", "."], cwd=checkout, check=True)
        subprocess.run([
            "git", "-c", "user.name=LEAP test", "-c", "user.email=leap@example.invalid",
            "-c", "commit.gpgsign=false", "commit", "--quiet", "-m", message,
        ], cwd=checkout, check=True)
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=checkout, text=True).strip()

    def snapshot_workspace(self):
        return {
            path.relative_to(self.workspace): path.read_bytes()
            for path in self.workspace.rglob("*") if path.is_file()
        }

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

    def test_candidate_workspace_upgrades_to_release_and_rolls_back(self):
        # Rehearse against tracked files in an isolated repository and project.
        framework = self.root / "framework"
        archive = subprocess.check_output(["git", "archive", "--format=zip", "HEAD"], cwd=ROOT)
        with ZipFile(BytesIO(archive)) as source:
            source.extractall(framework)
        subprocess.run(["git", "init", "--quiet"], cwd=framework, check=True)
        release = framework / "scripts/release.py"
        setup = framework / "scripts/setup_workspace.py"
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

        result = self.cli(script=setup, ref=candidate_commit)
        self.assertEqual(result.returncode, 0, result.stderr)
        handoff = self.workspace.parent / "handoffs" / "example.md"
        handoff.parent.mkdir()
        handoff.write_bytes(b"# Existing project handoff\n")
        before = self.snapshot_workspace()
        self.assertEqual(json.loads(before[Path("workspace.json")])["framework"], {
            "commit": candidate_commit, "version": candidate_version,
        })
        candidate_output = self.root / "candidate"
        self.run_tool(packager, "--ref", candidate_commit, "--output", str(candidate_output))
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

        blocked = self.cli(script=setup, ref=release_ref)
        self.assertEqual(blocked.returncode, 1)
        self.assertIn("existing workspace differs", blocked.stderr)
        self.assertEqual(self.snapshot_workspace(), before)
        backup = self.workspace.rename(self.root / "previous-workspace")
        installed = self.cli(script=setup, ref=release_ref)
        self.assertEqual(installed.returncode, 0, installed.stderr)
        config = json.loads((self.workspace / "workspace.json").read_bytes())
        self.assertEqual(config["framework"], {"commit": release_commit, "version": release_version})
        verified = self.cli(script=setup, ref=release_ref)
        self.assertEqual(verified.returncode, 0, verified.stderr)
        self.assertIn("Verified existing workspace", verified.stdout)

        release_output = self.root / "release"
        self.run_tool(packager, "--ref", release_ref, "--output", str(release_output))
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
                        (self.workspace / "framework" / reference).read_bytes(),
                    )
                    self.assertFalse(any(path.startswith(prefix + "tests/") for path in bundle.namelist()))

        self.workspace.rename(self.root / "upgraded-workspace")
        backup.rename(self.workspace)
        restored = self.cli(script=setup, ref=candidate_commit)
        self.assertEqual(restored.returncode, 0, restored.stderr)
        self.assertIn("Verified existing workspace", restored.stdout)
        self.assertEqual(self.snapshot_workspace(), before)
        self.assertEqual(self.rules.read_bytes(), self.original_rules)
        self.assertEqual(handoff.read_bytes(), b"# Existing project handoff\n")

        rebuilt_output = self.root / "rebuilt-candidate"
        self.run_tool(packager, "--ref", candidate_commit, "--output", str(rebuilt_output))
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
