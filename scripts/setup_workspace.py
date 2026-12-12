#!/usr/bin/env python3
"""Set up a pinned LEAP onboarding workspace in an existing Git project."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

from package_leap import ROOT, git, json_bytes, source_files

WORKSPACE = Path(".leap/workspace")
ORCHESTRATOR = """# Orchestrator onboarding

1. Read [workspace settings](workspace.json), the project rules named there, and
   the current checkout and work-item evidence. Verify the project and tracker
   before relying on results from a connected app.
2. Read the [orchestrator overlay](framework/agent-pack/templates/execution/orchestrator.md)
   and follow the [orchestrator pattern](framework/docs/agent-orchestration.md).
3. For the first intake, identify ready work and check for an existing handoff.
   Present the intake for approval. Give the lane architect its approved work
   item and [architect onboarding](ARCHITECT.md).
4. Bring back only unresolved material decisions in the configured decision
   channel. Use the [LEAP choice format](framework/docs/user/leap-discovery.md#presenting-choices)
   and the [decision-round rules](framework/docs/agent-orchestration.md#questions-and-decision-requests).
   Record decisions and handoffs in the project's authoritative location.

Workspace settings identify the intended tracker and decision channel. Verify
connector access and apply the project approval rules before acting. A connector
result is evidence. Approval comes from the user or the designated owner.
"""
ARCHITECT = """# Lane architect onboarding

1. Read [workspace settings](workspace.json), the project rules named there, the
   assigned work item's source, and any existing handoff. Verify the target
   checkout and revision.
2. Follow the [architect overlay](framework/agent-pack/templates/execution/architect.md).
   Inspect available evidence before classifying uncertainty with the
   [Materiality Gate](framework/docs/materiality-gate.md).
3. Return the scoped plan, overlap claims, validation needs, and evidence to the
   orchestrator. For an unresolved material decision, include the sources checked
   and why the answer matters now. Send the question to the orchestrator.
4. Record the handoff in the project's authoritative location. Execution follows
   the project's approval gates.
"""


def label(value: str) -> str:
    if not value.strip() or not value.isprintable():
        raise argparse.ArgumentTypeError("provide a nonempty single-line reference")
    return value.strip()


def workspace_files(framework: Path, ref: str, rules: str, tracker: str,
                    decision_channel: str) -> dict[Path, bytes]:
    commit, version, references = source_files(framework, ref)
    for required in (
        "docs/agent-orchestration.md", "docs/materiality-gate.md",
        "docs/user/leap-discovery.md",
        "agent-pack/templates/execution/orchestrator.md",
        "agent-pack/templates/execution/architect.md",
    ):
        if required not in references:
            raise ValueError(f"pinned checkout is missing {required}")
    files = {Path("framework") / name: content for name, content in references.items()}
    files.update({
        Path("ORCHESTRATOR.md"): ORCHESTRATOR.encode("utf-8"),
        Path("ARCHITECT.md"): ARCHITECT.encode("utf-8"),
        Path("workspace.json"): json_bytes({
            "framework": {"commit": commit, "version": version},
            "project_rules": rules,
            "tracker": tracker,
            "decision_channel": decision_channel,
        }),
    })
    return files


def check_existing(workspace: Path, files: dict[Path, bytes]) -> None:
    for relative, content in files.items():
        path = workspace / relative
        if path.resolve() != path or not path.is_file() or path.read_bytes() != content:
            raise ValueError(f"existing workspace differs at {path}; preserve it before setting up another pin")


def write_workspace(workspace: Path, files: dict[Path, bytes]) -> None:
    workspace.mkdir()
    dirs = [workspace]
    written = []
    try:
        for relative, content in files.items():
            target = workspace / relative
            missing = []
            parent = target.parent
            while not parent.exists():
                missing.append(parent)
                parent = parent.parent
            for directory in reversed(missing):
                directory.mkdir()
                dirs.append(directory)
            with target.open("xb") as stream:
                written.append(target)
                stream.write(content)
    except (OSError, KeyboardInterrupt):
        # Roll back files created by this attempt. Preserve any concurrent additions.
        for path in reversed(written):
            path.unlink(missing_ok=True)
        for directory in reversed(dirs):
            try:
                directory.rmdir()
            except OSError:
                break
        raise


def setup(project: Path, framework: Path, ref: str, rules: str, tracker: str,
          decision_channel: str) -> tuple[Path, bool]:
    project = project.resolve(strict=True)
    git_root = Path(os.fsdecode(git(project, "rev-parse", "--show-toplevel")).strip()).resolve()
    if project != git_root:
        raise ValueError(f"use the project checkout root: {git_root}")
    if rules not in {"AGENTS.md", "CLAUDE.md"}:
        raise ValueError("project rules must be AGENTS.md or CLAUDE.md at the project root")
    rule_file = project / rules
    if rule_file.is_symlink() or not rule_file.is_file():
        raise ValueError(f"missing regular project rules file: {rule_file}")

    workspace = project / WORKSPACE
    if workspace.parent.is_symlink() or workspace.is_symlink():
        raise ValueError(f"workspace path includes a symlink: {workspace}")
    files = workspace_files(framework, ref, rules, tracker, decision_channel)
    workspace.parent.mkdir(exist_ok=True)
    try:
        write_workspace(workspace, files)
    except FileExistsError as error:
        if error.filename != str(workspace):
            raise
        check_existing(workspace, files)
        return workspace, False
    return workspace, True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, required=True, help="existing Git project checkout root")
    parser.add_argument("--ref", required=True, help="pinned Framework Git commit, tag, or ref")
    parser.add_argument("--project-rules", choices=("AGENTS.md", "CLAUDE.md"), default="AGENTS.md")
    parser.add_argument("--tracker", type=label, required=True, help="project work tracker or issue list reference")
    parser.add_argument("--decision-channel", type=label, default="orchestrator session",
                        help="where the orchestrator presents decisions")
    args = parser.parse_args()
    try:
        directory, created = setup(args.project, ROOT, args.ref, args.project_rules,
                                   args.tracker, args.decision_channel)
    except subprocess.CalledProcessError as error:
        print(f"workspace: {error.stderr.decode('utf-8', errors='replace').strip()}", file=sys.stderr)
        return 1
    except (OSError, ValueError) as error:
        print(f"workspace: {error}", file=sys.stderr)
        return 1
    print(f"{'Created' if created else 'Verified existing'} workspace: {directory}")
    print(f"Open in the orchestrator session: {directory / 'ORCHESTRATOR.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
