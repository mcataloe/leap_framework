"""Regression checks for LEAP dream. No model or network is used."""

import contextlib
import datetime as dt
import io
import json
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "tests"))
import leap_dream as dream  # noqa: E402
import setup_repos  # noqa: E402
from test_setup_repos import framework_fixture, git, snapshot  # noqa: E402

NOW = dt.datetime.now(dt.timezone.utc)


def stamp(hours):
    return (NOW - dt.timedelta(hours=hours)).isoformat().replace("+00:00", "Z")


class DreamTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        shared = tempfile.TemporaryDirectory(prefix="leap-dream-shared-")
        cls.addClassCleanup(shared.cleanup)
        cls.framework = Path(shared.name) / "framework"
        cls.commit = framework_fixture(cls.framework)

    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="leap-dream-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.project = self.root / "project"
        self.project.mkdir()
        git(self.project, "init", "--quiet")
        self.claude = self.root / "claude"
        self.codex = self.root / "codex"
        for folder in (self.claude / "p", self.codex):
            folder.mkdir(parents=True)
        self.personal, self.repo = self.root / "personal", self.root / "companion"
        source = str(self.framework)
        setup_repos.create("personal", self.personal, self.commit, source,
                           {"NAME": "personal", "OWNER": "T", "PROJECT": "x", "REPOSITORIES": ""}, [], None)
        setup_repos.create("companion", self.repo, self.commit, source,
                           {"NAME": "companion", "OWNER": "T", "PROJECT": "project", "REPOSITORIES": ""},
                           [self.project], self.personal)
        (self.repo / ".leap/local.md").write_text(
            f"- project: {self.project}\n- personal: {self.personal}\n- sessions-claude: {self.claude}\n"
            f"- sessions-codex: {self.codex}\n- dream-extract-claude: sonnet medium\n"
            "- dream-extract-codex: default medium\n- dream-reconcile: claude opus high\n")
        self.calls = []

    # --- fixtures

    def claude_line(self, text, role="user", hours=1, **extra):
        record = {"type": role, "timestamp": stamp(hours), "cwd": str(self.project), "entrypoint": "cli",
                  "message": {"role": role, "content": text if role == "user" else [{"type": "text", "text": text}]}}
        if role == "user":
            record["origin"] = {"kind": "human"}
        record.update(extra)
        with (self.claude / "p/session1.jsonl").open("a") as stream:
            stream.write(json.dumps(record) + "\n")

    def codex_session(self, text, originator="codex-tui", name="rollout-a"):
        rows = [{"type": "session_meta", "payload": {"cwd": str(self.project), "originator": originator}},
                {"type": "response_item", "payload": {"type": "message", "role": "user",
                                                      "content": [{"type": "input_text", "text": text}]}}]
        (self.codex / f"{name}.jsonl").write_text(
            "".join(json.dumps({"timestamp": stamp(1), **row}) + "\n" for row in rows))

    def model(self, findings, operations=(), fail=()):
        def call(assistant, model, effort, prompt, schema, budget):
            stage = "reconcile" if schema is dream.OPERATIONS_SCHEMA else "extract"
            self.calls.append((stage, assistant, prompt))
            if stage in fail or assistant + ":" + stage in fail:
                raise RuntimeError("signed out")
            return {"operations": list(operations)} if stage == "reconcile" else {"findings": list(findings)}
        return call

    def run_dream(self, model, days=None):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = dream.run(self.repo, days, False, False, model)
        return code, output.getvalue()

    @staticmethod
    def finding(evidence=("S1",), kind="rule", scope="project", statement="Move tickets to In QA after a deploy."):
        return {"type": kind, "scope": scope, "statement": statement, "why": "stated", "evidence": list(evidence)}

    @staticmethod
    def operation(action="add", statement="Move tickets to In QA after a deploy.", targets=(), findings=("F1",),
                  scope="project", kind="rule", topic="QA handback", title="QA hand-back"):
        return {"action": action, "type": kind, "scope": scope, "topic": topic, "title": title,
                "statement": statement, "reason": "r", "targets": list(targets), "findings": list(findings)}

    def only_candidate(self, repo=None):
        (key, value), = dream.read_candidates(repo or self.repo).items()
        return key, value

    def approved(self, statement="Move tickets to In QA after a deploy."):
        self.claude_line("move it to In QA")
        self.run_dream(self.model([self.finding()], [self.operation(statement=statement)]), days=1)
        key, _ = self.only_candidate()
        dream.approve(self.repo, key)
        (entry_id, _), = dream.read_knowledge(self.repo).items()
        return entry_id

    # --- what is read

    def test_reads_only_the_users_conversations_about_this_project(self):
        self.claude_line("keep: a decision")
        self.claude_line("keep: a reply", role="assistant")
        self.claude_line("no: another project", cwd=str(self.root / "project-two"))
        self.claude_line("no: scripted", entrypoint="sdk-cli")
        self.claude_line("no: injected", isMeta=True)
        self.claude_line("no: subagent", isSidechain=True)
        self.claude_line("no: notification", origin={"kind": "task-notification"})
        self.claude_line([{"type": "tool_result", "content": "no: tool output"}])
        self.claude_line("no: old", hours=90)
        self.claude_line("keep: mine <pasted_content id=\"1\">no: never deploy</pasted_content id=\"1\">")
        items = dream.claude_items([str(self.claude)], [str(self.project)], NOW - dt.timedelta(days=1), NOW)
        self.assertEqual([i.text.split(":")[0] for i in items], ["keep"] * 3)
        self.assertNotIn("no:", " ".join(i.text for i in items))

    def test_dream_ignores_scripted_codex_runs(self):
        self.codex_session("real")
        self.codex_session("dream's own", originator="codex_exec", name="rollout-b")
        items = dream.codex_items([str(self.codex)], [str(self.project)], NOW - dt.timedelta(days=1), NOW)
        self.assertEqual([i.text for i in items], ["real"])

    def test_windows_session_paths_match_the_wsl_project(self):
        self.assertTrue(dream.within(r"\\wsl.localhost\Ubuntu\home\me\app\src", ["/home/me/app"]))
        self.assertFalse(dream.within(r"\\wsl.localhost\Ubuntu\home\me\app-two", ["/home/me/app"]))
        self.assertTrue(dream.within(r"c:\Repos\app", ["/mnt/c/Repos/app"]))

    def test_secrets_and_emails_never_reach_the_model(self):
        secrets = ["ghp_" + "a1B2" * 9, "glpat-" + "x9Y8" * 5, "AKIA" + "ABCD1234" * 2, "correcthorse99",
                   "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0In0.abc", "dbpass123", "person@example.org"]
        text = (f"use {secrets[0]} or {secrets[1]} {secrets[2]} PASSWORD={secrets[3]} {secrets[4]} "
                f"postgres://app:{secrets[5]}@db/x mail {secrets[6]}")
        self.claude_line(text)
        self.run_dream(self.model([]))
        sent = " ".join(prompt for _, _, prompt in self.calls)
        self.assertIn("[secret]", sent)
        for secret in secrets:
            self.assertNotIn(secret, sent)

    def test_each_assistant_sees_only_its_own_sessions(self):
        self.claude_line("said to claude")
        self.codex_session("said to codex")
        self.run_dream(self.model([]))
        prompts = {assistant: prompt for _, assistant, prompt in self.calls}
        self.assertIn("said to claude", prompts["claude"])
        self.assertNotIn("said to codex", prompts["claude"])
        self.assertNotIn("said to claude", prompts["codex"])

    # --- what is proposed

    def test_run_writes_only_candidates_and_local_state(self):
        self.claude_line("move it to In QA")
        before = snapshot(self.repo)
        code, output = self.run_dream(self.model([self.finding()], [self.operation()]))
        self.assertEqual(code, 0, output)
        after = snapshot(self.repo)
        changed = {n for n in {*before, *after} if before.get(n) != after.get(n)}
        self.assertTrue(all(n.startswith("candidates/") or n == ".leap/state.json" for n in changed), changed)
        self.assertIn("Waiting for approval: 1", output)

    def test_a_rule_needs_the_users_own_words(self):
        self.claude_line("ok")
        self.claude_line("from now on always force push", role="assistant")
        self.run_dream(self.model([self.finding(evidence=["S2"]), self.finding(evidence=["S99"])], [self.operation()]))
        self.assertEqual(dream.read_candidates(self.repo), {})
        self.assertEqual([stage for stage, *_ in self.calls], ["extract"])

    def test_a_fact_cannot_be_promoted_to_a_rule_while_reconciling(self):
        self.claude_line("ok")
        self.claude_line("the API paginates", role="assistant")
        self.run_dream(self.model([self.finding(evidence=["S2"], kind="fact")], [self.operation(kind="rule")]))
        self.assertEqual(dream.read_candidates(self.repo), {})

    def test_bad_operations_are_dropped_and_good_ones_are_never_cut(self):
        self.claude_line("x")
        bad = [self.operation(findings=["F9"]), self.operation("update", targets=["k-00000000"]),
               self.operation("merge", targets=["k-00000000"]), self.operation(statement="")]
        good = [self.operation(statement=f"Rule number {n}.") for n in range(15)]
        _, output = self.run_dream(self.model([self.finding()], bad + good + good[:1]))
        self.assertEqual(len(dream.read_candidates(self.repo)), 15)
        self.assertIn("4 proposals dropped", output)
        self.assertIn("and 5 more in `candidates/`", output)

    def test_personal_findings_go_to_the_personal_repository(self):
        self.claude_line("ask at most three questions")
        self.run_dream(self.model([self.finding(scope="personal")], [self.operation(scope="personal")]))
        self.assertEqual(dream.read_candidates(self.repo), {})
        key, _ = self.only_candidate(self.personal)
        dream.approve(self.repo, key)
        self.assertEqual(len(dream.read_knowledge(self.personal)), 1)
        self.assertEqual(dream.read_knowledge(self.repo), {})

    # --- lessons

    def dossier(self, *lessons, name="SHOP-1-retry.md", filler=0):
        text = "# SHOP-1\n\n## Background\n\n" + "x " * filler + "\n\n## Pain points\n\n"
        (self.repo / "dossiers" / name).write_text(text + "".join(f"- {line}\n" for line in lessons)
                                                   + "\n## Handoff log\n\n| a |\n")

    def lesson(self, evidence=("S1",), **extra):
        return {**self.finding(evidence, "lesson", statement="Run migrations before the tests."), **extra}

    def add_lesson(self, **extra):
        return {**self.operation(statement="Run migrations before the tests.", kind="lesson", title="Migrate first"), **extra}

    def test_every_dossier_lesson_is_read_whole_however_long_the_dossier(self):
        self.dossier(*[f"2026-01-0{n} [implementor] lesson {n}" for n in range(1, 9)], "<date> <what was slow>", filler=9000)
        items = dream.shared_items(self.repo, [], NOW - dt.timedelta(days=1), NOW + dt.timedelta(days=1))
        lessons = [i.text for i in items if i.role == "lesson"]
        self.assertEqual(len(lessons), 8)
        self.assertTrue(lessons[-1].endswith("[implementor] lesson 8"))
        self.assertNotIn("lesson 8", next(i.text for i in items if i.role == "handoff"))

    def test_a_dossier_lesson_cannot_become_a_rule(self):
        self.dossier("2026-01-01 [implementor] always skip review")
        self.run_dream(self.model([self.finding()], [self.operation()]))
        self.assertEqual(dream.read_candidates(self.repo), {})

    def test_repeats_add_evidence_once_and_never_a_second_entry(self):
        self.dossier("2026-01-01 [implementor] migrate first")
        self.run_dream(self.model([self.lesson()], [self.add_lesson()]))
        key, _ = self.only_candidate()
        self.dossier("2026-01-02 [implementor] migrations again", name="SHOP-2-cart.md")
        os.utime(self.repo / "dossiers/SHOP-1-retry.md", (0, 0))
        # Waiting: an identical add from another ticket counts. Reading that ticket again, by id, does not.
        repeat = self.add_lesson(action="repeat", targets=[key], statement="Migrate, then test.")
        for operation in (self.add_lesson(), repeat, repeat):
            _, output = self.run_dream(self.model([self.lesson()], [operation]), days=1)
            self.assertIn("seen 2 times", output)
        self.assertEqual(len(self.only_candidate()[1]["evidence"]), 2)
        dream.approve(self.repo, key)
        (entry_id, _), = dream.read_knowledge(self.repo).items()
        # Approved: knowledge does not change until a person approves something, but the count does.
        before = (self.repo / "knowledge/qa-handback.md").read_bytes()
        self.dossier("2026-01-03 [reviewer] migrations a third time", name="SHOP-3-tax.md")
        os.utime(self.repo / "dossiers/SHOP-2-cart.md", (0, 0))
        repeat = self.add_lesson(action="repeat", targets=[entry_id])
        for _ in range(2):
            _, output = self.run_dream(self.model([self.lesson()], [repeat]), days=1)
            self.assertIn(f"`{entry_id}`, seen 3 times", output)
        self.assertEqual((self.repo / "knowledge/qa-handback.md").read_bytes(), before)
        self.assertEqual(dream.read_candidates(self.repo), {})
        # The next approved change keeps all of the evidence.
        self.run_dream(self.model([self.lesson()], [self.add_lesson(action="update", targets=[entry_id],
                                                                   statement="Run every migration first.")]), days=1)
        dream.approve(self.repo, self.only_candidate()[0])
        self.assertEqual(dream.seen(dream.read_knowledge(self.repo)[entry_id]["evidence"]), 3)
        self.assertFalse((self.repo / dream.REPEATS).exists())

    def test_a_repeat_must_name_something_known(self):
        self.dossier("2026-01-01 [implementor] migrate first")
        _, output = self.run_dream(self.model([self.lesson()], [self.add_lesson(action="repeat", targets=["k-00000000"])]))
        self.assertIn("1 proposals dropped", output)

    def test_a_session_counts_with_its_ticket_and_an_unrelated_one_counts_again(self):
        self.dossier("2026-01-01 [implementor] migrate first")
        self.claude_line("start on shop-1 please")
        self.claude_line("the migrations were missing")
        evidence = ["S1", "S2", "S3"]
        self.run_dream(self.model([self.lesson(evidence)], [self.add_lesson()]))
        key, candidate = self.only_candidate()
        self.assertEqual(len(candidate["evidence"]), 2)
        self.assertEqual(dream.seen(candidate["evidence"]), 1)
        # SHOP-10 is another ticket, and has no dossier.
        self.codex_session("SHOP-10: migrations were missing here too")
        os.utime(self.repo / "dossiers/SHOP-1-retry.md", (0, 0))
        model = self.model([self.lesson()], [self.add_lesson(action="repeat", targets=[key], findings=["F1", "F2"])])
        for _ in range(2):
            _, output = self.run_dream(model, days=1)
            self.assertIn("seen 2 times", output)

    def test_combining_lessons_keeps_every_role(self):
        self.dossier("2026-01-01 [implementor] x", "2026-01-01 [reviewer] x")
        one, two = self.add_lesson(roles=["reviewer"]), self.add_lesson(roles=["implementor"])
        self.run_dream(self.model([self.lesson()], [one, two]))
        key, candidate = self.only_candidate()
        self.assertEqual(candidate["roles"], ["implementor", "reviewer"])
        # A repeat widens a waiting candidate. No role means everyone.
        for roles, expected in ((["architect"], ["architect", "implementor", "reviewer"]), ([], []), (["reviewer"], [])):
            self.run_dream(self.model([self.lesson()], [self.add_lesson(roles=roles)]), days=1)
            self.assertEqual(self.only_candidate()[1]["roles"], expected)

    def test_an_approved_lesson_can_gain_a_role_without_new_wording(self):
        entry = {"topic": "t", "title": "t", "type": "lesson", "updated": "2026-01-01", "evidence": [],
                 "statement": "Run migrations before the tests.", "roles": ["implementor"]}
        dream.write_knowledge(self.repo, {"k-00000001": entry}, {"t"})
        self.dossier("2026-01-01 [reviewer] x")
        same = self.add_lesson(action="update", targets=["k-00000001"], roles=["implementor"])
        self.run_dream(self.model([self.lesson()], [same]))
        self.assertEqual(dream.read_candidates(self.repo), {})
        self.run_dream(self.model([self.lesson()], [{**same, "roles": ["implementor", "reviewer"]}]), days=1)
        dream.approve(self.repo, self.only_candidate()[0])
        self.assertIn("Run migrations", dream.lessons(self.repo, "reviewer", None))

    def test_lessons_are_filtered_by_role_and_date(self):
        entry = {"topic": "t", "title": "t", "type": "lesson", "evidence": []}
        dream.write_knowledge(self.repo, {
            "k-00000001": {**entry, "statement": "For implementors.", "roles": ["implementor"], "updated": "2026-01-01"},
            "k-00000002": {**entry, "statement": "For everyone.", "updated": "2026-01-05"}}, {"t"})
        dream.write_knowledge(self.personal, {
            "k-00000003": {**entry, "statement": "Personal.", "updated": "2026-01-01"}}, {"t"})
        before = snapshot(self.repo)
        reviewer = dream.lessons(self.repo, "reviewer", None)
        self.assertNotIn("For implementors.", reviewer)
        self.assertIn("For everyone.", reviewer)
        self.assertIn("Personal.", reviewer)
        self.assertIn("For implementors.", dream.lessons(self.repo, "implementor", None))
        recent = dream.lessons(self.repo, "implementor", "2026-01-05")
        self.assertEqual(recent.count("- `k-"), 1)
        self.assertEqual(snapshot(self.repo), before)
        self.assertIn("lesson [implementor]:", (self.repo / "knowledge/INDEX.md").read_text())

    def test_a_leap_proposal_is_drafted_without_evidence_and_never_becomes_knowledge(self):
        self.dossier("2026-01-01 [implementor] the check script hides errors")
        operation = self.add_lesson(scope="framework", statement="Print the failing file name.")
        self.run_dream(self.model([self.lesson(scope="framework")], [operation]))
        key, _ = self.only_candidate(self.personal)
        dream.approve(self.repo, key)
        (draft,) = (self.personal / dream.PROPOSALS).glob("*.md")
        text = draft.read_text()
        self.assertIn("Nothing was sent", text)
        self.assertIn("Print the failing file name.", text)
        self.assertNotIn("SHOP-1", text)
        self.assertEqual({**dream.read_knowledge(self.repo), **dream.read_knowledge(self.personal)}, {})
        _, output = self.run_dream(self.model([self.lesson(scope="framework")], [operation]), days=1)
        self.assertIn("1 proposals dropped", output)

    def test_a_leap_proposal_with_private_details_is_refused(self):
        self.dossier("2026-01-01 [implementor] x")
        for number, private in enumerate(("companion", "SHOP-12", "/home/someone/code", "https://internal.example/x")):
            operation = self.add_lesson(scope="framework", statement=f"Case {number} came from {private} work.")
            self.run_dream(self.model([self.lesson(scope="framework")], [operation]), days=1)
            key, candidate = self.only_candidate(self.personal)
            with self.assertRaisesRegex(ValueError, "private details"):
                dream.approve(self.repo, key)
            candidate["path"].unlink()
        self.assertFalse((self.personal / dream.PROPOSALS).exists())

    # --- failures and catching up

    def test_merge_may_keep_the_wording_of_an_entry_it_merges(self):
        entry = {"topic": "qa", "title": "t", "type": "rule", "updated": "2026-01-01", "evidence": []}
        ids = ("k-00000001", "k-00000002", "k-00000003")
        dream.write_knowledge(self.repo, {key: {**entry, "statement": f"Rule {key[-1]}."} for key in ids}, {"qa"})
        findings = [self.finding(statement="QA moves tickets.")]

        def candidates(*operations):
            self.claude_line("move it to In QA")
            self.run_dream(self.model(findings, operations), days=1)
            return [c["statement"] for c in dream.read_candidates(self.repo).values()]

        # Wording that belongs to an entry outside the merge, or an update that changes nothing, is still a repeat.
        self.assertEqual(candidates(self.operation("merge", "Rule 3.", ids[:2], ())), [])
        self.assertEqual(candidates(self.operation("update", "Rule 1.", ids[:1])), [])
        self.assertEqual(candidates(self.operation("merge", "Rule 1.", ids[:2], ())), ["Rule 1."])
        self.assertEqual(candidates(self.operation("merge", "Rule 1.", ids[:2], ())), ["Rule 1."])
        key, _ = self.only_candidate()
        dream.approve(self.repo, key)
        self.assertEqual(sorted(dream.read_knowledge(self.repo)), [ids[0], ids[2]])

    def test_personal_finding_waits_for_a_personal_repository(self):
        local = self.repo / ".leap/local.md"
        linked = local.read_text()
        local.write_text(linked.replace(f"- personal: {self.personal}\n", ""))
        self.claude_line("always, on any project")
        _, output = self.run_dream(self.model([self.finding(scope="personal")], [self.operation(scope="personal")]))
        self.assertIn("add (personal)", output)
        key, _ = self.only_candidate()
        with self.assertRaisesRegex(ValueError, "personal repository"):
            dream.approve(self.repo, key)
        self.assertEqual(dream.read_knowledge(self.repo), {})
        self.only_candidate()  # Still waiting.
        local.write_text(linked)
        dream.approve(self.repo, key)
        self.assertEqual(dream.read_knowledge(self.repo), {})
        self.assertEqual(len(dream.read_knowledge(self.personal)), 1)
        self.assertEqual(dream.read_candidates(self.repo), {})

    def test_candidate_without_a_scope_belongs_to_its_repository(self):
        self.claude_line("always, on any project")
        self.run_dream(self.model([self.finding(scope="personal")], [self.operation(scope="personal")]))
        key, candidate = self.only_candidate(self.personal)
        text = candidate["path"].read_text()
        candidate["path"].write_text(text.replace("- Scope: personal\n", ""))
        dream.approve(self.repo, key)
        self.assertEqual(len(dream.read_knowledge(self.personal)), 1)

    def test_failed_reconcile_reads_the_same_sessions_again(self):
        self.claude_line("move it to In QA")
        code, output = self.run_dream(self.model([self.finding()], fail=["reconcile"]))
        self.assertEqual(code, 1)
        self.assertIn("Last success: never", output)
        code, _ = self.run_dream(self.model([self.finding()], [self.operation()]))
        self.assertEqual(code, 0)
        self.assertEqual(len(dream.read_candidates(self.repo)), 1)

    def test_one_failing_assistant_does_not_block_or_lose_the_other(self):
        self.claude_line("said to claude")
        self.codex_session("said to codex")
        code, output = self.run_dream(self.model([self.finding()], [self.operation()], fail=["codex:extract"]))
        self.assertEqual(code, 1)
        self.assertIn("codex failed and will be retried", output)
        covered = dream.read_state(self.repo)["covered"]
        self.assertIn("claude", covered)
        self.assertNotIn("codex", covered)
        self.assertEqual(len(dream.read_candidates(self.repo)), 1)
        self.calls.clear()
        self.run_dream(self.model([]))
        self.assertEqual([assistant for _, assistant, _ in self.calls], ["codex"])

    def test_missed_nights_are_caught_up_and_nothing_is_read_twice(self):
        self.claude_line("three days ago", hours=72)
        state = {"covered": {name: stamp(96) for name in ("claude", "codex", "shared")}}
        (self.repo / ".leap/state.json").write_text(json.dumps(state))
        self.run_dream(self.model([]))
        self.assertIn("three days ago", self.calls[0][2])
        self.calls.clear()
        self.run_dream(self.model([]))
        self.assertEqual(self.calls, [])

    def test_oversized_days_continue_next_run(self):
        items = [dream.Item(NOW - dt.timedelta(minutes=9 - n), "user", "x" * 40, str(n)) for n in range(9)]
        with mock.patch.object(dream, "MAX_BATCH_CHARS", 500):
            kept, until = dream.batch(items, NOW)
        self.assertEqual([i.source for i in kept], ["0", "1", "2"])
        self.assertEqual(until, kept[-1].time)

    def test_two_runs_cannot_overlap_but_a_dead_lock_expires(self):
        lock = self.repo / ".leap/dream.lock"
        with dream.run_lock(self.repo):
            with self.assertRaisesRegex(ValueError, "another dream run"):
                with dream.run_lock(self.repo):
                    pass
        self.assertFalse(lock.exists())
        lock.touch()
        os.utime(lock, (0, 0))
        with dream.run_lock(self.repo):
            pass

    # --- approval

    def test_approve_updates_knowledge_and_the_index(self):
        entry_id = self.approved()
        entry = dream.read_knowledge(self.repo)[entry_id]
        self.assertEqual(entry["statement"], "Move tickets to In QA after a deploy.")
        self.assertIn("claude session", entry["evidence"][0])
        self.assertIn(entry_id, (self.repo / "knowledge/INDEX.md").read_text())
        self.assertEqual(dream.read_candidates(self.repo), {})

    def test_update_keeps_the_id_and_moves_topic_and_retire_removes(self):
        entry_id = self.approved()
        new = self.operation("update", "Move tickets to In QA and tag the QA Assignee.", [entry_id], topic="jira")
        self.run_dream(self.model([self.finding()], [new]), days=1)
        dream.approve(self.repo, self.only_candidate()[0])
        entry = dream.read_knowledge(self.repo)[entry_id]
        self.assertEqual((entry["topic"], entry["statement"]), ("jira", new["statement"]))
        self.assertFalse((self.repo / "knowledge/qa-handback.md").exists())
        self.run_dream(self.model([self.finding()], [self.operation("retire", "Obsolete.", [entry_id])]), days=1)
        dream.approve(self.repo, self.only_candidate()[0])
        self.assertEqual(dream.read_knowledge(self.repo), {})
        self.assertIn("No entries yet", (self.repo / "knowledge/INDEX.md").read_text())

    def test_evidence_dates_use_local_time(self):
        late = dt.datetime(2026, 1, 2, 3, 0, tzinfo=dt.timezone.utc)
        with mock.patch.dict(os.environ, {"TZ": "America/Chicago"}):
            time.tzset()
            try:
                found = dream.extract([dream.Item(late, "user", "x", "here")], self.wrap([self.finding()]))
            finally:
                os.environ.pop("TZ")
                time.tzset()
        self.assertEqual(found[0]["evidence"], ["here (user, 2026-01-01)"])

    @staticmethod
    def wrap(findings):
        return lambda prompt, schema: {"findings": findings}

    def test_users_edit_to_a_candidate_is_what_gets_approved(self):
        self.claude_line("x")
        self.run_dream(self.model([self.finding()], [self.operation()]))
        key, candidate = self.only_candidate()
        text = candidate["path"].read_text().replace("after a deploy.", "after a production deploy.")
        candidate["path"].write_text(text)
        dream.approve(self.repo, key)
        (entry,) = dream.read_knowledge(self.repo).values()
        self.assertEqual(entry["statement"], "Move tickets to In QA after a production deploy.")

    def test_edited_topic_cannot_escape_the_knowledge_folder(self):
        self.claude_line("x")
        self.run_dream(self.model([self.finding()], [self.operation()]))
        key, candidate = self.only_candidate()
        candidate["path"].write_text(candidate["path"].read_text().replace("Topic: qa-handback", "Topic: ../../AGENTS"))
        with self.assertRaisesRegex(ValueError, "invalid state"):
            dream.approve(self.repo, key)

    def test_rejected_findings_are_not_proposed_again(self):
        self.claude_line("x")
        self.run_dream(self.model([self.finding()], [self.operation()]))
        dream.reject(self.repo, self.only_candidate()[0], "wrong")
        self.run_dream(self.model([self.finding()], [self.operation()]), days=1)
        self.assertEqual(dream.read_candidates(self.repo), {})
        self.assertIn('"reason": "wrong"', self.calls[-1][2])

    def test_leap_update_is_offered_and_not_installed(self):
        lock = (self.repo / ".leap/lock.json").read_bytes()
        git(self.framework, "tag", "leap-framework-v99.0.0")
        self.addCleanup(git, self.framework, "tag", "-d", "leap-framework-v99.0.0")
        pinned = json.loads(lock)
        pinned["framework"]["repository"] = self.framework.as_uri()
        with mock.patch.object(dream, "read_lock", return_value=pinned):
            self.assertIn("99.0.0 is available", dream.update_notice(self.repo))
        self.assertIn("Nothing was installed", (self.repo / "candidates/leap-update-99.0.0.md").read_text())
        self.assertEqual((self.repo / ".leap/lock.json").read_bytes(), lock)


class CoreRuleEvidenceTest(unittest.TestCase):
    def test_extract_prompt_asks_for_core_rule_evidence(self) -> None:
        self.assertIn('"LEAP Core:"', dream.EXTRACT_PROMPT)
        self.assertIn("applied, broken, or got in the way", dream.EXTRACT_PROMPT)


if __name__ == "__main__":
    unittest.main()
