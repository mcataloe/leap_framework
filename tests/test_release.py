"""Exercise the shared release tool in isolated checkouts."""

import json
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


class SharedReleaseTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.workspace = Path(directory.name)
        self.checkout = self.copy_checkout("framework")

    def copy_checkout(self, name):
        return shutil.copytree(
            ROOT, self.workspace / name,
            ignore=shutil.ignore_patterns(".git", "__pycache__", ".leap-release.lock"),
        )

    def invoke(self, *args, checkout=None, pack=False):
        checkout = checkout or self.checkout
        folder = checkout / "agent-pack" if pack else checkout
        return subprocess.run(
            [sys.executable, "-B", str(folder / "scripts/release.py"), *args],
            cwd=self.workspace, capture_output=True, text=True,
        )

    def success(self, *args, **kwargs):
        result = self.invoke(*args, **kwargs)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return result.stdout

    def snapshot(self, checkout):
        return {
            path.relative_to(checkout): path.read_bytes()
            for path in checkout.rglob("*") if path.is_file()
        }

    def test_candidate_records_are_deterministic_through_both_commands(self):
        other = self.copy_checkout("other")
        date = "2000-02-28"
        candidate = ("candidate", "--next", "patch", "--date", date)
        version = self.success(*candidate).strip()
        self.assertEqual(
            self.success(*candidate, checkout=other, pack=True).strip(),
            version,
        )
        self.assertEqual(self.snapshot(self.checkout), self.snapshot(other))
        self.assertEqual(self.success("tag", pack=True), "")
        self.success("check", pack=True)
        manifest = json.loads((self.checkout / "agent-pack/manifests/latest.json").read_text(encoding="utf-8"))
        self.assertEqual((manifest["version"], manifest["lastUpdated"]), (version, date))

    def test_release_keeps_historical_notes_and_candidate_headings(self):
        historical = [self.success("notes", "0.2.0", pack=pack) for pack in (False, True)]
        pack_log = self.checkout / "agent-pack/CHANGELOG.md"
        candidate = self.success("candidate", "--next", "patch", "--date", "2000-02-28").strip()
        framework_log = self.checkout / "CHANGELOG.md"
        intro, heading, sections = framework_log.read_text(encoding="utf-8").partition("\n## ")
        self.assertTrue(heading)
        framework_log.write_text(
            intro + "\n## Unreleased - Test changes\n\nScratch notes.\n" + heading + sections,
            encoding="utf-8",
        )
        version = self.success("release", "--date", "2000-02-29", pack=True).strip()
        self.assertEqual(self.success("tag").strip(), f"leap-framework-v{version}")
        self.assertEqual(self.success("tag", pack=True), self.success("tag"))
        self.success("check")
        self.assertIn(f"release selftest: PASS ({version} ->", self.success("selftest"))
        self.assertIn(f"### {candidate}", self.success("notes", pack=True))
        self.assertIn("0.3.0-candidate.1", pack_log.read_text(encoding="utf-8"))
        self.assertEqual(historical, [self.success("notes", "0.2.0", pack=p) for p in (False, True)])

    def test_malformed_metadata_prevents_partial_update(self):
        template = self.checkout / "agent-pack/templates/combined/AGENTS.md"
        text = template.read_text(encoding="utf-8").replace("  last_updated: ", "  invalid_date: ", 1)
        template.write_text(text, encoding="utf-8")
        before = self.snapshot(self.checkout)
        result = self.invoke("candidate", "--next", "patch", "--date", "2000-01-01")
        self.assertEqual(result.returncode, 1)
        self.assertIn("expected one 'last_updated:' field", result.stderr)
        self.assertEqual(self.snapshot(self.checkout), before)
        self.assertFalse((self.checkout / ".leap-release.lock").exists())

    def test_invalid_date_and_concurrent_update_leave_records_intact(self):
        before = self.snapshot(self.checkout)
        invalid = self.invoke("release", "--date", "2001-02-29")
        self.assertEqual(invalid.returncode, 1)
        self.assertIn("calendar date", invalid.stderr)
        lock = self.checkout / ".leap-release.lock"
        lock.mkdir()
        blocked = self.invoke("candidate")
        self.assertEqual(blocked.returncode, 1)
        self.assertIn("already in progress or interrupted", blocked.stderr)
        self.assertTrue(lock.is_dir())
        self.assertEqual(self.snapshot(self.checkout), before)

    def test_rejects_linked_release_records(self):
        for relative in ("agent-pack/manifests", "agent-pack/README.md"):
            with self.subTest(record=relative):
                original = self.checkout / relative
                saved = original.with_name(original.name + "-saved")
                original.rename(saved)
                try:
                    original.symlink_to(saved, target_is_directory=saved.is_dir())
                except OSError as error:
                    self.skipTest(f"symlinks are unavailable: {error}")
                before = self.snapshot(self.checkout)
                try:
                    result = self.invoke("candidate", "--next", "patch")
                    self.assertEqual(result.returncode, 1)
                    self.assertIn("require regular files and unlinked directories", result.stderr)
                    self.assertEqual(self.snapshot(self.checkout), before)
                    self.assertTrue(original.is_symlink())
                finally:
                    original.unlink()
                    saved.rename(original)

    def test_update_rolls_back_when_replacing_a_record_fails(self):
        apply_records = runpy.run_path(str(ROOT / "scripts/release.py"))["apply_records"]
        staging = self.workspace / "staging"
        staging.mkdir()
        first = self.workspace / "first"
        second = self.workspace / "second"
        first.write_text("first original")
        second.write_text("second original")
        replace = Path.replace

        def fail_second_write(path, target):
            if target == second:
                raise OSError("simulated blocked destination")
            return replace(path, target)

        with patch.object(Path, "replace", fail_second_write):
            with self.assertRaisesRegex(OSError, "simulated blocked destination"):
                apply_records({first: "updated first", second: "updated second"}, staging)
        self.assertEqual(first.read_text(), "first original")
        self.assertEqual(second.read_text(), "second original")
        self.assertFalse((staging / "pending").exists())

    def test_rollback_continues_if_one_changed_record_cannot_be_restored(self):
        tool = runpy.run_path(str(ROOT / "scripts/release.py"))
        staging = self.workspace / "staging"
        staging.mkdir()
        paths = [self.workspace / name for name in ("first", "second", "third")]
        for path in paths:
            path.write_text("original", encoding="utf-8")
        replace = Path.replace

        def fail_update_and_one_restore(path, target):
            if path.name == "updated-2" or (path.name == "restore" and target == paths[1]):
                raise OSError("simulated blocked destination")
            return replace(path, target)

        with patch.object(Path, "replace", fail_update_and_one_restore):
            with self.assertRaisesRegex(tool["RecoveryError"], r"could not restore (?:.*[/\\])?second"):
                tool["apply_records"]({path: "updated" for path in paths}, staging)
        self.assertEqual([path.read_text(encoding="utf-8") for path in paths],
                         ["original", "updated", "original"])
        self.assertTrue((staging / "pending").is_file())
        self.assertEqual((staging / "original-1").read_text(encoding="utf-8"), "original")

    def test_interrupt_after_replacing_record_restores_originals(self):
        change_version = runpy.run_path(str(ROOT / "scripts/release.py"))["change_version"]
        before = self.snapshot(self.checkout)
        replace = Path.replace

        def interrupt_after_update(path, target):
            result = replace(path, target)
            if path.name == "updated-1":
                raise KeyboardInterrupt()
            return result

        with patch.object(Path, "replace", interrupt_after_update), self.assertRaises(KeyboardInterrupt):
            change_version(self.checkout, "2000-01-01", kind="patch")
        self.assertEqual(self.snapshot(self.checkout), before)
        self.assertFalse((self.checkout / ".leap-release.lock").exists())

    def test_interrupt_during_rollback_retains_recovery_files(self):
        tool = runpy.run_path(str(ROOT / "scripts/release.py"))
        manifest = self.checkout / "agent-pack/manifests/latest.json"
        before = manifest.read_bytes()
        replace = Path.replace

        def interrupt_recovery(path, target):
            if path.name == "updated-1":
                raise OSError("simulated write failure")
            if path.name == "restore":
                raise KeyboardInterrupt()
            return replace(path, target)

        with patch.object(Path, "replace", interrupt_recovery):
            with self.assertRaisesRegex(tool["RecoveryError"], "inspect backups"):
                tool["change_version"](self.checkout, "2000-01-01", kind="patch")
        journal = self.checkout / ".leap-release.lock"
        paths = json.loads((journal / "records.json").read_text(encoding="utf-8"))
        self.assertTrue((journal / "pending").is_file())
        self.assertEqual(paths[0], "agent-pack/manifests/latest.json")
        self.assertEqual((journal / "original-0").read_bytes(), before)
        self.assertTrue(all((journal / f"original-{i}").is_file() for i in range(len(paths))))
