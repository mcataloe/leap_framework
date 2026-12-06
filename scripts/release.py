#!/usr/bin/env python3
"""LEAP Framework version and release tool. Standard library only.

  python3 scripts/release.py current            print the current version
  python3 scripts/release.py candidate [--next minor|patch|major]
                                                 bump to the next candidate
  python3 scripts/release.py release [--date YYYY-MM-DD]
                                                 turn the candidate into a release
  python3 scripts/release.py tag                print the release tag, or nothing for a candidate
  python3 scripts/release.py notes [VERSION]    print the CHANGELOG section for a release
  python3 scripts/release.py check              check version records are consistent
  python3 scripts/release.py selftest           run candidate and release on a scratch copy

The version lives in VERSION.md ("Current version:"). A release rolls every
unreleased CHANGELOG section into one "## X.Y.Z - DATE" section.
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TAG_PREFIX = "leap-framework-v"
VERSION_RE = re.compile(r"^(\d+)\.(\d+)\.(\d+)(?:-candidate\.(\d+))?$")
RELEASED_HEADING = re.compile(r"^## \d+\.\d+\.\d+ - \d{4}-\d{2}-\d{2}\s*$")
CANDIDATE_STATUS = "unreleased candidate; no release tag"


def fail(message: str) -> None:
    print(f"release: {message}", file=sys.stderr)
    raise SystemExit(1)


def parse(version: str) -> tuple[int, int, int, int | None]:
    match = VERSION_RE.match(version)
    if not match:
        fail(f"not a valid version: {version!r}")
    major, minor, patch, cand = match.groups()
    return int(major), int(minor), int(patch), int(cand) if cand else None


def next_candidate(version: str, kind: str | None) -> str:
    major, minor, patch, cand = parse(version)
    if cand is not None:
        return f"{major}.{minor}.{patch}-candidate.{cand + 1}"
    if kind is None:
        fail(f"{version} is a release; pass --next minor, patch, or major")
    if kind == "major":
        major, minor, patch = major + 1, 0, 0
    elif kind == "minor":
        minor, patch = minor + 1, 0
    else:
        patch += 1
    return f"{major}.{minor}.{patch}-candidate.1"


def release_of(version: str) -> str:
    major, minor, patch, cand = parse(version)
    if cand is None:
        fail(f"{version} is already a release")
    return f"{major}.{minor}.{patch}"


# --- version records -------------------------------------------------------

def version_file(root: Path) -> Path:
    return root / "VERSION.md"


def current(root: Path) -> str:
    match = re.search(r"^Current version: (\S+)$", version_file(root).read_text(encoding="utf-8"), re.M)
    if not match:
        fail("VERSION.md has no 'Current version:' line")
    parse(match.group(1))
    return match.group(1)


def write_version(root: Path, version: str) -> None:
    path = version_file(root)
    text = path.read_text(encoding="utf-8")
    final = parse(version)[3] is None
    status = f"released; tag {TAG_PREFIX}{version}" if final else CANDIDATE_STATUS
    text = re.sub(r"^Current version: \S+$", f"Current version: {version}", text, count=1, flags=re.M)
    text = re.sub(r"^Status: .*$", f"Status: {status}", text, count=1, flags=re.M)
    path.write_text(text, encoding="utf-8")


# --- CHANGELOG ---------------------------------------------------------------

def changelog(root: Path) -> Path:
    return root / "CHANGELOG.md"


def roll_up(text: str, version: str, date: str) -> str:
    """Demote every section above the last release one level, under a release heading."""
    lines = text.splitlines(keepends=True)
    start = next((i for i, line in enumerate(lines) if line.startswith("## ")), None)
    if start is None:
        fail("CHANGELOG.md has no sections to release")
    end = next((i for i in range(start, len(lines)) if RELEASED_HEADING.match(lines[i])), len(lines))
    if RELEASED_HEADING.match(lines[start]):
        fail("CHANGELOG.md has no unreleased sections above the last release")
    body, fence = [], False
    for line in lines[start:end]:
        if line.lstrip().startswith("```"):
            fence = not fence
        if not fence and re.match(r"^#{2,5} ", line):
            line = "#" + line
            if line.startswith("### "):
                line = re.sub(r"^### Unreleased - ", "### ", line)
                line = re.sub(r" - Unreleased\s*$", "\n", line)
        body.append(line)
    heading = [f"## {version} - {date}\n", "\n"]
    return "".join(lines[:start] + heading + body + lines[end:])


def notes(root: Path, version: str) -> str:
    text = changelog(root).read_text(encoding="utf-8")
    match = re.search(rf"^## {re.escape(version)} - .*?$\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not match or not match.group(1).strip():
        fail(f"CHANGELOG.md has no notes for {version}")
    return match.group(1).strip() + "\n"


# --- commands ----------------------------------------------------------------

def cmd_candidate(root: Path, kind: str | None) -> str:
    version = next_candidate(current(root), kind)
    write_version(root, version)
    return version


def cmd_release(root: Path, date: str) -> str:
    version = release_of(current(root))
    path = changelog(root)
    path.write_text(roll_up(path.read_text(encoding="utf-8"), version, date), encoding="utf-8")
    write_version(root, version)
    return version


def cmd_check(root: Path) -> str:
    version = current(root)
    text = version_file(root).read_text(encoding="utf-8")
    final = parse(version)[3] is None
    expected = f"released; tag {TAG_PREFIX}{version}" if final else CANDIDATE_STATUS
    if f"Status: {expected}" not in text:
        fail(f"VERSION.md status does not match {version}: expected 'Status: {expected}'")
    if final:
        notes(root, version)
    return version


def cmd_selftest() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        copy = Path(tmp) / "repo"
        shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        script = copy / "scripts/release.py"

        def run(*args: str) -> str:
            out = subprocess.run([sys.executable, "-B", str(script), *args], cwd=copy,
                                 capture_output=True, text=True)
            if out.returncode:
                fail(f"selftest: {' '.join(args)} failed: {out.stderr.strip()}")
            return out.stdout.strip()

        start = run("current")
        bumped = run("candidate", "--next", "minor")
        if bumped == start:
            fail("selftest: candidate did not change the version")
        released = run("release", "--date", "2000-01-01")
        if run("tag") != f"{TAG_PREFIX}{released}":
            fail("selftest: tag does not match the release")
        run("check")
        if not run("notes", released):
            fail("selftest: release notes are empty")
        after = run("candidate", "--next", "patch")
        if not after.endswith("-candidate.1"):
            fail("selftest: candidate after a release must start at candidate.1")
        checks = [["tests/check_framework.py"], ["tests/validate_semantic_router.py"],
                  ["tests/validate_execution_roles.py"]]
        for check in checks:
            out = subprocess.run([sys.executable, "-B", *check], cwd=copy, capture_output=True, text=True)
            if out.returncode:
                fail(f"selftest: {check[0]} failed after a release: {out.stdout[-400:]}{out.stderr[-400:]}")
        print(f"release selftest: PASS ({start} -> {bumped} -> {released} -> {after})")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("current")
    cand = sub.add_parser("candidate")
    cand.add_argument("--next", choices=["minor", "patch", "major"])
    rel = sub.add_parser("release")
    rel.add_argument("--date", default=dt.datetime.now(dt.timezone.utc).date().isoformat())
    sub.add_parser("tag")
    note = sub.add_parser("notes")
    note.add_argument("version", nargs="?")
    sub.add_parser("check")
    sub.add_parser("selftest")
    args = parser.parse_args()

    if args.command == "current":
        print(current(ROOT))
    elif args.command == "candidate":
        print(cmd_candidate(ROOT, args.next))
    elif args.command == "release":
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", args.date):
            fail(f"--date must be YYYY-MM-DD, got {args.date!r}")
        print(cmd_release(ROOT, args.date))
    elif args.command == "tag":
        version = current(ROOT)
        if parse(version)[3] is None:
            print(f"{TAG_PREFIX}{version}")
    elif args.command == "notes":
        print(notes(ROOT, args.version or current(ROOT)), end="")
    elif args.command == "check":
        print(f"Version records: PASS ({cmd_check(ROOT)})")
    elif args.command == "selftest":
        cmd_selftest()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
