#!/usr/bin/env python3
"""Build pinned, offline-capable LEAP Skill archives for Codex and Claude Code."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL = "skills/leap/SKILL.md"
RECON_STANDARDS = ("skills/leap-recon/references/standard.md", "prompts/leap-recon-standard.md")
NAME = "leap-native"
DESCRIPTION = "LEAP workflow navigator and pinned Framework references."
REPOSITORY = "https://github.com/mcataloe/leap_framework"
PORTABLE_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
# Select runtime references explicitly. The tests tree contains evaluator prompts and answers.
SOURCE_PATHS = (
    "LICENSE", "README.md", "CHANGELOG.md", "VERSION.md", "skills",
    "docs", "prompts", "templates", "schemas", "examples",
    "agent-pack/README.md", "agent-pack/CHANGELOG.md", "agent-pack/LICENSE",
    "agent-pack/docs", "agent-pack/examples", "agent-pack/manifests", "agent-pack/templates",
    "agent-pack/scripts", "scripts",
)


def git(source: Path, *args: str) -> bytes:
    return subprocess.check_output(["git", *args], cwd=source, stderr=subprocess.PIPE)


def source_files(source: Path, ref: str) -> tuple[str, str, dict[str, bytes]]:
    commit = git(source, "rev-parse", "--verify", "--end-of-options", f"{ref}^{{commit}}").decode().strip()
    tree = git(source, "ls-tree", "-r", "-z", commit, "--", *SOURCE_PATHS)
    files = {}
    names = set()
    for record in tree.split(b"\0"):
        if not record:
            continue
        header, name = record.decode("utf-8").split("\t", 1)
        mode, kind, blob = header.split()
        parts = name.split("/")
        if "__pycache__" in parts:  # 0.14.0 to 0.16.1 shipped one by mistake
            continue
        if (
            mode not in {"100644", "100755"} or kind != "blob"
            or any(not part or part.startswith(".") or part.strip() != part for part in parts)
            or re.search(r'[\\:*?"<>|\x00-\x1f]', name)
            or name.casefold() in names
        ):
            raise ValueError(f"unsupported package path or file type: {name!r}")
        files[name] = git(source, "cat-file", "blob", blob)
        names.add(name.casefold())

    # Only the navigator is required: pins before 0.6.0 have no other Skills, and
    # the archive carries whatever the pinned revision has under skills/.
    for required in ("LICENSE", "VERSION.md", SKILL, "docs/semantic-routing.md"):
        if required not in files:
            raise ValueError(f"pinned checkout is missing {required}")
    # Recon moved into the leap-recon workflow Skill in 0.8.0; older pins keep it in prompts/.
    if not any(path in files for path in RECON_STANDARDS):
        raise ValueError(f"pinned checkout is missing {RECON_STANDARDS[0]}")
    version = re.search(
        rb"^Current version: (\d+\.\d+\.\d+(?:-candidate\.\d+)?)\r?$",
        files["VERSION.md"], re.M,
    )
    if not version:
        raise ValueError("pinned VERSION.md lacks a supported version")
    return commit, version.group(1).decode("ascii"), files


def json_bytes(value: dict) -> bytes:
    return (json.dumps(value, sort_keys=True, indent=2) + "\n").encode("utf-8")


def build_archives(source: Path, ref: str) -> dict[str, bytes]:
    commit, version, files = source_files(source, ref)
    files["SOURCE.json"] = json_bytes({
        "repository": REPOSITORY,
        "commit": commit,
        "version": version,
        "skill_sha256": hashlib.sha256(files[SKILL]).hexdigest(),
    })
    manifest = {
        "name": NAME, "version": version, "description": DESCRIPTION,
        "author": {"name": "LEAP Framework contributors", "url": REPOSITORY},
        "repository": REPOSITORY, "license": "MIT",
    }
    adapters = {
        "codex": {
            "plugin.json": json_bytes({"$schema": PORTABLE_SCHEMA, **manifest}),
            ".codex-plugin/plugin.json": json_bytes({**manifest, "skills": "./skills/"}),
        },
        "claude": {".claude-plugin/plugin.json": json_bytes(manifest)},
    }
    archives = {}
    for provider, adapter in adapters.items():
        buffer = BytesIO()
        with ZipFile(buffer, "w") as archive:
            for path, content in sorted({**files, **adapter}.items()):
                info = ZipInfo(f"{NAME}/{path}", date_time=(1980, 1, 1, 0, 0, 0))
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                archive.writestr(info, content)
        archives[f"leap-{provider}-{version}-{commit[:12]}.zip"] = buffer.getvalue()
    return archives


def write_archives(output: Path, archives: dict[str, bytes]) -> None:
    output.mkdir()
    created = []
    try:
        for name, content in archives.items():
            path = output / name
            with path.open("xb") as handle:
                created.append(path)
                handle.write(content)
    except (OSError, KeyboardInterrupt):
        for path in created:
            path.unlink()
        output.rmdir()
        raise


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ref", required=True, help="Git commit, tag, or ref to pin")
    parser.add_argument("--output", required=True, type=Path, help="new output directory")
    args = parser.parse_args()
    try:
        archives = build_archives(ROOT, args.ref)
        write_archives(args.output, archives)
    except subprocess.CalledProcessError as error:
        print(f"package: {error.stderr.decode('utf-8', errors='replace').strip()}", file=sys.stderr)
        return 1
    except (OSError, ValueError) as error:
        print(f"package: {error}", file=sys.stderr)
        return 1
    for name in archives:
        print(args.output / name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
