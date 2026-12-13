#!/usr/bin/env python3
"""Report Framework push decisions and exercise the writer on an isolated Git ref."""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from contextlib import contextmanager
from dataclasses import asdict, dataclass
from pathlib import Path

if __package__:
    from . import release
    from .version_policy import SHA, Decision, Scope, choose
else:
    import release
    from version_policy import SHA, Decision, Scope, choose


REPOSITORY = "mcataloe/leap_framework"
REF = "refs/heads/main"
UNIT = "framework-and-bundled-agent-pack"
POLICY = "docs/version-policy.md"
LEDGER = ".leap/version-events.json"
CANARY = re.compile(r"refs/heads/leap-version-canary/[A-Za-z0-9][A-Za-z0-9._/-]*")
VERSION = "VERSION.md"
MANIFEST = "agent-pack/manifests/latest.json"
CHANGELOGS = {"CHANGELOG.md", "agent-pack/CHANGELOG.md"}
RECORD_FILES = {VERSION, MANIFEST, "agent-pack/README.md", *CHANGELOGS}
DOC_PATCH_PREFIXES = ("docs/examples/", "docs/user/")


def git(root: Path, *args: str, allowed: tuple[int, ...] = (0,)) -> subprocess.CompletedProcess:
    process = subprocess.run(["git", *args], cwd=root, capture_output=True)
    if process.returncode not in allowed:
        raise ValueError(f"git {args[0]} failed: {process.stderr.decode(errors='replace').strip()}")
    return process


def output(root: Path, *args: str) -> str:
    return git(root, *args).stdout.decode("utf-8").strip()


def object_bytes(root: Path, commit: str, path: str) -> bytes:
    return git(root, "show", f"{commit}:{path}").stdout


def commit_id(root: Path, ref: str) -> str:
    return output(root, "rev-parse", "--verify", "--end-of-options", f"{ref}^{{commit}}")


def first_parent(root: Path, lower: str, upper: str) -> list[str]:
    if lower == upper:
        return []
    history = output(root, "rev-list", "--first-parent", "--reverse", f"{lower}..{upper}").splitlines()
    if not history or commit_id(root, history[0] + "^1") != lower:
        raise ValueError("the event does not follow the expected first-parent history")
    return history


def changed_paths(root: Path, before: str, after: str) -> set[str]:
    raw = git(root, "diff", "--name-only", "--no-renames", "-z", before, after, "--").stdout
    return set(raw.decode("utf-8").split("\0")) - {""}


@dataclass(frozen=True)
class Push:
    repository: str
    ref: str
    before: str
    after: str
    forced: bool
    created: bool
    deleted: bool

    @classmethod
    def from_payload(cls, payload: dict) -> Push:
        repository = payload["repository"]
        if isinstance(repository, dict):
            repository = repository["full_name"]
        event = cls(repository, *(payload[key] for key in ("ref", "before", "after",
                                                          "forced", "created", "deleted")))
        if event.repository != REPOSITORY or event.ref != REF:
            raise ValueError("push is outside the Framework's configured scope")
        if any(not isinstance(v, bool) for v in (event.forced, event.created, event.deleted)):
            raise ValueError("push flags must be booleans")
        if any(not isinstance(sha, str) or not SHA.fullmatch(sha) for sha in (event.before, event.after)):
            raise ValueError("push requires full Git commit IDs")
        return event

    @property
    def identity(self) -> str:
        key = [self.repository, self.ref, self.before, self.after]
        return hashlib.sha256(json.dumps(key, separators=(",", ":")).encode()).hexdigest()

    def scope(self, root: Path) -> Scope:
        policy = output(root, "rev-parse", f"{self.after}:{POLICY}")
        return Scope(self.repository, self.ref, self.before, self.after, UNIT, policy)

    def paths(self, root: Path) -> set[str]:
        if self.forced or self.created or self.deleted or self.before == self.after:
            raise ValueError("push requires an ordinary forward update of the configured branch")
        history = first_parent(root, self.before, self.after)
        parent = self.before
        for commit in history:
            if LEDGER in changed_paths(root, parent, commit):
                raise ValueError("source push modifies the version receipt ledger")
            parent = commit
        return changed_paths(root, self.before, self.after)


