"""Regression checks for personal and companion repository setup."""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def git(folder, *args):
    return subprocess.check_output(
        ["git", "-c", "user.name=LEAP Test", "-c", "user.email=leap-test@example.invalid",
         "-c", "commit.gpgsign=false", "-c", "tag.gpgsign=false", *args], cwd=folder, text=True, stderr=subprocess.STDOUT)


def framework_fixture(folder):
    """Commit the working tree to a scratch checkout, so tests cover uncommitted edits."""
    shutil.copytree(ROOT, folder, ignore=shutil.ignore_patterns(".git", "__pycache__"))
    git(folder, "init", "--quiet")
    git(folder, "add", "--all")
    git(folder, "commit", "--quiet", "-m", "Fixture")
    return git(folder, "rev-parse", "HEAD").strip()


def snapshot(folder):
    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob("*")
            if p.is_file() and ".git" not in p.relative_to(folder).parts and "__pycache__" not in p.parts}


class SetupReposTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        shared = tempfile.TemporaryDirectory(prefix="leap-setup-repos-shared-")
        cls.addClassCleanup(shared.cleanup)
        cls.original = Path(shared.name) / "framework"
        cls.commit = framework_fixture(cls.original)

    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="leap-setup-repos-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.project = self.root / "project"
        self.project.mkdir()
        git(self.project, "init", "--quiet")
        git(self.project, "remote", "add", "origin", "https://user:hunter22@example.com/team/project.git")
        self.companion = self.root / "project-companion"

    def cli(self, *args, script=None, ok=True, cwd=None):
        script = script or self.original / "scripts/setup_repos.py"
        result = subprocess.run([sys.executable, "-B", str(script), *map(str, args)],
                                cwd=cwd or self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def create(self, *extra):
        return self.cli("companion", "--path", self.companion, "--ref", self.commit,
                        "--project", self.project, "--owner", "Test", *extra)

    def newer_framework(self):
        newer = self.root / "newer"
        shutil.copytree(self.original, newer)
        (newer / "docs/added.md").write_text("# Added\n")
        (newer / "docs/glossary.md").unlink()
        skill = newer / "skills/leap/SKILL.md"
        skill.write_text(skill.read_text() + "\nNewer.\n")
        git(newer, "add", "--all")
        git(newer, "commit", "--quiet", "-m", "Newer")
        return newer

    def test_companion_matches_the_documented_layout_and_works_without_the_source(self):
        self.create()
        for name in ("AGENTS.md", "CLAUDE.md", "COMPANION.md", "README.md", "skills", "knowledge/INDEX.md",
                     "candidates", "dossiers", "research", "decisions", ".leap/lock.json", ".leap/local.md",
                     ".leap/framework/docs/leap-core.md", ".gitignore",
                     ".claude/skills/leap/SKILL.md", ".agents/skills/leap-dream/SKILL.md"):
            self.assertTrue((self.companion / name).exists(), name)
        lock = json.loads((self.companion / ".leap/lock.json").read_bytes())
        self.assertEqual(lock["framework"]["commit"], self.commit)
        everything = b"\n".join(snapshot(self.companion).values())
        self.assertIn(b"example.com/team/project", (self.companion / "COMPANION.md").read_bytes())
        self.assertNotIn(b"hunter22", everything)
        for name in ("AGENTS.md", "COMPANION.md", "README.md"):
            self.assertNotIn("{{", (self.companion / name).read_text())
        # The pinned script runs on its own, from inside the companion.
        own = self.companion / ".leap/framework/scripts/setup_repos.py"
        self.assertIn("PASS", self.cli("check", script=own, cwd=self.companion))
        self.assertEqual(git(self.project, "status", "--porcelain"), "")

    def test_local_and_generated_files_stay_out_of_git(self):
        self.create()
        git(self.companion, "add", "--all")
        tracked = git(self.companion, "ls-files").splitlines()
        self.assertIn(".leap/lock.json", tracked)
        self.assertIn("candidates/README.md", tracked)
        self.assertFalse([n for n in tracked if n.startswith((".claude/", ".agents/", ".leap/local", ".leap/skills"))])

    def test_never_writes_into_an_existing_folder_or_another_repository(self):
        self.companion.mkdir()
        (self.companion / "mine.txt").write_text("keep")
        self.assertIn("not empty", self.cli(
            "companion", "--path", self.companion, "--ref", self.commit, "--project", self.project, ok=False))
        self.assertEqual(snapshot(self.companion), {"mine.txt": b"keep"})
        self.assertIn("inside the Git repository", self.cli(
            "personal", "--path", self.project / "nested", "--ref", self.commit, ok=False))
        self.assertFalse((self.project / "nested").exists())

    def test_failed_setup_leaves_nothing_behind(self):
        before = set(self.root.iterdir())
        self.cli("companion", "--path", self.companion, "--ref", "no-such-ref", "--project", self.project, ok=False)
        self.assertEqual(set(self.root.iterdir()), before)

    def test_personal_repository_carries_core_and_shares_skills_with_companions(self):
        personal = self.root / "personal"
        self.cli("personal", "--path", personal, "--ref", self.commit)
        self.assertIn("LEAP_MANAGED_SECTION_BEGIN", (personal / "AGENTS.md").read_text())
        self.create("--personal", personal)
        for folder, name in ((personal, "mine"), (self.companion, "ours")):
            (folder / "skills" / name).mkdir()
            (folder / "skills" / name / "SKILL.md").write_text(f"---\nname: {name}\ndescription: x\n---\n")
        self.assertIn("run: setup_repos.py sync", self.cli("check", "--repo", self.companion))
        self.cli("sync", "--repo", self.companion)
        for name in ("mine", "ours", "leap"):
            self.assertTrue((self.companion / ".claude/skills" / name / "SKILL.md").is_file())
        shutil.rmtree(self.companion / "skills/ours")
        self.cli("sync", "--repo", self.companion)
        self.assertFalse((self.companion / ".claude/skills/ours").exists())

    def test_sync_preserves_skills_it_did_not_make_and_edited_copies(self):
        self.create()
        foreign = self.companion / ".claude/skills/other/SKILL.md"
        foreign.parent.mkdir()
        foreign.write_text("theirs")
        self.cli("sync", "--repo", self.companion)
        self.assertEqual(foreign.read_text(), "theirs")
        edited = self.companion / ".claude/skills/leap/SKILL.md"
        edited.write_text("edited here")
        self.assertIn("was edited", self.cli("sync", "--repo", self.companion, ok=False))
        self.assertEqual(edited.read_text(), "edited here")

    def test_update_previews_then_changes_only_managed_files(self):
        self.create()
        (self.companion / "COMPANION.md").write_text("my notes")
        newer = self.newer_framework()
        before = snapshot(self.companion)
        preview = self.cli("update", "--repo", self.companion, "--source", newer, "--ref", "HEAD")
        self.assertIn("add     docs/added.md", preview)
        self.assertIn("remove  docs/glossary.md", preview)
        self.assertEqual(snapshot(self.companion), before)
        self.cli("update", "--repo", self.companion, "--source", newer, "--ref", "HEAD", "--apply")
        after = snapshot(self.companion)
        changed = {n for n in {*before, *after} if before.get(n) != after.get(n)}
        self.assertTrue(changed)
        self.assertFalse([n for n in changed if not n.startswith((".leap/", ".claude/skills/", ".agents/skills/"))])
        self.assertIn("Newer.", (self.companion / ".claude/skills/leap/SKILL.md").read_text())
        self.assertIn("PASS", self.cli("check", "--repo", self.companion))

    def test_compiled_files_in_a_release_neither_break_nor_block_a_repository(self):
        self.create()
        newer = self.newer_framework()
        compiled = "scripts/__pycache__/leap_dream.cpython-314.pyc"
        (newer / compiled).parent.mkdir(exist_ok=True)
        (newer / compiled).write_bytes(b"compiled")
        git(newer, "add", "--all", "--force")
        git(newer, "commit", "--quiet", "-m", "Compiled")
        update = ("update", "--repo", self.companion, "--source", newer, "--ref", "HEAD")
        self.assertNotIn("__pycache__", self.cli(*update, "--apply"))
        self.assertIn("PASS", self.cli("check", "--repo", self.companion))
        # 0.14.0 to 0.16.1 recorded such a file. Those repositories must pass and be able to update.
        path = self.companion / ".leap/lock.json"
        lock = json.loads(path.read_text())
        lock["files"][compiled] = "0" * 64
        path.write_text(json.dumps(lock))
        self.assertIn("PASS", self.cli("check", "--repo", self.companion))
        self.cli(*update, "--apply")
        self.assertNotIn(compiled, json.loads(path.read_text())["files"])

    def test_update_refuses_an_edited_pin_and_rolls_back_on_failure(self):
        self.create()
        newer = self.newer_framework()
        update = ("update", "--repo", self.companion, "--source", newer, "--ref", "HEAD", "--apply")
        core = self.companion / ".leap/framework/docs/leap-core.md"
        original = core.read_bytes()
        core.write_text("edited")
        self.assertIn("leap-core.md was edited", self.cli(*update, ok=False))
        self.assertIn("PROBLEM", self.cli("check", "--repo", self.companion, ok=False))
        core.write_bytes(original)
        # An edited Skill copy makes the last step of the update fail.
        (self.companion / ".claude/skills/leap/SKILL.md").write_text("edited here")
        before = snapshot(self.companion)
        self.cli(*update, ok=False)
        self.assertEqual(snapshot(self.companion), before)

    def test_update_finds_the_latest_stable_release(self):
        self.create()
        newer = self.newer_framework()
        for tag in ("leap-framework-v0.9.0", "leap-framework-v0.100.0", "leap-framework-v0.200.0-candidate.1", "other"):
            git(newer, "tag", tag)
        output = self.cli("update", "--repo", self.companion, "--source", newer.as_uri())
        self.assertIn("Preview only", output)
        self.assertIn("add     docs/added.md", output)


if __name__ == "__main__":
    unittest.main()
