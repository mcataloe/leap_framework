#!/usr/bin/env python3
"""Find the companion and project the leap-orchestrator Skill runs for, or refuse.

  preflight.py [--from DIR] [--companion DIR] [--personal DIR] [--json]

Starts from the current folder (or --from), which may be the companion or a project
checkout. From a project it looks, in order, at the companion named with --companion,
the personal repository's companions.md (--personal, or LEAP_PERSONAL), and companion
folders beside the project whose COMPANION.md lists it.

Exit 0 prints the pair and the settings still TBD. Exit 1 refuses: it says what is
missing and how to set it up. It only reads; it never writes anywhere.
Standard library only, Python 3.9 or later.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

LOCK = ".leap/lock.json"
PIN = ".leap/framework"
BINDINGS = "orchestration/bindings.md"
STATE = ".leap/orchestration"
NEEDS = ("skills/leap-orchestrator/SKILL.md", "templates/repos/companion/orchestration/bindings.md")
SETTING = re.compile(r"^- ([a-z][a-z-]*): (.+?)\s*$", re.M)
SETUP = ("python3 <Framework checkout>/scripts/setup_repos.py companion --path <companion> "
         "--ref <release tag> --project <project checkout>")


class Refusal(Exception):
    """The run cannot start; the message says what is missing and what to do."""


def lock_of(folder: Path) -> dict | None:
    path = folder / LOCK
    if not path.is_file():
        return None
    try:
        lock = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return lock if isinstance(lock, dict) and lock.get("schema") == 1 else None


def git_root(folder: Path) -> Path | None:
    try:
        out = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=folder,
                             capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return Path(out.stdout.strip()).resolve() if out.returncode == 0 and out.stdout.strip() else None


def identity(checkout: Path) -> str:
    """host/owner/repo from the origin remote, never with credentials."""
    try:
        out = subprocess.run(["git", "remote", "get-url", "origin"], cwd=checkout,
                             capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        out = None
    if out is None or out.returncode != 0:
        return f"{checkout.name} (local only)"
    match = re.match(r"(?:\w+://)?(?:[^@/]*@)?([^:/]+)(?::\d+)?[:/](.+?)(?:\.git)?/?$", out.stdout.strip())
    return f"{match.group(1)}/{match.group(2)}" if match else checkout.name


def main_checkout(checkout: Path) -> Path:
    """The main checkout a worktree belongs to, or the checkout itself."""
    try:
        out = subprocess.run(["git", "rev-parse", "--git-common-dir"], cwd=checkout,
                             capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return checkout
    if out.returncode != 0 or not out.stdout.strip():
        return checkout
    common = (checkout / out.stdout.strip()).resolve()
    return common.parent if common.name == ".git" else checkout


def settings(path: Path) -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    if path.is_file():
        for key, value in SETTING.findall(path.read_text(encoding="utf-8")):
            found.setdefault(key, []).append(value)
    return found


def lists(companion: Path, project: Path, ident: str) -> bool:
    """Whether a companion names this project checkout or repository."""
    paths = settings(companion / ".leap/local.md").get("project", [])
    if any(Path(p).expanduser().resolve() in (project, main_checkout(project)) for p in paths):
        return True
    text = (companion / "COMPANION.md").read_text(encoding="utf-8") if (companion / "COMPANION.md").is_file() else ""
    return "(local only)" not in ident and f"`{ident}`" in text


def from_personal(personal: Path, project: Path, ident: str) -> list[Path]:
    index = personal / "companions.md"
    if not index.is_file():
        raise Refusal(f"{index} does not exist; is {personal} a LEAP personal repository?")
    found = []
    for line in index.read_text(encoding="utf-8").splitlines()[2:]:
        cells = [c.strip(" `") for c in line.strip().strip("|").split("|")]
        if len(cells) < 2 or not cells[1] or cells[1].startswith("<"):
            continue
        candidate = Path(os.path.expanduser(cells[1]))
        candidate = (candidate if candidate.is_absolute() else personal / candidate).resolve()
        if candidate.is_dir() and lists(candidate, project, ident):
            found.append(candidate)
    return found


def beside(project: Path, ident: str) -> list[Path]:
    """Companions in the folder that holds the project, or that holds a worktree's main checkout."""
    found: list[Path] = []
    for parent in dict.fromkeys((project.parent, main_checkout(project).parent)):
        try:
            folders = sorted(p.resolve() for p in parent.iterdir() if p.is_dir())
        except OSError:
            continue
        for folder in folders:
            lock = lock_of(folder)
            if lock and lock.get("kind") == "companion" and folder not in found and lists(folder, project, ident):
                found.append(folder)
    return found


