"""Check that the question-review pilot keeps cases and grading data separate."""

import hashlib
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


    def test_independent_evidence_has_the_full_claude_matrix_and_linked_replies(self):
        evidence = TESTS / "question-review-pilot-evidence" / "2026-12-15-independent"
        index = json.loads((evidence / "native-run-index.json").read_text(encoding="utf-8"))
        key = json.loads((TESTS / "question-review-pilot-key.json").read_text(encoding="utf-8"))
        expected = {
            (row["id"], arm)
            for row in key
            for arm in (("optional-unavailable", "mandatory-unavailable") if row["id"] == "Q08"
                        else ("control", "review"))
        }
        observed = set()
        sessions = set()
        linked = set()
        for capture in index["captures"]:
            if capture["provider"] == "claude" and capture["status"] == "captured":
                observed.add((capture["case"], capture["arm"]))
            for turn in capture["turns"]:
                sessions.add(turn["session_digest"])
                if "transcript" in turn:
                    reply = evidence / turn["transcript"]
                    self.assertEqual(reply.parent, evidence)
                    self.assertEqual(
                        hashlib.sha256(reply.read_text(encoding="utf-8").encode("utf-8")).hexdigest(),
                        turn["answer_sha256"],
                    )
                    linked.add(reply)
        self.assertEqual(observed, expected)
        self.assertEqual(len(sessions), index["unique_successful_native_sessions"])
        self.assertEqual(linked, set(evidence.glob("*.txt")))
        self.assertEqual(index["human_reader"], "pending")


if __name__ == "__main__":
    unittest.main()
