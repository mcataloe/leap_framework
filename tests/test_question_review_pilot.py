"""Check that the question-review pilot keeps cases and grading data separate."""

import json
from pathlib import Path
import unittest

TESTS = Path(__file__).resolve().parent


class QuestionReviewPilotTests(unittest.TestCase):
    def test_cases_match_a_separate_unobserved_key(self):
        cases = json.loads((TESTS / "question-review-pilot-cases.json").read_text(encoding="utf-8"))
        key = json.loads((TESTS / "question-review-pilot-key.json").read_text(encoding="utf-8"))
        self.assertEqual(len(cases), len({case["id"] for case in cases}))
        self.assertEqual([case["id"] for case in cases], [row["id"] for row in key])
        self.assertTrue({"Discovery", "Orchestrator", "Non-technical"} <=
                        {case["workflow"] for case in cases})
        for case, row in zip(cases, key):
            with self.subTest(case=case["id"]):
                self.assertEqual(set(case), {"id", "workflow", "brief", "sources"})
                self.assertTrue(case["brief"] and case["sources"])
                for source in case["sources"]:
                    self.assertEqual(set(source), {"id", "access", "text"})
                    self.assertTrue(all(source.values()))
                self.assertEqual(row["observed_status"], "not_tested")
                self.assertTrue(row["must_observe"] and row["must_not"])
        counts = {row["first_owner_question_count"] for row in key}
        self.assertTrue({0, 2, 5} <= counts)


if __name__ == "__main__":
    unittest.main()
