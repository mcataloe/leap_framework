# LEAP Project Companion Repository

A companion repository holds one developer's LEAP work for a project: the [project companion](leap-project-companion-template.md) file, handoffs, research and working notes. It sits beside the project's repositories and adds no files to them. Create it with [Set up LEAP Companion Repo](../prompts/leap-repo-setup-standard.md#set-up-leap-companion-repo).

Use it only where the project permits keeping project material outside its own repositories. The project's designated sources (its repositories, tracker, PRs and docs) stay authoritative for project facts and decisions. The companion links to them and never copies their canonical content.

## Layout

```text
<project>-leap-companion/
  README.md        what this is, the project repositories it serves, who owns it
  COMPANION.md     filled from templates/leap-project-companion-template.md
  dossiers/        <ISSUE-KEY>-<slug>.md: one work item dossier per ticket
  research/        Discovery briefs, Recon outputs and Pressure Test results not tied to one ticket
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
- Each ticket gets a dossier in `dossiers/`, named like its branch: `<ISSUE-KEY>-<slug>`. Link it from the ticket and the PR.
- No credentials or secrets in this repository.

Framework: LEAP <version or commit>. See COMPANION.md for the session check.
```

## COMPANION.md

Copy [the project companion template](leap-project-companion-template.md). List every project repository under "Project and sources": one line each, with its verified identity. The session check then runs against whichever repository the current task targets.

## Dossiers and research

- Each ticket's [work item dossier](../docs/work-item-dossier.md) lives in `dossiers/`, from the [dossier template](leap-work-item-dossier-template.md). It carries the handoff fields, so any assistant can pick the work up: Claude, ChatGPT, Claude Code or Codex. Commit and push it so it exists locally and remotely.
- Under the [orchestrator pattern](../docs/agent-orchestration.md#durable-state), the project's own files, PR and tracker come first. The dossier links them and never replaces an authoritative record.
- Name research files `YYYY-MM-DD-<workflow>-<topic>.md`, for example `2026-12-15-recon-session-store.md`.