def version_at(root: Path, commit: str) -> str:
    text = object_bytes(root, commit, VERSION).decode()
    line = next((line for line in text.splitlines() if line.startswith("Current version: ")), "")
    version = line.removeprefix("Current version: ")
    if not release.VERSION_RE.fullmatch(version):
        raise ValueError(f"{commit} has no supported Framework version")
    return version


def records_at(root: Path, commit: str) -> set[str]:
    manifest = json.loads(object_bytes(root, commit, MANIFEST))
    templates = {f"agent-pack/{item['path']}" for item in manifest["files"] if item.get("template")}
    if any(".." in Path(path).parts or "\\" in path or ":" in path for path in templates):
        raise ValueError("manifest contains an invalid template path")
    return RECORD_FILES | templates


def verified_bookkeeping(root: Path, before: str, after: str, paths: set[str]) -> str | None:
    """Reproduce a legacy candidate or stable promotion and compare the entire diff."""
    if VERSION not in paths:
        return None
    managed = records_at(root, before)
    if not paths <= managed:
        return None
    previous, target = version_at(root, before), version_at(root, after)
    version_file = object_bytes(root, after, VERSION).decode()
    match = re.search(r"^Last updated: (\d{4}-\d{2}-\d{2})\r?$", version_file, re.M)
    if match is None or previous == target:
        return None
    promote = "-candidate." not in target
    kind = None
    if "-candidate." not in previous:
        if promote:
            return None
        kind = next((bump for bump in ("major", "minor", "patch")
                     if release.numeric_candidate(previous, bump) == target), None)
        if kind is None:
            return None
    with tempfile.TemporaryDirectory(prefix="leap-version-records-") as directory:
        copy = Path(directory)
        originals = {path: object_bytes(root, before, path) for path in managed}
        for path, data in originals.items():
            destination = copy / path
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(data)
        try:
            expected = release.change_version(copy, match[1], kind=kind, release=promote)
        except (SystemExit, OSError, ValueError):
            return None
        if expected != target:
            return None
        for path, original in originals.items():
            expected_data = (copy / path).read_bytes().replace(b"\r\n", b"\n")
            actual = object_bytes(root, after, path) if path in paths else original
            if expected_data != actual.replace(b"\r\n", b"\n"):
                return None
            if path in paths and git(root, "diff", "--summary", before, after, "--", path).stdout:
                return None
    return "stable promotion" if promote else "legacy candidate bookkeeping"


def recommend(root: Path, event: Push, assessed: Decision | None = None) -> Decision | None:
    paths = event.paths(root)
    scope = event.scope(root)
    if not paths:
        return Decision(scope, "skip", "No accepted tree changes in the push", (event.after,))
    managed_paths = paths & records_at(root, event.before) if VERSION in paths else set()
    bookkeeping = verified_bookkeeping(root, event.before, event.after, managed_paths)
    substantive = paths - managed_paths if bookkeeping else paths
    if not substantive:
        return Decision(scope, "skip", f"Reproduced {bookkeeping} with the release writer", (event.after,))
    if assessed is not None and (assessed.scope != scope or assessed.bump == "skip"):
        raise ValueError("assessment is stale or attempts to skip substantive changes")

    findings = [assessed] if assessed is not None else []
    if all(path.endswith(".md") and path.startswith(DOC_PATCH_PREFIXES) for path in substantive):
        findings.append(Decision(scope, "patch", "User guide or example documentation maintenance",
                                 tuple(sorted(substantive))))
    return choose(scope, findings)


def load_ledger(root: Path, commit: str) -> dict:
    state = json.loads(object_bytes(root, commit, LEDGER))
    if not SHA.fullmatch(state["baseline"]) or not isinstance(state["receipts"], list):
        raise ValueError("invalid version ledger")
    return state


