#!/usr/bin/env python3
"""Static checks for the LEAP Framework repository. Standard library only.

Usage:
    python3 tests/check_framework.py
    python3 tests/check_framework.py --agent-pack agent-pack

Checks:
  - relative Markdown links and anchors resolve
  - docs/leap-core.md has the LEAP Core text markers
  - every LEAP Core rule has exactly one entry in docs/leap-core-rationale.md, and
    the register's recorded word count and ceiling hold (the Agent Pack check uses
    the same ceiling)
  - LEAP Core links use absolute URLs, because Core is copied into other repositories
  - AGENTS.md managed section carries the current LEAP Core text
  - define-once guard: the multi-line planning hierarchy block appears only in
    the canonical files listed in HIERARCHY_ALLOWED
  - every workflow in the semantic routing catalog appears in the workflow
    chooser and the LEAP navigator Skill
  - define-once guard: verification-state definitions appear only in
    docs/execution-routing.md and the LEAP Core copies (STATE_DEFINITION_ALLOWED)
  - every Skill that asks questions carries the canonical question format from
    docs/question-rounds.md, unchanged, in references/question-format.md
  - no compiled Python file is tracked in Git
  - with --agent-pack: the pack's global and combined templates embed the same
    LEAP Core text
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RATIONALE = "docs/leap-core-rationale.md"  # Core word count, ceiling and rule register.
SKILL_MAX_WORDS = 900  # SKILL.md stays small; detail goes in references/.
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
HIERARCHY_ALLOWED = {
    "docs/project-documentation-model.md",
    "docs/maintainer/project-documentation-migration.md",
    "CHANGELOG.md",
    "agent-pack/CHANGELOG.md",  # Preserved Agent Pack release history.
}
CORE_RELATIVE_PATH = re.compile(
    r"\]\((?![a-z]+:)[^)]+\)"  # relative Markdown link
    r"|(?<![\w/.:-])(?:docs|prompts|templates|skills|agent-pack|examples|schemas|scripts|tests)/[\w./-]+"
)
STATE_DEFINITION_ALLOWED = {
    "docs/execution-routing.md",  # canonical definitions
    "docs/leap-core.md",  # LEAP Core short form
    "AGENTS.md",
    "agent-pack/templates/combined/AGENTS.md",
    "agent-pack/templates/separated/global/AGENTS.md",
    "CHANGELOG.md",
    "agent-pack/CHANGELOG.md",
}
STATE_DEFINITION = re.compile(
    r"^\s*[-*]\s*\*\*(?:Execution verified|Partially verified|Implemented — execution unverified|Failed)\*\*\s*[:—-]",
    re.M,
)
HIERARCHY_BLOCK = re.compile(r"Strategic Outcome\s*\n\s*(?:↓|->)", re.M)
CORE_MARKERS = re.compile(r"<!-- LEAP_CORE_TEXT_BEGIN -->(.*?)<!-- LEAP_CORE_TEXT_END -->", re.S)
MANAGED = re.compile(r"<!-- LEAP_MANAGED_SECTION_BEGIN -->(.*?)<!-- LEAP_MANAGED_SECTION_END -->", re.S)
QUESTION_FORMAT = re.compile(
    r"<!-- LEAP_QUESTION_FORMAT_BEGIN -->(.*?)<!-- LEAP_QUESTION_FORMAT_END -->", re.S)
QUESTION_FORMAT_COPY = "references/question-format.md"
NAVIGATOR = "leap"  # Routes to other workflows and asks through them.

errors: list[str] = []


def fail(msg: str) -> None:
    errors.append(msg)


def words(text: str) -> int:
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    return len(re.findall(r"[A-Za-z0-9][\w'’.-]*", text))


def core_units(core: str) -> list[str]:
    """Split LEAP Core into rule units: each bullet, paragraph, numbered list or table.

    Headings are not units. A numbered list or a table is one unit, named by its first line.
    """
    units: list[str] = []
    for block in re.split(r"\n\s*\n", core.strip()):
        lines = [line.rstrip() for line in block.strip().splitlines() if line.strip()]
        if not lines or lines[0].startswith("#"):
            continue
        if lines[0].startswith("|"):
            units.append(" ".join(lines[0].split()))
        elif re.match(r"\d+\.\s", lines[0]):
            units.append(" ".join(re.sub(r"^\d+\.\s+", "", lines[0]).split()))
        elif lines[0].startswith("- "):
            item: list[str] = []
            for line in lines:
                if line.startswith("- ") and item:
                    units.append(" ".join(" ".join(item).split()))
                    item = []
                item.append(line[2:] if line.startswith("- ") else line)
            units.append(" ".join(" ".join(item).split()))
        else:
            units.append(" ".join(" ".join(lines).split()))
    return units


def read_rationale(text: str) -> tuple[dict[str, int], list[dict]]:
    """Return the Size numbers and the register entries of docs/leap-core-rationale.md."""
    size: dict[str, int] = {}
    m = re.search(r"^- Core words: (\d+)\s*$", text, re.M)
    if m:
        size["words"] = int(m.group(1))
    m = re.search(r"^- Ceiling: (\d+) words\b", text, re.M)
    if m:
        size["ceiling"] = int(m.group(1))
    entries: list[dict] = []
    register = text.split("\n## Register\n", 1)
    for chunk in register[1].split("\n### ")[1:] if len(register) == 2 else []:
        title, _, body = chunk.partition("\n")
        entry: dict = {"title": title.strip(), "rules": re.findall(r'^- Rule: "(.+)"\s*$', body, re.M)}
        for name in ("Prevents", "Evidence"):
            f = re.search(rf"^- {name}: (.+)$", body, re.M)
            entry[name.lower()] = f.group(1).strip() if f else ""
        entries.append(entry)
    return size, entries


def rationale_problems(core: str, text: str, pack_ceiling: int | None) -> list[str]:
    """Every Core rule has exactly one register entry, and the recorded size holds."""
    where = RATIONALE
    size, entries = read_rationale(text)
    problems: list[str] = []
    count = words(core)
    if "words" not in size or "ceiling" not in size:
        problems.append(f"{where}: Size section needs '- Core words: N' and '- Ceiling: N words'")
    else:
        if size["words"] != count:
            problems.append(f"{where}: records {size['words']} Core words but LEAP Core is {count}; update the Size section")
        if count > size["ceiling"]:
            problems.append(f"docs/leap-core.md: LEAP Core is {count} words, over the {size['ceiling']}-word ceiling;"
                            " going over needs the owner's approval")
        if pack_ceiling is not None and pack_ceiling != size["ceiling"]:
            problems.append(f"agent-pack/scripts/check_pack.py: CORE_CEILING_WORDS is {pack_ceiling},"
                            f" but {where} sets {size['ceiling']}")
    if not entries:
        problems.append(f"{where}: no register entries")
    units = core_units(core)
    matched = {u: 0 for u in units}
    for entry in entries:
        if not entry["rules"]:
            problems.append(f"{where}: entry '{entry['title']}' names no rule")
        for name in ("prevents", "evidence"):
            if not entry[name]:
                problems.append(f"{where}: entry '{entry['title']}' has no {name.capitalize()} line")
        for key in entry["rules"]:
            hits = [u for u in units if u.startswith(key)]
            if len(key.split()) < 2:
                problems.append(f"{where}: rule '{key}' needs at least two opening words")
            elif len(hits) != 1:
                problems.append(f"{where}: rule '{key}' matches {len(hits)} Core rules; it must match exactly one")
            for u in hits:
                matched[u] += 1
    for unit, n in matched.items():
        if n == 0:
            problems.append(f"docs/leap-core.md: rule without a register entry: '{unit[:70]}'")
        elif n > 1:
            problems.append(f"{where}: rule named by {n} entries: '{unit[:70]}'")
    return problems


def pack_ceiling() -> int | None:
    m = re.search(r"^CORE_CEILING_WORDS = (\d+)", (ROOT / "agent-pack/scripts/check_pack.py").read_text(encoding="utf-8"), re.M)
    return int(m.group(1)) if m else None


def core_from_managed(text: str) -> str | None:
    m = MANAGED.search(text)
    if not m:
        return None
    body = m.group(1)
    idx = body.find("## Purpose")
    return body[idx:].strip() if idx >= 0 else None


def slug(heading: str) -> str:
    s = heading.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def anchors(path: Path) -> set[str]:
    found, seen, in_code = set(), {}, False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.lstrip().startswith(("```", "~~~")):
            in_code = not in_code
            continue
        m = None if in_code else re.match(r"#{1,6}\s+(.*)", line)
        if m:
            base = slug(m.group(1))
            n = seen.get(base, 0)
            seen[base] = n + 1
            found.add(base if n == 0 else f"{base}-{n}")
    return found


def markdown_files() -> list[Path]:
    return sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts)


def check_links() -> None:
    for md in markdown_files():
        text = re.sub(r"(```|~~~).*?\1", "", md.read_text(encoding="utf-8"), flags=re.S)
        text = re.sub(r"`[^`\n]*`", "", text)
        for target in re.findall(r"\]\(<?([^)\s>]+)>?\)", text):
            if re.match(r"[a-z]+:", target):
                continue
            file_part, _, frag = target.partition("#")
            dest = (md.parent / file_part).resolve() if file_part else md
            rel = md.relative_to(ROOT).as_posix()
            if not dest.exists():
                fail(f"{rel}: broken link -> {target}")
            elif frag and dest.suffix == ".md" and frag not in anchors(dest):
                fail(f"{rel}: missing anchor -> {target}")


def catalog_workflows() -> list[str]:
    text = (ROOT / "docs/semantic-routing.md").read_text(encoding="utf-8")
    section = text.split("## Canonical command and help catalog", 1)[1].split("\n## ", 1)[0]
    names = []
    for command in re.findall(r"^\| ((?:Run |Generate )?LEAP [^|]+?) \|", section, re.M):
        name = re.sub(r"^(?:Run |Generate )?LEAP ", "", command).strip()
        if name != "help" and name not in names:
            names.append(name)
    return names


def check_workflow_coverage() -> None:
    names = catalog_workflows()
    if not names:
        fail("docs/semantic-routing.md: no workflows found in the command catalog")
    for rel in ("docs/user/which-leap-workflow.md", "skills/leap/SKILL.md"):
        text = (ROOT / rel).read_text(encoding="utf-8")
        for name in names:
            missing = [w for w in name.split() if not re.search(rf"\b{re.escape(w)}\b", text)]
            if missing:
                fail(f"{rel}: workflow '{name}' from the semantic routing catalog is missing")


def check_skills() -> None:
    for folder in sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir()):
        rel = folder.relative_to(ROOT).as_posix()
        skill = folder / "SKILL.md"
        if not skill.is_file():
            fail(f"{rel}: missing SKILL.md")
            continue
        text = skill.read_text(encoding="utf-8")
        meta = FRONTMATTER.match(text)
        fields = dict(re.findall(r"^(name|description):\s*(.+)$", meta.group(1), re.M)) if meta else {}
        if fields.get("name") != folder.name:
            fail(f"{rel}/SKILL.md: frontmatter name must be {folder.name!r}")
        if not fields.get("description"):
            fail(f"{rel}/SKILL.md: frontmatter description missing")
        if words(text[meta.end():] if meta else text) > SKILL_MAX_WORDS:
            fail(f"{rel}/SKILL.md: over {SKILL_MAX_WORDS} words; move detail to references/")
        # A workflow Skill must reach its own references from SKILL.md.
        refs = folder / "references"
        if refs.is_dir():
            for ref in sorted(refs.glob("*.md")):
                if f"references/{ref.name}" not in text:
                    fail(f"{rel}/SKILL.md: does not link references/{ref.name}")


def check_question_format() -> None:
    canonical = "docs/question-rounds.md"
    m = QUESTION_FORMAT.search((ROOT / canonical).read_text(encoding="utf-8"))
    if not m or not m.group(1).strip():
        fail(f"{canonical}: LEAP_QUESTION_FORMAT markers missing or empty")
        return
    for folder in sorted(p for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").is_file()):
        rel = f"skills/{folder.name}/{QUESTION_FORMAT_COPY}"
        copy = folder / QUESTION_FORMAT_COPY
        if copy.is_file():
            found = QUESTION_FORMAT.search(copy.read_text(encoding="utf-8"))
            if not found or found.group(1) != m.group(1):
                fail(f"{rel}: differs from {canonical}; edit the canonical text, then copy it")
        elif folder.name != NAVIGATOR and "question-rounds.md" in (folder / "SKILL.md").read_text(encoding="utf-8"):
            fail(f"{rel}: missing; this Skill asks questions and must carry the format")


def check_compiled_files() -> None:
    """A tracked compiled file reaches every pinned copy, where Git ignores it and the pin check fails."""
    if not (ROOT / ".git").exists():
        return
    listed = subprocess.run(["git", "ls-files", "*.pyc"], cwd=ROOT, capture_output=True, text=True, check=True)
    for name in listed.stdout.splitlines():
        fail(f"{name}: compiled file is tracked; run git rm --cached on it")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--agent-pack", type=Path, help="path to the Agent Pack directory")
    args = parser.parse_args()

    check_links()
    check_workflow_coverage()
    check_skills()
    check_question_format()
    check_compiled_files()

    core_doc = (ROOT / "docs/leap-core.md").read_text(encoding="utf-8")
    m = CORE_MARKERS.search(core_doc)
    core = m.group(1).strip() if m else ""
    if not core:
        fail("docs/leap-core.md: LEAP_CORE_TEXT markers missing or empty")
    else:
        for problem in rationale_problems(core, (ROOT / RATIONALE).read_text(encoding="utf-8"), pack_ceiling()):
            fail(problem)
    for ref in CORE_RELATIVE_PATH.findall(core):
        fail(f"docs/leap-core.md: LEAP Core uses a repository-relative path {ref!r}; use an absolute URL")

    agents_core = core_from_managed((ROOT / "AGENTS.md").read_text(encoding="utf-8"))
    if agents_core != core:
        fail("AGENTS.md: managed section does not match docs/leap-core.md")

    for md in markdown_files():
        rel = md.relative_to(ROOT).as_posix()
        if rel not in HIERARCHY_ALLOWED and HIERARCHY_BLOCK.search(md.read_text(encoding="utf-8")):
            fail(f"{rel}: restates the planning hierarchy block; link to docs/project-documentation-model.md instead")
        if rel not in STATE_DEFINITION_ALLOWED and STATE_DEFINITION.search(md.read_text(encoding="utf-8")):
            fail(f"{rel}: restates a verification-state definition; link to docs/execution-routing.md section 5 instead")

    if args.agent_pack:
        for tpl in ("templates/separated/global/AGENTS.md", "templates/combined/AGENTS.md"):
            path = args.agent_pack / tpl
            if not path.is_file():
                fail(f"agent pack: missing {tpl}")
            elif core_from_managed(path.read_text(encoding="utf-8")) != core:
                fail(f"agent pack: {tpl} LEAP Core differs from docs/leap-core.md")

    if errors:
        print("\n".join(f"FAIL {e}" for e in errors))
        print(f"\n{len(errors)} problem(s)")
        return 1
    print(f"LEAP Framework: PASS (LEAP Core {words(core)} words"
          + (", Agent Pack in sync" if args.agent_pack else "") + ")")
    return 0


if __name__ == "__main__":
    sys.exit(main())
