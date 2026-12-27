#!/usr/bin/env python3
"""Release tool for the LEAP Framework and bundled Agent Pack.

  python3 scripts/release.py current            print the current version
  python3 scripts/release.py candidate [--next minor|patch|major] [--date YYYY-MM-DD]
                                                 bump to the next candidate
  python3 scripts/release.py advance --kind major|minor|patch --expect VERSION
                                                 advance the numeric version and start candidate.1
  python3 scripts/release.py release [--next major|minor|patch --expect VERSION]
                                                 prepare a stable release
  python3 scripts/release.py tag                print the release tag, or nothing for a candidate
  python3 scripts/release.py notes [VERSION] [--agent-pack]
                                                 print one component's release notes
  python3 scripts/release.py check              check version records are consistent
  python3 scripts/release.py selftest           run candidate and release on a scratch copy

VERSION.md supplies the version and date for both components.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from os import stat_result
from pathlib import Path

if __package__:
    from .version_policy import advance
else:
    from version_policy import advance

ROOT = Path(__file__).resolve().parents[1]
PACK_DIR = "agent-pack"
LOCK_DIR = ".leap-release.lock"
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
    return numeric_candidate(version, kind)


def numeric_candidate(version: str, kind: str) -> str:
    parts = advance(parse(version)[:3], kind)
    return ".".join(map(str, parts)) + "-candidate.1"


def check_major(root: Path, target: str, migration: str | None) -> None:
    if not migration:
        fail("major advance requires an approved migration guide")
    guide = Path(migration)
    if guide.is_absolute() or not guide.is_relative_to("docs") or ".." in guide.parts:
        fail("major migration guide must be a repository-relative path under docs/")
    if not read_record(root, root / guide).strip():
        fail("major migration guide is empty")

    pack = root / PACK_DIR
    manifest = json.loads(read_record(root, pack / "manifests/latest.json"))
    declared = manifest["compatibleLeapFramework"]
    window = re.fullmatch(r">=(\d+\.\d+\.\d+) <(\d+\.\d+\.\d+)", declared)
    if not window:
        fail("unsupported bundled Agent Pack compatibility range")
    lower, upper = (parse(bound)[:3] for bound in window.groups())
    if not lower <= parse(target)[:3] < upper:
        fail(f"bundled Agent Pack compatibility {declared!r} excludes {release_of(target)}")

    for entry in manifest["files"]:
        if not entry.get("template"):
            continue
        path = pack / entry["path"]
        if not path.is_relative_to(pack) or ".." in path.parts:
            fail(f"invalid template path {entry['path']!r}")
        header = read_record(root, path).partition("END_LEAP_AGENT_PACK_TEMPLATE")[0]
        expected = f"  compatible_leap_framework: {json.dumps(declared)}"
        if header.splitlines().count(expected) != 1:
            fail(f"{path}: compatibility differs from bundled manifest")


def release_of(version: str) -> str:
    major, minor, patch, cand = parse(version)
    if cand is None:
        fail(f"{version} is already a release")
    return f"{major}.{minor}.{patch}"


# --- version records -------------------------------------------------------

def version_file(root: Path) -> Path:
    return root / "VERSION.md"


def record_stat(root: Path, path: Path) -> stat_result:
    if path == root or not path.is_relative_to(root) or ".." in path.relative_to(root).parts:
        fail(f"{path}: release record must be inside the checkout")
    relative = path.relative_to(root)
    current_path = root
    for index, part in enumerate(relative.parts, start=1):
        current_path /= part
        info = current_path.lstat()
        leaf = index == len(relative.parts)
        expected_type = stat.S_ISREG if leaf else stat.S_ISDIR
        reparse = getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
        if reparse or not expected_type(info.st_mode):
            fail(f"{current_path}: release records require regular files and unlinked directories")
    if info.st_nlink > 1:
        fail(f"{path}: release record has multiple hard links")
    return info


def read_record(root: Path, path: Path) -> str:
    record_stat(root, path)
    return path.read_text(encoding="utf-8")


def current(root: Path) -> str:
    match = re.search(r"^Current version: (\S+)$", read_record(root, version_file(root)), re.M)
    if not match:
        fail("VERSION.md has no 'Current version:' line")
    parse(match.group(1))
    return match.group(1)


def status_for(version: str) -> str:
    if parse(version)[3] is None:
        return f"released; tag {TAG_PREFIX}{version}"
    return CANDIDATE_STATUS


def validate_date(date: str) -> str:
    try:
        if dt.date.fromisoformat(date).isoformat() == date:
            return date
    except ValueError:
        pass
    fail(f"--date must be a calendar date in YYYY-MM-DD format, got {date!r}")


def replace_field(text: str, prefix: str, value: str, path: Path) -> str:
    text, count = re.subn(
        rf"^{re.escape(prefix)}[^\r\n]*$", lambda _: prefix + value, text, flags=re.M
    )
    if count != 1:
        fail(f"{path}: expected one {prefix.strip()!r} field")
    return text


def version_record(root: Path, version: str, date: str) -> str:
    path = version_file(root)
    text = read_record(root, path)
    for prefix, value in (
        ("Current version: ", version),
        ("Status: ", status_for(version)),
        ("Last updated: ", date),
    ):
        text = replace_field(text, prefix, value, path)
    return text


def pack_records(root: Path, version: str, date: str) -> dict[Path, str]:
    pack = root / PACK_DIR
    manifest = pack / "manifests/latest.json"
    readme = pack / "README.md"
    text = read_record(root, manifest)
    template_entries = [entry for entry in json.loads(text)["files"] if entry.get("template")]
    for key, value in (
        ("version", version),
        ("lastUpdated", date),
        ("status", status_for(version)),
    ):
        suffix = "," if re.search(rf'^  "{key}": .*,$', text, re.M) else ""
        text = replace_field(text, f'  "{key}": ', json.dumps(value) + suffix, manifest)
    records = {manifest: text}

    for entry in template_entries:
        path = pack / entry["path"]
        if not path.is_relative_to(pack) or path in records or path in (readme, changelog(pack)):
            fail(f"{manifest}: invalid template path {entry['path']!r}")
        text = read_record(root, path)
        before, begin, rest = text.partition("LEAP_AGENT_PACK_TEMPLATE:\n")
        header, end, after = rest.partition("END_LEAP_AGENT_PACK_TEMPLATE")
        if not begin or not end:
            fail(f"{path}: missing template metadata")
        header = replace_field(header, "  version: ", version, path)
        header = replace_field(header, "  last_updated: ", date, path)
        records[path] = before + begin + header + end + after

    label = "unreleased; no tag" if parse(version)[3] is not None else status_for(version)
    records[readme] = replace_field(
        read_record(root, readme), "Agent Pack: ", f"{version} ({label})", readme
    )
    return records


# --- CHANGELOG ---------------------------------------------------------------

def changelog(root: Path) -> Path:
    return root / "CHANGELOG.md"


def candidate_records(root: Path, version: str, date: str) -> dict[Path, str]:
    records = pack_records(root, version, date)
    records[version_file(root)] = version_record(root, version, date)
    if parse(version)[3] is not None:
        path = changelog(root / PACK_DIR)
        text = read_record(root, path)
        start = text.find("\n## ")
        if start == -1:
            fail(f"{path}: no changelog sections")
        heading = f"## {version} - Unreleased"
        if heading not in text.splitlines():
            records[path] = text[:start + 1] + f"{heading}\n\n" + text[start + 1:]
    return records


def roll_up(text: str, version: str, date: str, *, empty: str | None = None) -> str:
    """Demote every section above the last release one level, under a release heading."""
    lines = text.splitlines(keepends=True)
    start = next((i for i, line in enumerate(lines) if line.startswith("## ")), None)
    if start is None:
        fail("CHANGELOG.md has no sections to release")
    end = next((i for i in range(start, len(lines)) if RELEASED_HEADING.match(lines[i])), len(lines))
    if RELEASED_HEADING.match(lines[start]):
        if empty is None:
            fail("CHANGELOG.md has no unreleased sections above the last release")
        lines[start:start] = [f"## {version} - {date}\n\n", f"{empty}\n\n"]
        return "".join(lines)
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

class RecoveryError(OSError):
    """A write failed and its recovery files must be kept."""


def apply_records(records: dict[Path, str], staging: Path) -> None:
    root = staging.parent
    identities = set()
    for path in records:
        info = record_stat(root, path)
        identity = (info.st_dev, info.st_ino)
        if info.st_ino and identity in identities:
            fail(f"{path}: duplicate release record")
        identities.add(identity)
    paths = [path.relative_to(root).as_posix() for path in records]
    (staging / "records.json").write_text(json.dumps(paths, indent=2) + "\n", encoding="utf-8")
    staged = []
    for index, (path, text) in enumerate(records.items()):
        original = staging / f"original-{index}"
        updated = staging / f"updated-{index}"
        shutil.copy2(path, original)
        updated.write_bytes(text.encode("utf-8"))
        shutil.copymode(path, updated)
        staged.append((path, original, updated))

    pending = staging / "pending"
    pending.touch(exist_ok=False)
    attempted = []
    try:
        for path, original, updated in staged:
            attempted.append((path, original, updated))
            updated.replace(path)
    except (OSError, KeyboardInterrupt):
        restore_failures = []
        for path, original, updated in reversed(attempted):
            # A failed rename leaves the staged source in place and the target untouched.
            if updated.exists():
                continue
            try:
                restore = staging / "restore"
                shutil.copy2(original, restore)
                restore.replace(path)
            except (OSError, KeyboardInterrupt) as error:
                restore_failures.append((path, error))
        if restore_failures:
            names = ", ".join(path.relative_to(root).as_posix() for path, _ in restore_failures)
            raise RecoveryError(f"could not restore {names}; inspect backups in {staging}") from restore_failures[0][1]
        pending.unlink()
        raise
    pending.unlink()


def change_version(
    root: Path, date: str, *, kind: str | None = None, release: bool = False,
    expect: str | None = None, migration: str | None = None,
) -> str:
    validate_date(date)
    staging = root / LOCK_DIR
    try:
        staging.mkdir()
    except FileExistsError:
        fail(f"release update already in progress or interrupted; inspect {staging}")
    try:
        previous = current(root)
        if expect is not None and expect != previous:
            fail(f"version changed: expected {expect}, found {previous}")
        if release and kind is not None:
            if expect is None or parse(previous)[3] is not None:
                fail("a numeric release requires --expect with the current stable version")
            candidate = numeric_candidate(previous, kind)
            version = release_of(candidate)
            if kind == "major":
                check_major(root, candidate, stable_migration(version))
        elif expect is not None and not release:
            if kind is None:
                fail("numeric advance requires an explicit increment")
            version = numeric_candidate(previous, kind)
            if kind == "major":
                check_major(root, version, migration)
        else:
            version = release_of(previous) if release else next_candidate(previous, kind)
        if release:
            records = pack_records(root, version, date)
            records[version_file(root)] = version_record(root, version, date)
            framework_log = changelog(root)
            pack_log = changelog(root / PACK_DIR)
            records[framework_log] = roll_up(read_record(root, framework_log), version, date)
            records[pack_log] = roll_up(
                read_record(root, pack_log), version, date, empty="No bundled Agent Pack changes.",
            )
        else:
            records = candidate_records(root, version, date)
        apply_records(records, staging)
        return version
    finally:
        # Leave originals and their path map in place until update or rollback completes.
        if not (staging / "pending").exists():
            shutil.rmtree(staging)


def stable_migration(version: str) -> str:
    return f"docs/migrations/{version}.md"


def cmd_check(root: Path) -> str:
    if (root / LOCK_DIR).exists():
        fail(f"release update already in progress or interrupted; inspect {root / LOCK_DIR}")
    version = current(root)
    path = version_file(root)
    text = path.read_text(encoding="utf-8")
    updated = re.search(r"^Last updated: (\S+)$", text, re.M)
    if not updated:
        fail("VERSION.md has no 'Last updated:' line")
    date = validate_date(updated.group(1))
    final = parse(version)[3] is None
    if text != version_record(root, version, date):
        fail(f"VERSION.md status does not match {version}")
    for path, expected in pack_records(root, version, date).items():
        if path.read_text(encoding="utf-8") != expected:
            fail(f"{path.relative_to(root)}: version metadata differs from VERSION.md")
    pack = root / PACK_DIR
    heading = f"## {version} - {date if final else 'Unreleased'}"
    if heading not in changelog(pack).read_text(encoding="utf-8").splitlines():
        fail(f"{PACK_DIR}/CHANGELOG.md: missing {heading!r}")
    if final:
        if heading not in changelog(root).read_text(encoding="utf-8").splitlines():
            fail(f"CHANGELOG.md: missing {heading!r}")
        if not re.search(r"^(- )?To upgrade: *\S", notes(root, version), re.M):
            fail(f"CHANGELOG.md: {version} has no 'To upgrade:' line")
        notes(pack, version)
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
                fail(f"selftest: {' '.join(args)} failed: {out.stdout.strip()} {out.stderr.strip()}")
            return out.stdout.strip()

        start = run("current")
        bumped = run("candidate", "--next", "minor", "--date", "2000-01-01")
        if bumped == start:
            fail("selftest: candidate did not change the version")
        run("check")
        if run("tag"):
            fail("selftest: candidate has a release tag")
        path = changelog(copy)
        text = path.read_text(encoding="utf-8")
        section_start = text.find("\n## ")
        if section_start == -1:
            fail("selftest: Framework changelog has no sections")
        introduction = text[:section_start + 1]
        existing_sections = text[section_start + 1:]
        path.write_text(
            introduction + "## Unreleased - Release self-test\n\nScratch release notes.\n\nTo upgrade: nothing to do.\n\n" + existing_sections,
            encoding="utf-8",
        )
        released = run("release", "--date", "2000-01-01")
        if run("tag") != f"{TAG_PREFIX}{released}":
            fail("selftest: tag does not match the release")
        run("check")
        if not run("notes", released):
            fail("selftest: release notes are empty")
        # Each release includes the separately recorded Agent Pack changes.
        if not run("notes", released, "--agent-pack"):
            fail("selftest: Agent Pack release notes are empty")
        after = run("candidate", "--next", "patch", "--date", "2000-01-02")
        if not after.endswith("-candidate.1"):
            fail("selftest: candidate after a release must start at candidate.1")
        run("check")
        checks = [
            ["tests/check_framework.py", "--agent-pack", PACK_DIR],
            ["tests/validate_semantic_router.py", "--agent-pack", PACK_DIR],
            ["tests/validate_execution_roles.py", "--agent-pack", PACK_DIR],
            [f"{PACK_DIR}/scripts/check_pack.py", "--framework", "."],
        ]
        for check in checks:
            out = subprocess.run([sys.executable, "-B", *check], cwd=copy, capture_output=True, text=True)
            if out.returncode:
                fail(f"selftest: {check[0]} failed after a release: {out.stdout[-400:]}{out.stderr[-400:]}")
        print(f"release selftest: PASS ({start} -> {bumped} -> {released} -> {after})")


def main() -> int:
    today = dt.datetime.now(dt.timezone.utc).date().isoformat()
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("current")
    cand = sub.add_parser("candidate")
    cand.add_argument("--next", choices=["minor", "patch", "major"])
    cand.add_argument("--date", default=today)
    numeric = sub.add_parser("advance")
    numeric.add_argument("--kind", choices=["major", "minor", "patch"], required=True)
    numeric.add_argument("--expect", required=True, help="current version at the inspected revision")
    numeric.add_argument("--migration-guide", help="approved major migration guide under docs/")
    numeric.add_argument("--date", default=today)
    rel = sub.add_parser("release")
    rel.add_argument("--next", choices=["major", "minor", "patch"])
    rel.add_argument("--expect", help="version at the inspected baseline")
    rel.add_argument("--date", default=today)
    sub.add_parser("tag")
    note = sub.add_parser("notes")
    note.add_argument("version", nargs="?")
    note.add_argument("--agent-pack", action="store_true", help="read the bundled Agent Pack changelog")
    sub.add_parser("check")
    sub.add_parser("selftest")
    args = parser.parse_args()

    if args.command == "current":
        print(current(ROOT))
    elif args.command == "candidate":
        print(change_version(ROOT, args.date, kind=args.next))
    elif args.command == "advance":
        print(change_version(ROOT, args.date, kind=args.kind, expect=args.expect,
                             migration=args.migration_guide))
    elif args.command == "release":
        print(change_version(ROOT, args.date, kind=args.next, release=True, expect=args.expect))
    elif args.command == "tag":
        version = current(ROOT)
        if parse(version)[3] is None:
            print(f"{TAG_PREFIX}{version}")
    elif args.command == "notes":
        print(notes(ROOT / PACK_DIR if args.agent_pack else ROOT, args.version or current(ROOT)), end="")
    elif args.command == "check":
        print(f"Version records: PASS ({cmd_check(ROOT)})")
    elif args.command == "selftest":
        cmd_selftest()
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, KeyError, TypeError, ValueError) as error:
        fail(str(error))
