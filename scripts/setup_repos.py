#!/usr/bin/env python3
"""Create and maintain LEAP personal and companion repositories.

  setup_repos.py personal  --path DIR --ref REF [--owner NAME]
  setup_repos.py companion --path DIR --ref REF --project CHECKOUT [--project ...]
                           [--personal DIR] [--name PROJECT] [--owner NAME]
  setup_repos.py local     [--repo DIR] --project CHECKOUT [--personal DIR]
  setup_repos.py sync      [--repo DIR]      copy Skills to where assistants look
  setup_repos.py check     [--repo DIR]      verify the pin, copies and layout, and that no dossier contradicts itself
  setup_repos.py update    [--repo DIR] [--ref REF] [--apply]
  setup_repos.py orchestration [--repo DIR]  add the orchestrator's bindings and state folder to a companion

Each repository carries a pinned copy of the Framework in .leap/framework/, so it
keeps working offline. LEAP changes only .leap/ and the generated Skill copies.
Everything else belongs to the repository's owner after setup. A companion is also
where the orchestrator works: nothing here writes into the project's repositories.
"""

from __future__ import annotations

import argparse
import contextlib
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Iterator
from urllib.parse import unquote

from package_leap import REPOSITORY, ROOT, git, json_bytes, source_files

FRAMEWORK = ".leap/framework"
LOCK = ".leap/lock.json"
LOCAL = ".leap/local.md"
SKILLS_RECORD = ".leap/skills.json"
SKILL_DIRS = (".claude/skills", ".agents/skills")
BINDINGS = "orchestration/bindings.md"
STATE = ".leap/orchestration"
STATE_IGNORE = b"# Orchestrator state for this machine only. Written by setup_repos.py.\n*\n"
STARTERS = "templates/repos"
GLOBAL_AGENTS = "agent-pack/templates/separated/global/AGENTS.md"
TAG = re.compile(r"refs/tags/(leap-framework-v(\d+)\.(\d+)\.(\d+))$")
MANAGED = re.compile(r"<!-- LEAP_MANAGED_SECTION_BEGIN -->.*?<!-- LEAP_MANAGED_SECTION_END -->", re.S)
SETTING = re.compile(r"^- ([a-z][a-z-]*): (.+?)\s*$", re.M)
REQUIRED = {
    "personal": ("AGENTS.md", "preferences.md", "companions.md", "knowledge/INDEX.md", "candidates"),
    "companion": ("AGENTS.md", "COMPANION.md", "knowledge/INDEX.md", "candidates", "dossiers"),
}


def sha(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def remote_git(*args: str) -> str:
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True,
                          env=env, timeout=180).stdout


def is_url(source: str) -> bool:
    return bool(re.match(r"(https?|ssh|file)://|[\w.-]+@[\w.-]+:", source))


@contextlib.contextmanager
def framework_source(source: str | None) -> Iterator[Path]:
    """Yield a Framework Git checkout, cloning to a temporary folder when needed."""
    # Test for .git here: a pinned copy sits inside another repository.
    if source is None and (ROOT / ".git").exists():
        yield ROOT
        return
    source = source or REPOSITORY
    if not is_url(source):
        yield Path(source).resolve(strict=True)
        return
    with tempfile.TemporaryDirectory(prefix="leap-framework-") as temp:
        checkout = Path(temp) / "framework"
        remote_git("clone", "--quiet", "--no-checkout", "--", source, str(checkout))
        yield checkout


def latest_release(source: str) -> tuple[str, str] | None:
    """Return (tag, version) of the newest stable release."""
    found = []
    for line in remote_git("ls-remote", "--tags", "--refs", "--", source).splitlines():
        match = TAG.search(line)
        if match:
            found.append((tuple(int(part) for part in match.groups()[1:]), match.group(1)))
    if not found:
        return None
    version, tag = max(found)
    return tag, ".".join(map(str, version))


def version_key(version: str) -> tuple[int, ...]:
    """Order versions; a candidate sorts before its release."""
    core, _, candidate = version.partition("-candidate.")
    return (*map(int, core.split(".")), int(candidate) if candidate else sys.maxsize)