def cursor(state: dict) -> str:
    return state["receipts"][-1]["event"]["after"] if state["receipts"] else state["baseline"]


def checked_ledger(root: Path, tip: str) -> dict:
    """Check the canary receipt against its prior canary and exact source parents."""
    state = load_ledger(root, tip)
    parents = output(root, "show", "-s", "--format=%P", tip).split()
    if not state["receipts"]:
        if parents != [state["baseline"]] or changed_paths(root, parents[0], tip) != {LEDGER}:
            raise ValueError("unexpected ledger initialization")
        return state

    receipt = state["receipts"][-1]
    event = Push.from_payload(receipt["event"])
    if len(parents) != 2 or parents[1] != event.after:
        raise ValueError("version receipt is not pinned to its captured source commit")
    previous = parents[0]
    before = load_ledger(root, previous)
    if (before["baseline"] != state["baseline"]
            or before["receipts"] != state["receipts"][:-1]
            or receipt["id"] != event.identity
            or receipt["result"] != version_at(root, tip)
            or receipt["previous"] != version_at(root, previous)):
        raise ValueError("unexpected change to the version receipt ledger")
    if cursor(before) != event.before:
        raise ValueError("unsettled push before captured source boundary")
    event.paths(root)
    if not changed_paths(root, event.after, tip) <= records_at(root, event.after) | {LEDGER}:
        raise ValueError("canary changes files outside the version records")

    decision = receipt["decision"]
    if decision["scope"] != asdict(event.scope(root)):
        raise ValueError("version receipt has a stale decision")
    bump = decision["bump"]
    expected = receipt["previous"] if bump == "skip" else release.numeric_candidate(receipt["previous"], bump)
    if expected != receipt["result"]:
        raise ValueError("version receipt does not match the recorded increment")
    if bump == "skip":
        reproducible = recommend(root, event)
        if reproducible is None or reproducible.bump != "skip":
            raise ValueError("version receipt skips a substantive source event")
    return state


def ready(root: Path, tip: str, source_tip: str) -> None:
    if cursor(checked_ledger(root, tip)) != source_tip:
        raise ValueError("unsettled push at the requested source boundary")


def promotion_ready(root: Path, event: Push, live_tip: str, canary: str) -> None:
    if event.after != live_tip:
        raise ValueError("stable candidate has been superseded at the branch tip")
    paths = event.paths(root)
    if verified_bookkeeping(root, event.before, event.after, paths) != "stable promotion":
        raise ValueError("the push is not an exact promotion of the immediately preceding candidate")
    ready(root, canary, event.before)
    if version_at(root, event.before) != version_at(root, canary):
        raise ValueError("prepared candidate differs from the settled canary version")


@contextmanager
def detached(root: Path, tip: str):
    with tempfile.TemporaryDirectory(prefix="leap-version-canary-") as directory:
        worktree = Path(directory) / "tree"
        git(root, "worktree", "add", "--quiet", "--detach", str(worktree), tip)
        try:
            yield worktree
        finally:
            git(root, "worktree", "remove", "--force", str(worktree))


def canary_tip(root: Path, ref: str) -> str:
    if not CANARY.fullmatch(ref):
        raise ValueError("writes require a local refs/heads/leap-version-canary/ ref")
    git(root, "check-ref-format", ref)
    if git(root, "symbolic-ref", "-q", ref, allowed=(0, 1)).returncode == 0:
        raise ValueError("the canary target must be a direct Git ref")
    if f"branch {ref}" in output(root, "worktree", "list", "--porcelain").splitlines():
        raise ValueError("the canary target must not be checked out")
    return commit_id(root, ref)


def write_ledger(worktree: Path, ledger: dict) -> None:
    path = worktree / LEDGER
    if path.is_symlink() or path.parent.is_symlink():
        raise ValueError("ledger must be a regular repository file")
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(ledger, indent=2) + "\n", encoding="utf-8")


