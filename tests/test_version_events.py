"""Verify reports and isolated transactions using real Git first-parent history."""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from dataclasses import asdict
from io import StringIO
from pathlib import Path
from unittest.mock import patch

from scripts import release, version_events as events
from scripts.version_policy import Decision


ROOT = Path(__file__).resolve().parents[1]
REF = "refs/heads/leap-version-canary/test"
DATE = "2000-01-01"
FIXTURE_VERSION = "0.3.0-candidate.1"


@unittest.skipUnless(shutil.which("git"), "git is unavailable")
class VersionEventTests(unittest.TestCase):
    def setUp(self):
        fixture = tempfile.TemporaryDirectory()
        self.addCleanup(fixture.cleanup)
        self.root = Path(fixture.name)
        for path in ("VERSION.md", events.POLICY):
            (self.root / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / path, self.root / path)
        shutil.copytree(ROOT / "agent-pack", self.root / "agent-pack",
                        ignore=shutil.ignore_patterns(".git", "__pycache__"))
        (self.root / "CHANGELOG.md").write_text(
            "# Changelog\n\n## Unreleased - Fixture\n\n- Example Framework change.\n\n"
            "To upgrade: nothing to do.\n", encoding="utf-8")
        (self.root / "agent-pack/CHANGELOG.md").write_text(
            f"# Changelog\n\n## {FIXTURE_VERSION} - Unreleased\n\n- Example Agent Pack change.\n",
            encoding="utf-8")
        for path, content in release.candidate_records(self.root, FIXTURE_VERSION, DATE).items():
            path.write_text(content, encoding="utf-8")
        self.git("init", "-q", "-b", "source")
        self.git("config", "user.name", "LEAP fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "core.autocrlf", "false")
        self.git("add", "-A")
        self.git("commit", "-qm", "baseline")
        self.baseline = self.tip()
        self.git("update-ref", REF, self.baseline)
        self.seeded = events.seed(self.root, REF)

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, text=True).strip()

    def tip(self, ref="HEAD"):
        return self.git("rev-parse", ref)

    def commit(self, *paths):
        for name in paths:
            path = self.root / name
            path.parent.mkdir(exist_ok=True, parents=True)
            with path.open("a", encoding="utf-8") as stream:
                stream.write(f"\nExample content for {name}\n")
        self.git("add", "-A")
        self.git("commit", "-qm", "fixture change")
        return self.tip()

    def push(self, before, after=None):
        return events.Push(events.REPOSITORY, events.REF, before, after or self.tip(), False, False, False)

    def assess(self, event, bump, *evidence):
        return Decision(event.scope(self.root), bump, "Reviewed accepted change", evidence or (event.after,))

    def test_publish_uses_one_stable_increment_for_the_whole_push(self):
        first = self.tip()
        baseline = release.change_version(self.root, DATE, release=True)
        stable = self.commit()
        self.assertEqual(events.stable_release(self.root, first, stable), release.TAG_PREFIX + baseline)

        self.commit("feature.py")
        log = self.root / "CHANGELOG.md"
        text = log.read_text(encoding="utf-8")
        feature = "\n## Unreleased - Feature\n\nNew capability.\n\nTo upgrade: nothing to do.\n\n## "
        log.write_text(text.replace("\n## ", feature, 1), encoding="utf-8")
        with self.assertRaisesRegex(SystemExit, "1"):
            release.change_version(self.root, DATE, kind="minor", release=True, expect="0.0.0")
        next_version = release.change_version(self.root, DATE, kind="minor", release=True, expect=baseline)
        accepted = self.commit()
        self.assertEqual(next_version, release.release_of(release.numeric_candidate(baseline, "minor")))
        self.assertEqual(events.stable_release(self.root, stable, accepted), release.TAG_PREFIX + next_version)
        self.assertIn("No bundled Agent Pack changes.", release.notes(self.root / "agent-pack", next_version))

        with self.assertRaisesRegex(ValueError, "finish the current release candidate"):
            events.stable_release(self.root, first, accepted)
        self.git("commit", "--allow-empty", "-qm", "no tree changes")
        self.assertEqual(events.stable_release(self.root, accepted, self.tip()), "")
        unprepared = self.commit("missed-version.py")
        with self.assertRaisesRegex(ValueError, "needs a new stable release number"):
            events.stable_release(self.root, accepted, unprepared)
        with self.assertRaisesRegex(ValueError, "clean checkout"):
            events.stable_release(self.root, stable, accepted)

    def test_report_leads_with_full_release_version_and_retains_json(self):
        (self.root / events.VERSION).write_text("Current version: 0.2.0\n", encoding="utf-8")
        before = self.commit()
        event = self.push(before, self.commit("feature.py"))
        assessment = self.assess(event, "minor", "feature.py")
        event_file = self.root / "push.json"
        assessment_file = self.root / "assessment.json"
        report_file = self.root / "decision.json"
        event_file.write_text(json.dumps(asdict(event)), encoding="utf-8")
        assessment_file.write_text(json.dumps(asdict(assessment)), encoding="utf-8")
        argv = ["version_events.py", "report", str(event_file), "--assessment",
                str(assessment_file), "--json-output", str(report_file)]
        stdout = StringIO()
        with patch.object(release, "ROOT", self.root), patch.object(sys, "argv", argv), redirect_stdout(stdout):
            events.main()

        self.assertEqual(stdout.getvalue().splitlines(), [
            "0.3.0 (minor)", "", "Reviewed accepted change", "Evidence: feature.py",
        ])
        report = json.loads(report_file.read_text(encoding="utf-8"))
        self.assertEqual(report["headline"], "0.3.0 (minor)")
        self.assertEqual(report["release_version"], "0.3.0")
        self.assertEqual(report["baseline_version"], "0.2.0")
        self.assertEqual(report["scope"], asdict(assessment.scope))
        self.assertEqual(report["decision"]["bump"], "minor")
        self.assertEqual(report["decision"]["evidence"], ["feature.py"])

    def test_report_uses_event_baseline_and_leaves_pending_or_skipped_targets_empty(self):
        before = self.tip()
        event = self.push(before, self.commit("feature.py"))
        baseline = events.version_at(self.root, before)
        for bump in ("major", "minor", "patch"):
            with self.subTest(bump=bump):
                report = events.report(self.root, event, self.assess(event, bump))
                expected = release.release_of(release.numeric_candidate(baseline, bump))
                self.assertEqual(report["headline"], f"{expected} ({bump})")
                self.assertEqual(report["release_version"], expected)
                self.assertEqual(report["baseline_version"], baseline)
        pending = events.report(self.root, event)
        self.assertEqual(pending["headline"], "Version recommendation pending")
        self.assertIsNone(pending["release_version"])
        self.git("commit", "--allow-empty", "-qm", "Bookkeeping only")
        skipped = events.report(self.root, self.push(event.after))
        self.assertEqual(skipped["headline"], "No version bump (skip)")
        self.assertIsNone(skipped["release_version"])

    def test_multi_commit_mixed_push_has_one_minor_and_replay_is_idempotent(self):
        before = self.tip()
        self.commit("docs/user/example.md")
        self.commit("feature.py")
        event = self.push(before)
        self.assertIsNone(events.recommend(self.root, event))
        minor = self.assess(event, "minor")
        receipt = events.apply(self.root, REF, event, DATE, assessed=minor)
        tip = self.tip(REF)
        self.assertEqual(receipt["decision"]["bump"], "minor")
        self.assertEqual(receipt["result"], release.numeric_candidate(receipt["previous"], "minor"))
        self.assertEqual(events.apply(self.root, REF, event, DATE)["result"], receipt["result"])
        self.assertEqual(self.tip(REF), tip)
        self.assertEqual(len(events.load_ledger(self.root, tip)["receipts"]), 1)
        self.assertEqual(event.before, self.baseline)
        self.assertEqual(self.tip(), event.after)
        self.assertEqual(self.git("show", "-s", "--format=%P", tip).split(),
                         [self.seeded, event.after])
        self.assertEqual(self.git("show", f"{tip}:feature.py"), self.git("show", f"{event.after}:feature.py"))
        self.assertEqual(self.git("log", "--format=%H", "--", events.LEDGER), "")
        events.ready(self.root, tip, event.after)
        self.assertEqual(self.git("tag"), "")

    def test_reversed_arrival_holds_gap_and_applies_in_source_order(self):
        before = self.tip()
        patch_push = self.push(before, self.commit("docs/user/example.md"))
        minor_push = self.push(patch_push.after, self.commit("feature.py"))
        minor = self.assess(minor_push, "minor")
        self.assertEqual(events.recommend(self.root, patch_push).bump, "patch")
        with self.assertRaisesRegex(ValueError, "unsettled push"):
            events.apply(self.root, REF, minor_push, DATE, assessed=minor)
        self.assertEqual(self.tip(REF), self.seeded)
        first = events.apply(self.root, REF, patch_push, DATE)
        second = events.apply(self.root, REF, minor_push, DATE, assessed=minor)
        self.assertEqual(first["result"], release.numeric_candidate(first["previous"], "patch"))
        self.assertEqual(second["previous"], first["result"])
        self.assertEqual(second["result"], release.numeric_candidate(first["result"], "minor"))
        next_push = self.push(self.tip(), self.commit("docs/user/example.md"))
        self.assertEqual(events.apply(self.root, REF, next_push, DATE)["result"],
                         release.numeric_candidate(second["result"], "patch"))
        events.ready(self.root, self.tip(REF), self.tip())

    def test_stale_ref_compare_and_swap_leaves_receipt_unapplied(self):
        event = self.push(self.tip(), self.commit("docs/user/example.md"))
        real_git = events.git
        tree = self.git("rev-parse", f"{self.seeded}^{{tree}}")
        newer = self.git("commit-tree", tree, "-p", self.baseline, "-m", "concurrent canary initialization")

        def race(root, *args, **kwargs):
            if args[:3] == ("update-ref", "--no-deref", REF):
                real_git(root, "update-ref", REF, newer, self.seeded)
            return real_git(root, *args, **kwargs)

        with patch.object(events, "git", side_effect=race):
            with self.assertRaisesRegex(ValueError, "update-ref failed"):
                events.apply(self.root, REF, event, DATE)
        self.assertEqual(self.tip(REF), newer)
        self.assertEqual(events.load_ledger(self.root, newer)["receipts"], [])
        self.assertEqual(events.apply(self.root, REF, event, DATE)["decision"]["bump"], "patch")

    def test_legacy_bookkeeping_is_skipped_and_mixed_changes_remain_substantive(self):
        before = self.tip()
        release.change_version(self.root, DATE, kind="patch")
        only = self.push(before, self.commit())
        self.assertEqual(events.recommend(self.root, only).bump, "skip")
        receipt = events.apply(self.root, REF, only, DATE)
        self.assertEqual(receipt["previous"], receipt["result"])
        before = self.tip()
        release.change_version(self.root, DATE, kind="patch")
        mixed = self.push(before, self.commit("feature.py"))
        self.assertIsNone(events.recommend(self.root, mixed))
        assessment = self.assess(mixed, "minor")
        self.assertEqual(events.recommend(self.root, mixed, assessment).bump, "minor")
        with self.assertRaisesRegex(ValueError, "stale"):
            events.recommend(self.root, mixed, self.assess(only, "minor"))
        applied = events.apply(self.root, REF, mixed, DATE, assessed=assessment)
        self.assertEqual(applied["result"], release.numeric_candidate(receipt["result"], "minor"))
        self.assertEqual(self.git("show", f"{self.tip(REF)}:feature.py"),
                         self.git("show", f"{mixed.after}:feature.py"))

        docs_before = self.tip()
        release.change_version(self.root, DATE, kind="patch")
        docs_mixed = self.push(docs_before, self.commit("docs/user/example.md"))
        self.assertEqual(events.recommend(self.root, docs_mixed).bump, "patch")

    def test_stable_promotion_requires_settled_predecessor_and_current_tip(self):
        preceding = self.tip()
        self.git("commit", "--allow-empty", "-qm", "Bookkeeping only")
        prior = self.push(preceding)
        release.change_version(self.root, DATE, release=True)
        promotion = self.push(prior.after, self.commit())

        with self.assertRaisesRegex(ValueError, "unsettled push"):
            events.promotion_ready(self.root, promotion, promotion.after, self.tip(REF))
        events.apply(self.root, REF, prior, DATE)
        self.assertEqual(events.recommend(self.root, promotion).bump, "skip")
        events.promotion_ready(self.root, promotion, promotion.after, self.tip(REF))
        with self.assertRaisesRegex(ValueError, "superseded"):
            events.promotion_ready(self.root, promotion, self.commit("followup.py"), self.tip(REF))

    def test_stable_promotion_rejects_a_different_settled_version(self):
        event = self.push(self.tip(), self.commit("docs/user/example.md"))
        events.apply(self.root, REF, event, DATE)
        release.change_version(self.root, DATE, release=True)
        promotion = self.push(event.after, self.commit())
        with self.assertRaisesRegex(ValueError, "differs from the settled canary"):
            events.promotion_ready(self.root, promotion, promotion.after, self.tip(REF))

    def test_source_cannot_settle_a_substantive_push_with_a_skip_receipt(self):
        pending = self.push(self.tip(), self.commit("feature.py"))
        state = events.load_ledger(self.root, self.seeded)
        existing = release.current(self.root)
        forged = self.assess(pending, "skip")
        state["receipts"].append({
            "id": pending.identity, "event": asdict(pending), "decision": asdict(forged),
            "previous": existing, "result": existing, "date": DATE,
        })
        events.write_ledger(self.root, state)
        self.git("add", events.LEDGER)
        tree = self.git("write-tree")
        forged_tip = self.git("commit-tree", tree, "-p", self.seeded, "-p", pending.after, "-m", "forged receipt")
        with self.assertRaisesRegex(ValueError, "skips a substantive"):
            events.ready(self.root, forged_tip, pending.after)

    def test_symbolic_canary_alias_cannot_move_another_ref(self):
        alias = "refs/heads/leap-version-canary/alias"
        self.git("symbolic-ref", alias, "refs/heads/source")
        original = self.tip()
        with self.assertRaisesRegex(ValueError, "direct Git ref"):
            events.seed(self.root, alias)
        self.assertEqual(self.tip(), original)

    def test_forced_push_and_unscoped_write_are_rejected(self):
        event = self.push(self.tip(), self.commit("feature.py"))
        payload = {"repository": {"full_name": event.repository}, "ref": event.ref,
                   "before": event.before, "after": event.after, "forced": True,
                   "created": False, "deleted": False}
        captured = events.Push.from_payload(payload)
        json.dumps(vars(captured))
        with self.assertRaisesRegex(ValueError, "ordinary forward"):
            events.recommend(self.root, captured)
        with self.assertRaisesRegex(ValueError, "local refs"):
            events.apply(self.root, events.REF, event, DATE, assessed=self.assess(event, "minor"))
