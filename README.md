# LEAP Framework

**LEAP (Layered Execution & Alignment Protocol)** keeps coding agents and teams on track: grounded in repository evidence, bounded in scope, and honest about what was verified. It aims for enough guardrails and no ceremony beyond that.

New to LEAP? Read [Start Here](docs/00_start_here.md).

## Basic setup

If the project keeps its existing workflow and repository setup, see [onboarding with a project companion](docs/user/leap_project_setup.md#onboard-with-a-project-companion).

1. Install the bundled [LEAP Agent Pack](agent-pack/README.md#install) `AGENTS.md` templates. They put [LEAP Core](docs/leap-core.md) in every agent session, plus a short section for your project's own rules.
2. Run the Agent Pack population prompt in your coding agent to fill the project section from repository evidence.
3. Add the [LEAP pull request template](templates/leap-pull-request-template.md) to `.github/pull_request_template.md`.
4. Optional: add LEAP to ChatGPT Project Instructions using [LEAP Project Setup](docs/user/leap_project_setup.md#step-1-add-leap-to-chatgpt-project-instructions).

## How LEAP is organized

| Tier | Loaded | Contents |
|---|---|---|
| 0 | Always | [LEAP Core](docs/leap-core.md), the constants of a [program profile](docs/program-profile.md) when one exists, and the repository's `AGENTS.md` project section |
| 1 | On demand | [Quick LEAP Brief](docs/user/quick-leap-brief.md), [Recon Lite](skills/leap-recon/references/lite-template.md), [Validation/Handoff](prompts/leap-validation-standard.md) |
| 2 | When the work needs it | [Charter](docs/leap-charter.md), [Recon](skills/leap-recon/references/standard.md), [LEAP Prompt](prompts/leap-prompt-standard.md), [LHS](docs/leap-lhs.md), [Cleanup](docs/repository-cleanup.md), [Skills](docs/leap-skills.md), [Execution routing](docs/execution-routing.md), [Project documentation model](docs/project-documentation-model.md) |

Lifecycle, when the full path is warranted:

```text
LEAP Charter -> LEAP Recon -> LEAP Prompt -> Implementation -> Validation/Handoff
```

Most work enters partway through. Use the lightest workflow that controls the risk; see the [workflow chooser](docs/user/which-leap-workflow.md). Say **LEAP help** to an agent for the [command catalog](docs/semantic-routing.md).

Working on someone else's project, or on several? [Create a companion and a personal repository](docs/user/leap_project_setup.md#create-companion-and-personal-repositories) with one command each.

## References

- [Framework reference](docs/leap.md) and [Glossary](docs/glossary.md)
- [Documentation map](docs/README.md) and [Prompt library](prompts/README.md)
- Templates: [Work item dossier](templates/leap-work-item-dossier-template.md), [Charter](templates/leap-charter-template.md), [Recon](skills/leap-recon/references/request-template.md), [Recon Lite](skills/leap-recon/references/lite-template.md), [Prompt](templates/leap-prompt-template.md), [Cleanup](templates/leap-cleanup-template.md), [Skill](templates/leap-skill-template.md), [Pull request](templates/leap-pull-request-template.md)
- Optional baseline metadata: [example](examples/leap.baseline.yaml) and [schema](schemas/leap.baseline.schema.json)

The former Phase 0 entry points (`prompts/leap-phase-0-standard.md`, `templates/leap-phase-0-template.md`) were removed; use the Charter files above.

## Repository structure

```text
AGENTS.md            maintainer guidance (LEAP Core + framework rules)
agent-pack/          downstream templates and installation guidance
docs/                doctrine, user and maintainer guides, examples
prompts/             operational Prompt standards
templates/           request, Skill, and pull request templates
skills/              optional native Skills: navigator, Discovery, Pressure Test, Recon, Scrum Master, writing style, Dream
examples/, schemas/  example artifacts and permissive metadata schemas
tests/               dependency-free checks and routing evaluation cases
```

## Maintainer notes

- Define each concept once and link to it. Every rule in `docs/leap-core.md` is justified in `docs/leap-core-rationale.md`, which also holds its word count and ceiling.
- Run `python3 -B scripts/check.py` before opening a PR. It runs the same Framework and bundled Agent Pack checks as CI.
- Distributable `AGENTS.md` templates and [upgrade guidance](agent-pack/docs/install-and-upgrade.md) live in `agent-pack/`. They replace the retired standalone Agent Pack repository; a project that still points to it can follow the [migration steps](agent-pack/docs/install-and-upgrade.md#migrate-from-the-standalone-agent-pack).
- Use Git history, release notes, and tags for older context.
