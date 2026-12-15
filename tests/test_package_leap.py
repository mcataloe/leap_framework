"""Regression checks for the Git-pinned native Skill archives."""

import hashlib
import json
import runpy
import subprocess
import tempfile
import unittest
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = runpy.run_path(str(ROOT / "scripts/package_leap.py"))
SKILL = "skills/leap/SKILL.md"


class NativePackageTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory(prefix="leap-native-package-")
        self.addCleanup(directory.cleanup)
        self.repo = Path(directory.name) / "repo"
        self.repo.mkdir()
        self.skill = b"---\nname: leap\ndescription: Test navigator\n---\n"
        self.fixtures = {
            "LICENSE": b"Test fixture license\n",
            "VERSION.md": b"Current version: 0.3.0-candidate.9\n",
            SKILL: self.skill,
            "skills/leap-discovery/SKILL.md": b"---\nname: leap-discovery\ndescription: Test Discovery\n---\n",
            "skills/leap-pressure-test/SKILL.md": b"---\nname: leap-pressure-test\ndescription: Test Pressure Test\n---\n",
            "docs/semantic-routing.md": b"# Pinned test routing\n",
            "skills/leap-recon/SKILL.md": b"---\nname: leap-recon\ndescription: Test Recon\n---\n",
            "skills/leap-recon/references/standard.md": b"# Pinned test Recon\n",
            "docs/user/leap-discovery.md": b"# Discovery\n\n[Question format](../question-rounds.md#question-format)\n",
            "docs/question-rounds.md": b"# LEAP Question Rounds\n\n## Question format\n",
            "docs/team-read.md": b"# Offline Team Read reference\n",
            "skills/leap-recon/references/lite-template.md": b"# Offline Recon Lite template\n",
            "tests/semantic-routing-cases.json": b'{"expected_route": "test evaluator answer"}\n',
            "tests/orchestration-cases.json": b'{"expected": "test orchestration answer"}\n',
            "tests/future-evaluation/answer-key.txt": b"test evaluator answer key\n",
            ".github/workflows/ignored.yml": b"name: ignored\n",
            "other/unrelated.md": b"Unrelated tracked file\n",
        }
        for name, contents in self.fixtures.items():
            path = self.repo / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(contents)
        self.git("init", "--quiet")
        self.git("add", "--all")
        self.git("commit", "--quiet", "-m", "Synthetic pinned Framework")
        self.commit = self.git("rev-parse", "HEAD").strip()

    def git(self, *args):
        return subprocess.check_output(
            ["git", "-c", "user.name=LEAP Test", "-c", "user.email=leap-test@example.invalid",
             "-c", "commit.gpgsign=false", *args],
            cwd=self.repo, text=True,
        )

    def contents(self, archive):
        with ZipFile(BytesIO(archive)) as bundle:
            self.assertIsNone(bundle.testzip())
            return {name.removeprefix("leap-native/"): bundle.read(name) for name in bundle.namelist()}

    def test_reproducible_provider_archives_use_pinned_files(self):
        baseline = PACKAGE["build_archives"](self.repo, self.commit)
        (self.repo / SKILL).write_bytes(b"Uncommitted replacement")
        (self.repo / "docs/untracked.md").write_bytes(b"Untracked fixture")
        self.assertEqual(PACKAGE["build_archives"](self.repo, self.commit), baseline)
        codex = self.contents(baseline[f"leap-codex-0.3.0-candidate.9-{self.commit[:12]}.zip"])
        claude = self.contents(baseline[f"leap-claude-0.3.0-candidate.9-{self.commit[:12]}.zip"])
        portable_manifest = json.loads(codex.pop("plugin.json"))
        legacy_manifest = json.loads(codex.pop(".codex-plugin/plugin.json"))
        claude_manifest = json.loads(claude.pop(".claude-plugin/plugin.json"))
        for manifest in (portable_manifest, legacy_manifest, claude_manifest):
            self.assertEqual(manifest["name"], "leap-native")
            self.assertEqual(manifest["version"], "0.3.0-candidate.9")
            self.assertEqual(manifest["license"], "MIT")
            self.assertEqual(manifest["author"]["url"], PACKAGE["REPOSITORY"])
            self.assertFalse({"hooks", "mcpServers", "agents"} & manifest.keys())
        self.assertEqual(codex, claude)
        self.assertEqual(set(codex), {name for name in self.fixtures if name.startswith(
            ("LICENSE", "VERSION.md", "skills/", "docs/", "prompts/", "templates/")
        )} | {"SOURCE.json"})
        self.assertEqual(codex[SKILL], self.skill)
        provenance = json.loads(codex["SOURCE.json"])
        self.assertEqual(provenance["commit"], self.commit)
        self.assertEqual(provenance["skill_sha256"], hashlib.sha256(self.skill).hexdigest())

    def test_runtime_archives_keep_offline_references_and_exclude_evaluator_files(self):
        for name, archive in PACKAGE["build_archives"](self.repo, self.commit).items():
            with self.subTest(archive=name):
                files = self.contents(archive)
                self.assertFalse(any(path.startswith("tests/") for path in files))
                for reference in (
                    SKILL,
                    "skills/leap-discovery/SKILL.md",
                    "skills/leap-pressure-test/SKILL.md",
                    "docs/semantic-routing.md",
                    "docs/user/leap-discovery.md",
                    "docs/question-rounds.md",
                    "docs/team-read.md",
                    "skills/leap-recon/SKILL.md",
                    "skills/leap-recon/references/standard.md",
                    "skills/leap-recon/references/lite-template.md",
                ):
                    self.assertEqual(files[reference], self.fixtures[reference])

    def test_navigator_only_pin_still_packages(self):
        for name in self.fixtures:
            if name.startswith("skills/") and name != SKILL:
                (self.repo / name).unlink()
        # Before 0.8.0 the Recon standard lived in prompts/.
        (self.repo / "prompts").mkdir()
        (self.repo / "prompts/leap-recon-standard.md").write_bytes(b"# Older pinned Recon\n")
        self.git("add", "--all")
        self.git("commit", "--quiet", "--all", "-m", "Pre-0.6.0 navigator-only pin")
        older = self.git("rev-parse", "HEAD").strip()
        for name, archive in PACKAGE["build_archives"](self.repo, older).items():
            with self.subTest(archive=name):
                skills = {path for path in self.contents(archive) if path.startswith("skills/")}
                self.assertEqual(skills, {SKILL})

    def test_pin_without_recon_standard_is_rejected(self):
        (self.repo / "skills/leap-recon/references/standard.md").unlink()
        self.git("commit", "--quiet", "--all", "-m", "Drop Recon standard")
        with self.assertRaisesRegex(ValueError, "missing skills/leap-recon/references/standard.md"):
            PACKAGE["build_archives"](self.repo, "HEAD")

    def test_existing_output_directory_is_left_intact(self):
        output = self.repo.parent / "output"
        output.mkdir()
        existing = output / "existing.txt"
        existing.write_text("keep", encoding="utf-8")
        with self.assertRaises(FileExistsError):
            PACKAGE["write_archives"](output, {"new.zip": b"new"})
        self.assertEqual(list(output.iterdir()), [existing])
        self.assertEqual(existing.read_text(encoding="utf-8"), "keep")

    def test_pinned_symlink_is_rejected(self):
        linked = self.repo / "docs/linked.md"
        try:
            linked.symlink_to("semantic-routing.md")
        except OSError as error:
            self.skipTest(f"symlinks unavailable: {error}")
        self.git("add", "--", "docs/linked.md")
        self.git("commit", "--quiet", "-m", "Add linked fixture")
        with self.assertRaisesRegex(ValueError, "unsupported package path or file type"):
            PACKAGE["build_archives"](self.repo, "HEAD")