def resolve(start: Path, companion: Path | None, personal: Path | None) -> tuple[Path, Path | None, str]:
    """Return (companion, project checkout or None, how it was found)."""
    if companion is not None:
        return companion.expanduser().resolve(), None, "named with --companion"
    for folder in (start, *start.parents):
        lock = lock_of(folder)
        if lock is None:
            continue
        if lock.get("kind") == "companion":
            return folder, None, "started in the companion"
        raise Refusal(f"{folder} is a LEAP {lock.get('kind')} repository. "
                      "Start the orchestrator from the project's companion or from a project checkout.")
    project = git_root(start)
    if project is None:
        raise Refusal(f"{start} is neither a LEAP companion nor a project checkout, so there is no project to run for. "
                      f"Start from a project's companion. To create one: {SETUP}")
    ident = identity(project)
    found: list[Path] = []
    how = ""
    if personal is not None:
        found, how = from_personal(personal.expanduser().resolve(), project, ident), "the personal repository's companions.md"
    if not found:
        found, how = beside(project, ident), "a companion beside the project"
    if not found:
        raise Refusal(f"No LEAP companion lists the project {ident} ({project}). The orchestrator needs one, and writes "
                      f"nothing into the project. Create one: {SETUP}. If one exists, name it with --companion, "
                      "or name your personal repository with --personal.")
    if len(found) > 1:
        raise Refusal("Several companions list this project: " + ", ".join(map(str, found)) + ". Name one with --companion.")
    return found[0], project, how


def check(companion: Path) -> dict:
    lock = lock_of(companion)
    if lock is None or lock.get("kind") != "companion":
        raise Refusal(f"{companion} is not a LEAP companion repository (no {LOCK} of kind companion). Create one: {SETUP}")
    version = str(lock.get("framework", {}).get("version", "unknown"))
    missing = [name for name in NEEDS if not (companion / PIN / name).is_file()]
    if missing:
        raise Refusal(f"The companion's LEAP pin ({version}) predates the orchestrator. Update it, then add its bindings: "
                      f"python3 {companion / PIN}/scripts/setup_repos.py update --repo {companion} --apply && "
                      f"python3 {companion / PIN}/scripts/setup_repos.py orchestration --repo {companion}")
    if not (companion / BINDINGS).is_file():
        raise Refusal(f"{companion / BINDINGS} is missing. Add it: "
                      f"python3 {companion / PIN}/scripts/setup_repos.py orchestration --repo {companion}")
    bindings = settings(companion / BINDINGS)
    return {
        "version": version,
        "bindings": str(companion / BINDINGS),
        "unset": sorted(k for k, values in bindings.items() if any(v == "TBD" for v in values)),
        "state": str(companion / STATE),
        "state_ready": (companion / STATE / ".gitignore").is_file(),
        "projects": settings(companion / ".leap/local.md").get("project", []),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--from", dest="start", type=Path, default=Path.cwd())
    parser.add_argument("--companion", type=Path)
    parser.add_argument("--personal", type=Path, default=Path(os.environ["LEAP_PERSONAL"]) if os.environ.get("LEAP_PERSONAL") else None)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        companion, project, how = resolve(args.start.expanduser().resolve(), args.companion, args.personal)
        result = {"companion": str(companion), "found": how, **check(companion)}
        if project is not None:
            result["started_from"] = str(project)
            result["identity"] = identity(project)
    except Refusal as refusal:
        if args.json:
            print(json.dumps({"refused": str(refusal)}))
        else:
            print(f"REFUSED  {refusal}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Companion  {result['companion']} ({result['found']}; LEAP {result['version']})")
        for path in result["projects"]:
            print(f"Project    {path}")
        if not result["state_ready"]:
            print(f"NOTICE     {STATE}/ is missing on this machine; run setup_repos.py orchestration")
        if result["unset"]:
            print("TBD        " + ", ".join(result["unset"]))
        print("READY")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