def read_lock(repo: Path) -> dict:
    path = repo / LOCK
    if not path.is_file():
        raise ValueError(f"not a LEAP repository (missing {LOCK}): {repo}")
    lock = json.loads(path.read_text(encoding="utf-8"))
    if lock.get("schema") != 1 or lock.get("kind") not in REQUIRED:
        raise ValueError(f"unsupported {LOCK} in {repo}")
    return lock


def local_settings(repo: Path) -> dict[str, list[str]]:
    path = repo / LOCAL
    settings: dict[str, list[str]] = {}
    if path.is_file():
        for key, value in SETTING.findall(path.read_text(encoding="utf-8")):
            settings.setdefault(key, []).append(value)
    return settings


def repository_identity(checkout: Path) -> str:
    """Return host/owner/repo from the origin remote, never with credentials."""
    try:
        url = git(checkout, "remote", "get-url", "origin").decode().strip()
    except subprocess.CalledProcessError:
        return f"{checkout.name} (local only)"
    match = re.match(r"(?:\w+://)?(?:[^@/]*@)?([^:/]+)(?::\d+)?[:/](.+?)(?:\.git)?/?$", url)
    return f"{match.group(1)}/{match.group(2)}" if match else checkout.name


def session_folders(kind: str) -> list[Path]:
    """Find assistant session folders, including the Windows side of WSL."""
    homes = [Path.home()]
    users = Path("/mnt/c/Users")
    with contextlib.suppress(OSError):
        homes += sorted(users.iterdir()) if users.is_dir() else []
    found = []
    for home in homes:
        folder = home / kind
        with contextlib.suppress(OSError):
            if folder.is_dir() and os.access(folder, os.R_OK):
                found.append(folder)
    return found


def local_text(projects: list[Path], personal: Path | None) -> str:
    lines = [
        "# This machine only (not committed)", "",
        "Paths and LEAP settings for this machine. One `- key: value` per line.", "",
        "## Paths", "",
        *(f"- project: {path}" for path in projects),
        *([f"- personal: {personal}"] if personal else []),
        *(f"- sessions-claude: {path}" for path in session_folders(".claude/projects")),
        *(f"- sessions-codex: {path}" for path in session_folders(".codex/sessions")),
        "", "Add `- include: <folder>` to let dream read sessions started in another folder.",
        "", "## Dream models", "",
        "Extract: `<model> <effort>`. Reconcile: `<assistant> <model> <effort>`. `default` is the assistant's own default. Remove an extract line to skip that assistant.", "",
        "- dream-extract-claude: sonnet medium",
        "- dream-extract-codex: default medium",
        "- dream-reconcile: claude opus high",
        "- dream-budget-usd: 3",
    ]
    return "\n".join(lines) + "\n"


def starter_files(kind: str, files: dict[str, bytes], values: dict[str, str]) -> dict[str, bytes]:
    prefix = f"{STARTERS}/{kind}/"
    result = {}
    for name, content in files.items():
        if not name.startswith(prefix):
            continue
        relative = name.removeprefix(prefix)
        # The Framework packager rejects dotfiles, so the starter stores this one without its dot.
        relative = ".gitignore" if relative == "gitignore" else relative
        text = re.sub(r"\{\{([A-Z]+)\}\}", lambda m: values[m.group(1)], content.decode("utf-8"))
        result[relative] = text.encode("utf-8")
    if not result:
        raise ValueError(f"this LEAP version has no {kind} starter; choose a newer --ref")
    if kind == "personal":
        result["AGENTS.md"] = files[GLOBAL_AGENTS]
    return result


def lock_bytes(kind: str, name: str, ref: str, commit: str, version: str, files: dict[str, bytes]) -> bytes:
    return json_bytes({
        "schema": 1, "kind": kind, "name": name,
        "framework": {"repository": REPOSITORY, "ref": ref, "commit": commit, "version": version},
        "files": {path: sha(content) for path, content in files.items()},
    })


def write_tree(root: Path, files: dict[str, bytes]) -> None:
    for relative, content in files.items():
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as stream:
            stream.write(content)


