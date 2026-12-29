# LEAP Project Companion Repository

A companion repository holds one developer's LEAP work for a project: the [project companion](leap-project-companion-template.md) file, handoffs, research and working notes. It sits beside the project's repositories and adds no files to them. Create it with [Set up LEAP Companion Repo](../prompts/leap-repo-setup-standard.md#set-up-leap-companion-repo).

Use it only where the project permits keeping project material outside its own repositories. The project's designated sources (its repositories, tracker, PRs and docs) stay authoritative for project facts and decisions. The companion links to them and never copies their canonical content.

## Layout

The [starter folder](repos/companion/) is the source of these files. `scripts/setup_repos.py companion` fills it.

```text
<project>-leap-companion/
  AGENTS.md        entry point: what an assistant reads, in order
  CLAUDE.md        one line that loads AGENTS.md
  COMPANION.md     project config: repositories, tracker, preferences, session check
  orchestration/   bindings.md: your settings for the LEAP orchestrator on this project
  skills/          project Skills
  knowledge/       approved facts, rules and lessons, with INDEX.md
  candidates/      LEAP Dream findings waiting for approval
  dossiers/        <ISSUE-KEY>-<slug>.md: one work item dossier per ticket
  research/        Discovery briefs, Recon outputs and Pressure Test results not tied to one ticket
  decisions/       your record of decisions, each linking the project's authoritative record
  .leap/           managed by LEAP: lock.json, framework/ (pinned copy), local.md and orchestration/ (this machine)
```

LEAP updates change only `.leap/` and the generated Skill copies. Everything else belongs to the developer after setup. Keep the repository private unless the project says otherwise. An existing companion with a `notes/` folder can keep it; new ones use dossiers and `candidates/` instead.

`COMPANION.md` follows the [project companion template](leap-project-companion-template.md). List every project repository with its verified identity. The session check then runs against whichever repository the current task targets.

## Dossiers and research

- Each ticket's [work item dossier](../docs/work-item-dossier.md) lives in `dossiers/`, from the [dossier template](leap-work-item-dossier-template.md). It carries the handoff fields, so any assistant can pick the work up: Claude, ChatGPT, Claude Code or Codex. Commit and push it so it exists locally and remotely.
- Under the [orchestrator pattern](../docs/agent-orchestration.md#durable-state), the dossier comes first: it is the handoff, and everything about the work item lives here while it is in progress. The PR and tracker carry links, status and summaries. The dossier links the project's authoritative records and never replaces them.
- Name research files `YYYY-MM-DD-<workflow>-<topic>.md`, for example `2026-12-15-recon-session-store.md`.
