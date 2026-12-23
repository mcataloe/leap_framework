"""Regression cases for failures the combined validation must catch."""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ConsolidatedValidationTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.checkout = Path(directory.name) / "framework"
        shutil.copytree(ROOT, self.checkout, ignore=shutil.ignore_patterns(".git", "__pycache__"))

    def validate(self):
        return subprocess.run(
            [sys.executable, "-B", str(self.checkout / "scripts/check.py")],
            cwd=self.checkout.parent,
            capture_output=True,
            text=True,
        )

    def test_rejects_leap_core_drift(self):
        path = self.checkout / "agent-pack/templates/separated/global/AGENTS.md"
        text = path.read_text(encoding="utf-8")
        self.assertIn("## Purpose\n\n", text)
        path.write_text(text.replace("## Purpose\n\n", "## Purpose\n\nDrift.\n\n", 1), encoding="utf-8")

        result = self.validate()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn(
            "agent pack: templates/separated/global/AGENTS.md LEAP Core differs from docs/leap-core.md",
            result.stdout,
        )

    def test_rejects_relative_path_in_leap_core(self):
        path = self.checkout / "docs/leap-core.md"
        text = path.read_text(encoding="utf-8")
        url = "https://github.com/mcataloe/leap_framework/blob/main/docs/proactive-work-discovery.md"
        self.assertIn(url, text)
        path.write_text(text.replace(url, "`docs/proactive-work-discovery.md`", 1), encoding="utf-8")

        result = self.validate()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("LEAP Core uses a repository-relative path 'docs/proactive-work-discovery.md'", result.stdout)

    def test_rejects_restated_verification_state(self):
        path = self.checkout / "docs/user/quick-leap-brief.md"
        path.write_text(
            path.read_text(encoding="utf-8") + "\n- **Failed**: a check failed.\n",
            encoding="utf-8",
        )

        result = self.validate()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("docs/user/quick-leap-brief.md: restates a verification-state definition", result.stdout)

    def test_rejects_workflow_missing_from_chooser(self):
        path = self.checkout / "docs/user/which-leap-workflow.md"
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        kept = [line for line in lines if "Governance" not in line]
        self.assertLess(len(kept), len(lines))
        path.write_text("".join(kept), encoding="utf-8")

        result = self.validate()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("docs/user/which-leap-workflow.md: workflow 'Governance'", result.stdout)

    def test_rejects_question_format_copy_that_drifts(self):
        rel = "skills/leap-recon/references/question-format.md"
        path = self.checkout / rel
        text = path.read_text(encoding="utf-8")
        self.assertIn("### Option test", text)
        path.write_text(text.replace("### Option test", "### Options", 1), encoding="utf-8")

        result = self.validate()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn(f"{rel}: differs from docs/question-rounds.md", result.stdout)

    def test_rejects_asking_skill_without_question_format(self):
        skill = self.checkout / "skills/leap-dream/SKILL.md"
        skill.write_text(
            skill.read_text(encoding="utf-8") + "\nAsk in [question rounds](../../docs/question-rounds.md).\n",
            encoding="utf-8",
        )

        result = self.validate()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("skills/leap-dream/references/question-format.md: missing", result.stdout)

    def test_rejects_mismatched_template_metadata(self):
        path = self.checkout / "agent-pack/templates/combined/AGENTS.md"
        text = path.read_text(encoding="utf-8")
        self.assertIn("\n  version: ", text)
        path.write_text(text.replace("\n  version: ", "\n  version: invalid-", 1), encoding="utf-8")

        result = self.validate()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("templates/combined/AGENTS.md: metadata version 'invalid-", result.stdout)
