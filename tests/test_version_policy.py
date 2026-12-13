"""Verify the portable decision contract and a downstream native writer."""

import json
import shutil
import subprocess
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

from scripts.version_policy import Decision, Scope, advance, choose, override


class VersionPolicyTests(unittest.TestCase):
    def setUp(self):
        self.scope = Scope("example/project", "refs/heads/main", "a" * 40,
                           "b" * 40, "app", "1")

    def finding(self, bump, scope=None):
        return Decision(scope or self.scope, bump, "compatibility finding", ("review/1",))

    def test_highest_finding_is_scoped_to_each_unit(self):
        other = replace(self.scope, unit="library")
        skip, patch, minor = [self.finding(bump) for bump in ("skip", "patch", "minor")]
        major = self.finding("major", other)
        self.assertIs(choose(self.scope, [skip, patch, minor, major]), minor)
        self.assertIs(choose(other, [minor, major]), major)
        self.assertIs(choose(self.scope, [skip]), skip)
        self.assertIsNone(choose(self.scope, [patch], unresolved=True))
        self.assertIsNone(choose(self.scope, [major]))

    def test_override_requires_fresh_scope_and_authorized_owner(self):
        normal = self.finding("minor")
        allowed = dict(owners=frozenset({"owner"}), allowed=frozenset({"major", "minor", "patch"}))
        major = self.finding("major")
        self.assertIs(override(normal, major, actor="owner", **allowed), major)
        for actor, proposed in [
            ("other", major),
            ("owner", self.finding("patch")),
            ("owner", self.finding("major", replace(self.scope, after="c" * 40))),
        ]:
            with self.subTest(actor=actor, proposed=proposed):
                with self.assertRaises(ValueError):
                    override(normal, proposed, actor=actor, **allowed)

    @unittest.skipUnless(shutil.which("npm"), "npm is unavailable")
    def test_npm_exact_prerelease_updates_lockfile_without_tag(self):
        npm = shutil.which("npm.cmd") or shutil.which("npm")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            package = {"name": "leap-version-fixture", "version": "2.5.0-rc.1"}
            lock = {**package, "lockfileVersion": 3, "requires": True, "packages": {"": package}}
            for filename, contents in (("package.json", package), ("package-lock.json", lock)):
                (root / filename).write_text(json.dumps(contents), encoding="utf-8")
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            target = ".".join(map(str, advance((2, 5, 0), "patch"))) + "-rc.1"
            subprocess.run(
                [npm, "version", target, "--no-git-tag-version", "--ignore-scripts",
                 "--workspaces-update=false"],
                cwd=root, check=True, capture_output=True,
            )
            self.assertEqual(json.loads((root / "package.json").read_text())["version"], target)
            actual = json.loads((root / "package-lock.json").read_text())
            self.assertEqual((actual["version"], actual["packages"][""]["version"]), (target, target))
            self.assertEqual(subprocess.check_output(["git", "tag"], cwd=root), b"")
