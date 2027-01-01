"""Regression cases for the LEAP Core rationale register check."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_framework as cf  # noqa: E402

CORE = """## Purpose

Ground work in evidence and stay in scope.

## Priority

1. System instructions.
2. User instructions.

## Rules

- Inspect first before asking.
- Stay inside the stated scope.

| Situation | Use |
|---|---|
| Tiny change | Do it |
"""


def register(words: int, ceiling: int = 1000, extra: str = "", drop: str = "") -> str:
    entries = {
        "Purpose": "Ground work in evidence",
        "Priority": "System instructions.",
        "Inspect": "Inspect first before",
        "Scope": "Stay inside the stated",
        "Chooser": "| Situation | Use |",
    }
    body = "".join(
        f'\n### {title}\n- Rule: "{key}"\n- Prevents: something.\n- Evidence: not recorded\n'
        for title, key in entries.items() if title != drop)
    return f"# Register\n\n## Size\n\n- Core words: {words}\n- Ceiling: {ceiling} words, set by the owner\n\n## Register\n{body}{extra}"


class CoreRationaleTest(unittest.TestCase):
    def setUp(self) -> None:
        self.count = cf.words(CORE)

    def test_units(self) -> None:
        self.assertEqual(cf.core_units(CORE), [
            "Ground work in evidence and stay in scope.",
            "System instructions.",
            "Inspect first before asking.",
            "Stay inside the stated scope.",
            "| Situation | Use |",
        ])

    def test_complete_register_passes(self) -> None:
        self.assertEqual(cf.rationale_problems(CORE, register(self.count), 1000), [])

    def test_rule_without_entry_fails(self) -> None:
        problems = cf.rationale_problems(CORE, register(self.count, drop="Scope"), 1000)
        self.assertTrue(any("without a register entry" in p for p in problems), problems)

    def test_entry_for_removed_rule_fails(self) -> None:
        extra = '\n### Gone\n- Rule: "A removed rule"\n- Prevents: x.\n- Evidence: not recorded\n'
        problems = cf.rationale_problems(CORE, register(self.count, extra=extra), 1000)
        self.assertTrue(any("matches 0 Core rules" in p for p in problems), problems)

    def test_rule_named_twice_fails(self) -> None:
        extra = '\n### Again\n- Rule: "Stay inside the"\n- Prevents: x.\n- Evidence: not recorded\n'
        problems = cf.rationale_problems(CORE, register(self.count, extra=extra), 1000)
        self.assertTrue(any("named by 2 entries" in p for p in problems), problems)

    def test_missing_prevents_fails(self) -> None:
        text = register(self.count).replace("- Prevents: something.\n", "", 1)
        problems = cf.rationale_problems(CORE, text, 1000)
        self.assertTrue(any("no Prevents line" in p for p in problems), problems)

    def test_stale_word_count_fails(self) -> None:
        problems = cf.rationale_problems(CORE, register(self.count + 1), 1000)
        self.assertTrue(any("update the Size section" in p for p in problems), problems)

    def test_over_ceiling_fails(self) -> None:
        problems = cf.rationale_problems(CORE, register(self.count, ceiling=self.count - 1), self.count - 1)
        self.assertTrue(any("over the" in p and "ceiling" in p for p in problems), problems)

    def test_pack_ceiling_must_match(self) -> None:
        problems = cf.rationale_problems(CORE, register(self.count), 900)
        self.assertTrue(any("CORE_CEILING_WORDS is 900" in p for p in problems), problems)

    def test_repository_register_passes(self) -> None:
        core = cf.CORE_MARKERS.search((cf.ROOT / "docs/leap-core.md").read_text(encoding="utf-8")).group(1).strip()
        text = (cf.ROOT / cf.RATIONALE).read_text(encoding="utf-8")
        self.assertEqual(cf.rationale_problems(core, text, cf.pack_ceiling()), [])


if __name__ == "__main__":
    unittest.main()