def commit_canary(
    root: Path, worktree: Path, ref: str, tip: str, message: str, *, source: str | None = None,
) -> str:
    git(worktree, "add", "-A")
    tree = output(worktree, "write-tree")
    parents = ("-p", tip) if source is None else ("-p", tip, "-p", source)
    result = output(worktree, "-c", "user.name=LEAP Version Canary",
                    "-c", "user.email=leap-canary@example.invalid", "-c", "commit.gpgsign=false",
                    "commit-tree", tree,
                    *parents, "-m", message)
    checked_ledger(root, result)
    git(root, "update-ref", "--no-deref", ref, result, tip)
    return result


def seed(root: Path, ref: str) -> str:
    tip = canary_tip(root, ref)
    if git(root, "cat-file", "-e", f"{tip}:{LEDGER}", allowed=(0, 128)).returncode == 0:
        raise ValueError("canary already has a version ledger")
    with detached(root, tip) as worktree:
        release.cmd_check(worktree)
        write_ledger(worktree, {"baseline": tip, "receipts": []})
        return commit_canary(root, worktree, ref, tip, "Initialize isolated version canary")


def apply(
    root: Path, ref: str, event: Push, date: str, *,
    assessed: Decision | None = None, migration: str | None = None,
) -> dict:
    tip = canary_tip(root, ref)
    state = checked_ledger(root, tip)
    recorded = next((item for item in state["receipts"] if item["id"] == event.identity), None)
    if recorded is not None:
        return recorded

    decision = recommend(root, event, assessed)
    if decision is None:
        raise ValueError("compatibility assessment is unresolved; retain the captured event")
    if cursor(state) != event.before:
        raise ValueError("unsettled push before captured source boundary; recover its captured event")
    if decision.bump == "major":
        if not migration or migration not in event.paths(root) or migration not in decision.evidence:
            raise ValueError("major requires the migration guide from the accepted, assessed change")

    previous = version_at(root, tip)
    version_text = object_bytes(root, tip, VERSION).decode()
    updated = re.search(r"^Last updated: (\d{4}-\d{2}-\d{2})\r?$", version_text, re.M)
    if updated is None:
        raise ValueError("settled canary version has no date")
    with detached(root, event.after) as worktree:
        release.cmd_check(worktree)
        for path, contents in release.candidate_records(worktree, previous, updated[1]).items():
            path.write_text(contents, encoding="utf-8")
        result = previous
        if decision.bump != "skip":
            result = release.change_version(worktree, date, kind=decision.bump, expect=previous,
                                            migration=migration)
        release.cmd_check(worktree)
        receipt = {"id": event.identity, "event": asdict(event), "decision": asdict(decision),
                   "previous": previous, "result": result, "date": date}
        state["receipts"].append(receipt)
        write_ledger(worktree, state)
        commit_canary(root, worktree, ref, tip, f"Settle LEAP version event {event.identity}",
                      source=event.after)
        return receipt


def read_event(path: Path) -> Push:
    return Push.from_payload(json.loads(path.read_text(encoding="utf-8")))


def stable_release(root: Path, before: str, after: str) -> str:
    """Return the publishable tag for the checked-out accepted tree, or an empty string for a no-op."""
    before = commit_id(root, before)
    after = commit_id(root, after)
    if after != commit_id(root, "HEAD") or output(root, "status", "--porcelain", "-uno"):
        raise ValueError("release validation needs a clean checkout at the accepted commit")
    event = Push(REPOSITORY, REF, before, after, False, False, False)
    paths = event.paths(root)
    if not paths:
        return ""
    previous, target = version_at(root, before), release.cmd_check(root)
    if release.parse(target)[3] is not None or target == previous:
        raise ValueError("this push needs a new stable release number prepared with the change")
    if release.parse(previous)[3] is not None:
        if target != release.release_of(previous):
            raise ValueError("finish the current release candidate before selecting a new release number")
    else:
        increments = {release.release_of(release.numeric_candidate(previous, bump)): bump
                      for bump in ("patch", "minor", "major")}
        if target not in increments:
            raise ValueError(f"{target} is not a single major, minor, or patch advance from {previous}")
        if increments[target] == "major":
            migration = release.stable_migration(target)
            if migration not in paths:
                raise ValueError(f"major release requires a changed migration guide at {migration}")
            release.check_major(root, release.numeric_candidate(previous, "major"), migration)
    return release.TAG_PREFIX + target


