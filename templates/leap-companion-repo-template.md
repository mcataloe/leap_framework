# LEAP Project Companion Repository

A companion repository holds one developer's LEAP work for a project: the [project companion](leap-project-companion-template.md) file, handoffs, research and working notes. It sits beside the project's repositories and adds no files to them. Create it with [Set up LEAP Companion Repo](../prompts/leap-repo-setup-standard.md#set-up-leap-companion-repo).

Use it only where the project permits keeping project material outside its own repositories. The project's designated sources (its repositories, tracker, PRs and docs) stay authoritative for project facts and decisions. The companion links to them and never copies their canonical content.

## Layout

```text
<project>-leap-companion/
  README.md        what this is, the project repositories it serves, who owns it
  COMPANION.md     filled from templates/leap-project-companion-template.md
  handoffs/        <work-item>.md: active handoffs, when the project allows them here
  research/        Discovery briefs, Recon outputs and Pressure Test results, dated
  notes/           YYYY-MM-DD-<topic>.md: working notes
  decisions/       your record of decisions, each linking the project's authoritative record
  .gitignore       ignores .leap/local.md and local caches
```

Omit a folder you do not use. Keep the repository private unless the project says otherwise.

## README.md

```markdown
# <Project> LEAP companion

Owner: <name>. Private working repository for LEAP work on <project>.

## Project repositories
| Repository | Default branch | Role |
|---|---|---|
| <host/owner/repo> | <branch> | <what it holds> |

## Rules
- Project facts and decisions live in the project's own sources. Link them; do not copy them.
- Handoffs go in `handoffs/` only when the project's rules allow it. Otherwise link the PR or tracker item.
- No credentials or secrets in this repository.

Framework: LEAP <version or commit>. See COMPANION.md for the session check.
```

## COMPANION.md

Copy [the project companion template](leap-project-companion-template.md). List every project repository under "Project and sources": one line each, with its verified identity. The session check then runs against whichever repository the current task targets.

## Handoffs and research

- A handoff uses the [minimum durable handoff](../docs/agent-execution-roles.md#minimum-durable-handoff) fields, or the Agent Pack [active handoff template](../agent-pack/templates/execution/active-handoff.md). Plain Markdown lets any assistant pick it up: Claude, ChatGPT, Claude Code or Codex.
- Under the [orchestrator pattern](../docs/agent-orchestration.md#durable-state), the project's own files, PR and tracker come first. Use `handoffs/` here only where the project has none of those, or as a personal copy that links the authoritative one.
- Name research files `YYYY-MM-DD-<workflow>-<topic>.md`, for example `2026-12-15-recon-session-store.md`.