def create(kind: str, path: Path, ref: str, source: str | None, values: dict[str, str],
           projects: list[Path], personal: Path | None) -> str:
    path = Path(os.path.abspath(path.expanduser()))
    if path.is_symlink() or (path.exists() and (not path.is_dir() or any(path.iterdir()))):
        raise ValueError(f"{path} already exists and is not empty; nothing was changed")
    for parent in path.parents:
        if (parent / ".git").exists():
            raise ValueError(f"{path} is inside the Git repository {parent}; choose a folder beside it")
    with framework_source(source) as checkout:
        commit, version, files = source_files(checkout, ref)
    tree = starter_files(kind, files, values)
    tree.update({f"{FRAMEWORK}/{name}": content for name, content in files.items()})
    tree[LOCK] = lock_bytes(kind, values["NAME"], ref, commit, version, files)
    tree[LOCAL] = local_text(projects, personal).encode("utf-8")
    if kind == "companion":
        tree[f"{STATE}/.gitignore"] = STATE_IGNORE
    path.parent.mkdir(parents=True, exist_ok=True)
    # Build beside the target and move it into place, so a failure leaves nothing half made.
    staging = Path(tempfile.mkdtemp(prefix=f".{path.name}.", dir=path.parent))
    try:
        write_tree(staging, tree)
        sync(staging)
        subprocess.run(["git", "init", "--quiet"], cwd=staging, check=True, capture_output=True)
        staging.chmod(0o755)
        if path.exists():
            path.rmdir()
        staging.rename(path)
    except BaseException:
        shutil.rmtree(staging, ignore_errors=True)
        raise
    return version


def folder_files(folder: Path) -> dict[str, bytes]:
    return {
        item.relative_to(folder).as_posix(): item.read_bytes()
        for item in sorted(folder.rglob("*"))
        if item.is_file() and "__pycache__" not in item.parts
    }


def digest(files: dict[str, bytes]) -> str:
    return sha(json.dumps({name: sha(content) for name, content in sorted(files.items())}).encode())


def skill_sources(repo: Path) -> dict[str, dict[str, bytes]]:
    folders = [repo / FRAMEWORK / "skills"]
    for personal in local_settings(repo).get("personal", []):
        if Path(personal).is_dir():
            folders.append(Path(personal) / "skills")
    folders.append(repo / "skills")
    skills: dict[str, dict[str, bytes]] = {}
    for folder in folders:
        for skill in sorted(folder.iterdir()) if folder.is_dir() else []:
            if not (skill / "SKILL.md").is_file():
                continue
            if skill.name in skills:
                raise ValueError(f"two Skills are named {skill.name!r}; rename {skill}")
            skills[skill.name] = folder_files(skill)
    return skills


def sync(repo: Path) -> list[str]:
    """Copy Framework, personal and project Skills to each assistant's folder."""
    record_path = repo / SKILLS_RECORD
    record = json.loads(record_path.read_text(encoding="utf-8")) if record_path.is_file() else {}
    skills = skill_sources(repo)
    # Check everything before changing anything.
    for base in SKILL_DIRS:
        for name in {*skills, *record}:
            installed = repo / base / name
            if installed.is_symlink() or (installed.exists() and not installed.is_dir()):
                raise ValueError(f"{installed} is not a generated Skill copy; move it first")
            if installed.is_dir() and digest(folder_files(installed)) not in (
                record.get(name), digest(skills.get(name, {})),
            ):
                raise ValueError(f"{installed} was edited or not made by sync; move your change to skills/ first")
    for base in SKILL_DIRS:
        for name in {*skills, *record}:
            shutil.rmtree(repo / base / name, ignore_errors=True)
        write_tree(repo / base, {f"{name}/{file}": content for name, files in skills.items()
                                 for file, content in files.items()})
    record_path.write_bytes(json_bytes({name: digest(files) for name, files in skills.items()}))
    return sorted(skills)


def pin_problems(repo: Path, lock: dict) -> list[str]:
    present = folder_files(repo / FRAMEWORK)
    problems = [f"{FRAMEWORK}/{name} is missing" for name in lock["files"]
                if name not in present and "__pycache__" not in name.split("/")]
    for name, content in present.items():
        if name not in lock["files"]:
            problems.append(f"{FRAMEWORK}/{name} is not part of the pinned version")
        elif sha(content) != lock["files"][name]:
            problems.append(f"{FRAMEWORK}/{name} was edited")
    return problems