def read_assessment(path: Path | None) -> Decision | None:
    if path is None:
        return None
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data["evidence"], list):
        raise ValueError("assessment evidence must be a list of references")
    return Decision(Scope(**data["scope"]), data["bump"], data["reason"], tuple(data["evidence"]))


def report(root: Path, event: Push, assessed: Decision | None = None) -> dict:
    decision = recommend(root, event, assessed)
    baseline = version_at(root, event.before)
    target = None
    if decision is None:
        headline = "Version recommendation pending"
        reason = "The accepted change requires a compatibility assessment."
    elif decision.bump == "skip":
        headline = "No version bump (skip)"
        reason = decision.reason
    else:
        target = release.release_of(release.numeric_candidate(baseline, decision.bump))
        headline = f"{target} ({decision.bump})"
        reason = decision.reason
    return {
        "headline": headline,
        "reason": reason,
        "release_version": target,
        "baseline_version": baseline,
        "id": event.identity,
        "scope": asdict(decision.scope if decision else event.scope(root)),
        "status": "recommended" if decision else "unresolved",
        "decision": asdict(decision) if decision else None,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for command in ("capture", "report", "apply-canary", "check-promotion"):
        child = sub.add_parser(command)
        child.add_argument("event", type=Path)
        if command in ("report", "apply-canary"):
            child.add_argument("--assessment", type=Path, help="trusted operator compatibility assessment")
        if command == "report":
            child.add_argument("--json-output", type=Path, help="also retain the structured decision")
        if command == "apply-canary":
            child.add_argument("canary_ref")
            child.add_argument("--migration-guide")
            child.add_argument("--date", default=dt.datetime.now(dt.timezone.utc).date().isoformat())
        if command == "check-promotion":
            child.add_argument("source_tip")
            child.add_argument("canary_ref")
    sub.add_parser("seed-canary").add_argument("canary_ref")
    check = sub.add_parser("check-ready")
    check.add_argument("canary_ref")
    check.add_argument("source_tip")
    stable = sub.add_parser("check-stable")
    source = stable.add_mutually_exclusive_group(required=True)
    source.add_argument("--before", help="parent of the checked-out PR merge preview")
    source.add_argument("--push", type=Path, help="original GitHub push payload")
    args = parser.parse_args()
    root = release.ROOT
    if args.command == "seed-canary":
        print(seed(root, args.canary_ref))
    elif args.command == "check-ready":
        ready(root, canary_tip(root, args.canary_ref), commit_id(root, args.source_tip))
        print("Version events settled")
    elif args.command == "check-stable":
        if args.push:
            push = read_event(args.push)
            if push.forced or push.created or push.deleted:
                raise ValueError("stable publication requires an ordinary forward push to main")
            print(stable_release(root, push.before, push.after))
        else:
            print(stable_release(root, args.before, "HEAD"))
    else:
        event = read_event(args.event)
        if args.command == "capture":
            print(json.dumps(asdict(event), indent=2))
        elif args.command == "report":
            result = report(root, event, read_assessment(args.assessment))
            if args.json_output:
                args.json_output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
            print(f"{result['headline']}\n\n{result['reason']}")
            if result["decision"]:
                print("Evidence: " + ", ".join(result["decision"]["evidence"]))
        elif args.command == "check-promotion":
            promotion_ready(root, event, commit_id(root, args.source_tip), canary_tip(root, args.canary_ref))
            print("Stable promotion is current")
        else:
            result = apply(root, args.canary_ref, event, args.date,
                           assessed=read_assessment(args.assessment), migration=args.migration_guide)
            print(json.dumps(result, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (KeyError, OSError, TypeError, ValueError) as error:
        sys.exit(f"version events: {error}")
