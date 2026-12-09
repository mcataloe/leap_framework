#!/usr/bin/env python3
"""LEAP Agent Pack version and release tool. Standard library only.

  python3 scripts/release.py current            print the current version
  python3 scripts/release.py candidate [--next minor|patch|major]
                                                 bump to the next candidate
  python3 scripts/release.py release [--date YYYY-MM-DD]
                                                 turn the candidate into a release
  python3 scripts/release.py tag                print the release tag, or nothing for a candidate
  python3 scripts/release.py notes [VERSION]    print the CHANGELOG section for a release
  python3 scripts/release.py check              check version records are consistent
  python3 scripts/release.py selftest           run candidate and release on a scratch copy

The version lives in manifests/latest.json and is mirrored in template metadata
and the README. A candidate bump adds its "## X.Y.Z-candidate.N - Unreleased"
CHANGELOG heading. A release rolls every unreleased CHANGELOG section into one
"## X.Y.Z - DATE" section.
"""
from __future__ import annotations

import argparse
import json
import datetime as dt
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TAG_PREFIX = "leap-agent-pack-v"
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

def manifest_path(root: Path) -> Path:
    return root / "manifests/latest.json"


def load_manifest(root: Path) -> dict:
    return json.loads(manifest_path(root).read_text(encoding="utf-8"))


def current(root: Path) -> str:
    version = load_manifest(root).get("version", "")
    parse(version)
    return version


def status_for(version: str) -> str:
    return f"released; tag {TAG_PREFIX}{version}" if parse(version)[3] is None else CANDIDATE_STATUS


def readme_line(version: str) -> str:
    if parse(version)[3] is None:
        return f"Agent Pack: {version} (released; tag {TAG_PREFIX}{version})"
    return f"Agent Pack: {version} (unreleased; no tag)"


def template_paths(root: Path) -> list[Path]:
    return [root / entry["path"] for entry in load_manifest(root)["files"] if entry.get("template")]


def write_version(root: Path, version: str, date: str) -> None:
    path = manifest_path(root)
    text = path.read_text(encoding="utf-8")
    for key, value in (("version", version), ("lastUpdated", date), ("status", status_for(version))):
        text, count = re.subn(rf'^(  "{key}": )"[^"]*"', rf'\g<1>"{value}"', text, count=1, flags=re.M)
        if count != 1:
            fail(f"manifests/latest.json has no top-level {key!r}")
    path.write_text(text, encoding="utf-8")
    for template in template_paths(root):
        text = template.read_text(encoding="utf-8")
        text, a = re.subn(r"^(  version: ).*$", rf"\g<1>{version}", text, count=1, flags=re.M)
        text, b = re.subn(r"^(  last_updated: ).*$", rf"\g<1>{date}", text, count=1, flags=re.M)
        if a != 1 or b != 1:
            fail(f"{template.relative_to(root)}: metadata has no version or last_updated")
        template.write_text(text, encoding="utf-8")
    readme = root / "README.md"
    text, count = re.subn(r"^Agent Pack: \S+ \(.*\)$", readme_line(version), readme.read_text(encoding="utf-8"),
                          count=1, flags=re.M)
    if count != 1:
        fail("README.md has no 'Agent Pack: <version> (...)' line")
    readme.write_text(text, encoding="utf-8")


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

def add_candidate_heading(root: Path, version: str) -> None:
    path = changelog(root)
    text = path.read_text(encoding="utf-8")
    if re.search(rf"^## {re.escape(version)} ", text, re.M):
        return
    index = text.find("\n## ")
    if index == -1:
        fail("CHANGELOG.md has no sections")
    path.write_text(text[: index + 1] + f"## {version} - Unreleased\n\n" + text[index + 1 :], encoding="utf-8")


def cmd_candidate(root: Path, kind: str | None, date: str) -> str:
    version = next_candidate(current(root), kind)
    write_version(root, version, date)
    add_candidate_heading(root, version)
    return version


def cmd_release(root: Path, date: str) -> str:
    version = release_of(current(root))
    path = changelog(root)
    path.write_text(roll_up(path.read_text(encoding="utf-8"), version, date), encoding="utf-8")
    write_version(root, version, date)
    return version


def cmd_check(root: Path) -> str:
    version = current(root)
    manifest = load_manifest(root)
    if manifest.get("status") != status_for(version):
        fail(f"manifest status does not match {version}: expected {status_for(version)!r}")
    if readme_line(version) not in (root / "README.md").read_text(encoding="utf-8"):
        fail(f"README.md does not say {readme_line(version)!r}")
    if not re.search(rf"^## {re.escape(version)} ", changelog(root).read_text(encoding="utf-8"), re.M):
        fail(f"CHANGELOG.md has no '## {version}' heading")
    if parse(version)[3] is None:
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
        checks = [["scripts/check_pack.py"]]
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
    cand.add_argument("--date", default=dt.datetime.now(dt.timezone.utc).date().isoformat())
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
        print(cmd_candidate(ROOT, args.next, args.date))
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