def core_notice(repo: Path, files: dict[str, bytes]) -> str | None:
    """Personal AGENTS.md belongs to its owner, so report a newer LEAP Core instead of writing it."""
    agents = repo / "AGENTS.md"
    ours = MANAGED.search(agents.read_text(encoding="utf-8")) if agents.is_file() else None
    theirs = MANAGED.search(files.get(GLOBAL_AGENTS, b"").decode("utf-8"))
    if ours and theirs and ours.group(0) != theirs.group(0):
        return f"AGENTS.md carries a different LEAP Core; compare it with {FRAMEWORK}/{GLOBAL_AGENTS}"
    return None


def section(text: str, title: str) -> str:
    match = re.search(rf"^## {title}[ \t]*$\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return match.group(1) if match else ""


def table_rows(text: str) -> list[list[str]]:
    """The body rows of a section's Markdown table, without rows still holding template text."""
    lines = [line.strip() for line in text.splitlines() if line.strip().startswith("|")]
    rows = [[cell.strip(" *_`") for cell in line.strip("|").split("|")] for line in lines[2:]]
    return [cells for cells in rows if any(cells) and not cells[0].startswith("<")]


def dossier_contradictions(path: Path, repo: Path) -> list[str]:
    """Statements in one dossier that cannot both be true. An unfilled field is not one."""
    text = path.read_text(encoding="utf-8", errors="replace")
    resume = section(text, "Resume here")

    def field(name: str) -> str:
        match = re.search(rf"^- {name}:[ \t]*(.*(?:\n[ \t]+\S.*)*)", resume, re.M)
        value = match.group(1).strip(" *_`") if match else ""
        return "" if value.startswith("<") else value

    found = []
    status, state = field("Status").lower(), field("Verification state")
    done = re.match(r"done\b", status)
    if done and re.match(r"failed|implemented|not yet implemented", state, re.I):
        found.append(f"status is done, but the verification state is {state}")
    if done:
        left = [cells[1] if len(cells) > 1 else cells[0] for cells in table_rows(section(text, "Resources"))
                if re.match(r"open\b", cells[-1], re.I)]
        if left:
            found.append(f"status is done, but resources are still open: {', '.join(left)}")
    blockers = field("Blockers and approvals still needed")
    if re.match(r"blocked\b", status) and re.fullmatch(r"(none|n/a|-)?\.?", blockers, re.I):
        found.append("status is blocked, but no blocker is named")
    if re.match(r"execution verified\b", state, re.I) and not table_rows(section(text, "Checks")):
        found.append("the verification state is Execution verified, but Checks lists none")
    prose = re.sub(r"^```.*?^```|`[^`\n]*`", "", text, flags=re.M | re.S)
    for target in dict.fromkeys(re.findall(r"\]\(([^)<>\s]+)", prose)):
        name = unquote(target.partition("#")[0])
        if not name or re.match(r"[a-z][a-z0-9+.-]*:|/", name, re.I):
            continue
        # Only links inside this repository resolve the same way on every machine.
        linked = Path(os.path.normpath(path.parent / name))
        if linked.is_relative_to(repo) and not linked.exists():
            found.append(f"it links to a file that does not exist: {target}")
    return found


def dossier_notices(repo: Path) -> list[str]:
    paths = sorted(p for p in (repo / "dossiers").glob("*.md") if p.name != "README.md" and p.is_file())
    return [f"dossiers/{path.name}: {found}" for path in paths for found in dossier_contradictions(path, repo)]


def check(repo: Path) -> tuple[list[str], list[str]]:
    lock = read_lock(repo)
    problems = pin_problems(repo, lock)
    problems += [f"{name} is missing" for name in REQUIRED[lock["kind"]] if not (repo / name).exists()]
    notices = []
    if not (repo / LOCAL).is_file():
        notices.append(f"{LOCAL} is missing; run: setup_repos.py local")
    skills = skill_sources(repo)
    for base in SKILL_DIRS:
        stale = [name for name, files in skills.items()
                 if digest(folder_files(repo / base / name)) != digest(files)]
        if stale:
            notices.append(f"{base} is out of date ({', '.join(stale)}); run: setup_repos.py sync")
    if lock["kind"] == "companion" and not (repo / BINDINGS).is_file():
        notices.append(f"{BINDINGS} is missing; to use the orchestrator, run: setup_repos.py orchestration")
    notice = core_notice(repo, folder_files(repo / FRAMEWORK))
    return problems, notices + ([notice] if notice else []) + dossier_notices(repo)


def release_notes(changelog: str, current: str, target: str) -> str:
    """Return changelog sections newer than the current version, up to the target."""
    sections = []
    for section in re.split(r"(?m)^(?=## )", changelog):
        match = re.match(r"## (\d+\.\d+\.\d+)\b", section)
        if match and version_key(current) < version_key(match.group(1)) <= version_key(target):
            sections.append(section.strip())
    return "\n\n".join(sections)


def update(repo: Path, ref: str | None, source: str | None, apply: bool) -> list[str]:
    lock = read_lock(repo)
    problems = pin_problems(repo, lock)
    if problems:
        raise ValueError("the pinned copy was changed; restore it from Git first:\n  " + "\n  ".join(problems))
    location = source or lock["framework"]["repository"]
    if ref is None:
        latest = latest_release(location)
        if latest is None:
            raise ValueError(f"no LEAP release found at {location}")
        ref = latest[0]
        if version_key(latest[1]) <= version_key(lock["framework"]["version"]):
            return [f"LEAP {lock['framework']['version']} is current (latest release: {latest[1]})"]
    with framework_source(location) as checkout:
        commit, version, files = source_files(checkout, ref)
    old = lock["files"]
    changes = [f"  add     {name}" for name in files if name not in old]
    changes += [f"  change  {name}" for name in files if name in old and old[name] != sha(files[name])]
    changes += [f"  remove  {name}" for name in old if name not in files]
    if not changes and commit == lock["framework"]["commit"]:
        return [f"already pinned to {version} ({commit[:12]})"]
    lines = [f"LEAP {lock['framework']['version']} -> {version} ({commit[:12]})", *changes]
    notes = release_notes(files["CHANGELOG.md"].decode("utf-8"), lock["framework"]["version"], version)
    if notes:
        lines += ["", notes]
    if not apply:
        return lines + ["", "Preview only. Add --apply to install it."]
    new, previous, current = (repo / f"{FRAMEWORK}{suffix}" for suffix in (".new", ".old", ""))
    for leftover in (new, previous):
        if leftover.exists():
            raise ValueError(f"an earlier update stopped early; inspect and remove {leftover}")
    lock_before = (repo / LOCK).read_bytes()
    try:
        write_tree(new, files)
        current.rename(previous)
        new.rename(current)
        (repo / LOCK).write_bytes(lock_bytes(lock["kind"], lock["name"], ref, commit, version, files))
        sync(repo)
    except BaseException:
        if previous.exists():
            shutil.rmtree(current, ignore_errors=True)
            previous.rename(current)
            (repo / LOCK).write_bytes(lock_before)
        shutil.rmtree(new, ignore_errors=True)
        raise
    shutil.rmtree(previous)
    for notice in (repo / "candidates").glob("leap-update-*.md"):
        notice.unlink()
    notice = core_notice(repo, files)
    return lines + ["", "Installed. Review and commit the change."] + ([notice] if notice else [])


def ensure_state(repo: Path) -> bool:
    """Create the git-ignored orchestrator state folder. Its own .gitignore keeps the owner's untouched."""
    state = repo / STATE
    if state.is_symlink() or (state.exists() and not state.is_dir()):
        raise ValueError(f"{state} is not a folder; move it first")
    state.mkdir(exist_ok=True)
    try:
        with (state / ".gitignore").open("xb") as stream:
            stream.write(STATE_IGNORE)
    except FileExistsError:
        return False
    return True


def orchestration(repo: Path) -> list[str]:
    """Add the bindings starter and the state folder to an existing companion. Never overwrites."""
    lock = read_lock(repo)
    if lock["kind"] != "companion":
        raise ValueError(f"the orchestrator works from a companion repository, not a {lock['kind']} one: {repo}")
    starter = repo / FRAMEWORK / STARTERS / "companion" / BINDINGS
    if not starter.is_file():
        raise ValueError(f"LEAP {lock['framework']['version']} has no orchestrator bindings; "
                         "update the pin first: setup_repos.py update --apply")
    lines = []
    bindings = repo / BINDINGS
    if bindings.is_symlink() or (bindings.exists() and not bindings.is_file()):
        raise ValueError(f"{bindings} is not a regular file; move it first")
    if bindings.is_file():
        lines.append(f"Kept     {BINDINGS}")
    else:
        text = starter.read_text(encoding="utf-8").replace("{{PROJECT}}", lock["name"])
        bindings.parent.mkdir(exist_ok=True)
        with bindings.open("x", encoding="utf-8") as stream:
            stream.write(text)
        lines.append(f"Created  {BINDINGS}: fill in its TBD lines, then commit it")
    lines.append(f"{'Created ' if ensure_state(repo) else 'Kept    '} {STATE}/ (git-ignored)")
    return lines


def checkouts(paths: list[Path]) -> list[Path]:
    resolved = []
    for path in paths:
        path = path.expanduser().resolve(strict=True)
        if not (path / ".git").exists():
            raise ValueError(f"not the root of a Git checkout: {path}")
        resolved.append(path)
    return resolved


def personal_repo(path: Path | None) -> Path | None:
    if path is None:
        return None
    path = path.expanduser().resolve(strict=True)
    if read_lock(path)["kind"] != "personal":
        raise ValueError(f"not a LEAP personal repository: {path}")
    return path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    for kind in REQUIRED:
        sub = commands.add_parser(kind)
        sub.add_argument("--path", type=Path, required=True, help="new folder to create")
        sub.add_argument("--ref", required=True, help="Framework release tag or commit to pin")
        sub.add_argument("--source", help="Framework checkout or URL (default: this checkout, or GitHub)")
        sub.add_argument("--owner", default=os.environ.get("USER") or "TBD")
        if kind == "companion":
            sub.add_argument("--project", type=Path, action="append", required=True)
            sub.add_argument("--personal", type=Path)
            sub.add_argument("--name", help="project name (default: the first project's folder)")
    sub = commands.add_parser("local")
    sub.add_argument("--repo", type=Path, default=Path("."))
    sub.add_argument("--project", type=Path, action="append", default=[])
    sub.add_argument("--personal", type=Path)
    for name in ("sync", "check", "orchestration", "update"):
        sub = commands.add_parser(name)
        sub.add_argument("--repo", type=Path, default=Path("."))
    sub.add_argument("--ref", help="release tag or commit (default: the latest release)")
    sub.add_argument("--source", help="Framework checkout or URL (default: the pinned repository)")
    sub.add_argument("--apply", action="store_true", help="install the update instead of previewing it")
    args = parser.parse_args()
    try:
        if args.command in REQUIRED:
            projects = checkouts(getattr(args, "project", []))
            personal = personal_repo(getattr(args, "personal", None))
            values = {
                "NAME": args.path.name, "OWNER": args.owner,
                "PROJECT": (getattr(args, "name", None) or projects[0].name) if projects else args.path.name,
                "REPOSITORIES": "\n".join(f"  - `{repository_identity(path)}`" for path in projects),
            }
            version = create(args.command, args.path, args.ref, args.source, values, projects, personal)
            print(f"Created {args.command} repository: {args.path} (LEAP {version})")
            return 0
        repo = args.repo.expanduser().resolve(strict=True)
        read_lock(repo)
        if args.command == "local":
            text = local_text(checkouts(args.project), personal_repo(args.personal))
            with (repo / LOCAL).open("x", encoding="utf-8") as stream:
                stream.write(text)
            print(f"Created {repo / LOCAL}")
            if read_lock(repo)["kind"] == "companion" and ensure_state(repo):
                print(f"Created {repo / STATE}/")
        elif args.command == "orchestration":
            print("\n".join(orchestration(repo)))
        elif args.command == "sync":
            print("Skills: " + ", ".join(sync(repo)))
        elif args.command == "update":
            print("\n".join(update(repo, args.ref, args.source, args.apply)))
        else:
            problems, notices = check(repo)
            for line in problems:
                print(f"PROBLEM  {line}")
            for line in notices:
                print(f"NOTICE   {line}")
            print("FAIL" if problems else "PASS")
            return 1 if problems else 0
    except subprocess.CalledProcessError as error:
        detail = error.stderr if isinstance(error.stderr, str) else (error.stderr or b"").decode("utf-8", "replace")
        print(f"setup: {detail.strip()}", file=sys.stderr)
        return 1
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        print(f"setup: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
