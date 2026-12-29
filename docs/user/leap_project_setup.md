<!--
LEAP_DOC_METADATA:
  audience: user
  doc_type: adoption-guide
  authority: supporting-adoption-guidance
  applies_to: downstream-projects
END_LEAP_DOC_METADATA
-->

# LEAP Project Setup

Use the four steps below when the project adopts LEAP in its repository. To use LEAP for your own work on a project with an established workflow, start with [a project companion](#onboard-with-a-project-companion).

## Step 1: Add LEAP to ChatGPT Project Instructions

Optional; skip it if you only use coding agents. Paste this into the Project Instructions area, followed by the text of [LEAP Core](../leap-core.md) (everything after the `LEAP_CORE_TEXT_BEGIN` marker):

```text
This project uses the LEAP Framework (https://github.com/mcataloe/leap_framework).
Repository to inspect: {{ REPOSITORY HANDLE OR URL }}

When I invoke a LEAP command (LEAP help, Discovery, Pressure Test, Charter,
Recon, Generate/Run Prompt, Generate/Run LHS, Governance, Cleanup,
Validation, Handoff), follow the current framework docs for that workflow.
Do not claim repository inspection happened unless it did.
Preserve my wording unless I ask for rewriting.
End LEAP outputs with a clear decision or recommended next step.

LEAP Core:
<paste docs/leap-core.md text here>
```

The command catalog lives in [semantic routing](../semantic-routing.md). If several assistants or agents are available, you can record an [Execution Environment Profile](../execution-routing.md#2-execution-environment-profile) so LEAP routes each task to the cheapest tool that can run its required checks.

## Step 2: Add AGENTS.md

Install the [bundled LEAP Agent Pack](../../agent-pack/README.md#install) templates from a pinned Framework checkout. The pack README has the per-tool locations (Codex, Claude Code) and macOS, Linux, and Windows commands. Use the [migration steps](../../agent-pack/docs/install-and-upgrade.md#migrate-from-the-standalone-agent-pack) for a project that already uses the standalone pack. A repository file layout looks like this:

```text
my-project/
  AGENTS.md
  README.md
  src/
```

## Step 3: Populate the project section

Run the population prompt that sits next to the template (`AGENTS_Population_Prompt.md`). The agent fills the project section from repository evidence (commands, source-truth docs, project rules, stop conditions with approvers) and marks unknowns `TBD` instead of guessing.

Add the [LEAP pull request template](../../templates/leap-pull-request-template.md) as `.github/pull_request_template.md` so every PR reports scope, verification state, and checks not run.

## Onboard with a project companion

A project companion is an optional file for your project-specific LEAP preferences and links to the project's own sources. It can live in a project you own or in an approved workspace outside the checkout. An external companion needs no files added to the project repository. The [orchestrator pattern](../agent-orchestration.md#companion-storage) requires a companion repository and keeps every work item's material there while the work is in progress. Use a separate Git repository for the companion if you need its own history or access controls and the project permits that storage.

| Where | What belongs there |
|---|---|
| Personal agent guidance | Reusable preferences across projects. Use your agent's global configuration with the [separated Agent Pack setup](../../agent-pack/README.md#choose-a-setup). A settings repo can version that configuration. |
| Project companion | The target repository, links to the tracker and project rules, and preferences specific to your work on this project. Keep working notes in the approved workspace. |
| Project's designated sources | Repository instructions, CI checks, team policies, tracker records, and accepted scope or decisions. A designated source can live outside Git. |

Use the project's designated sources for project facts and requirements. Companion preferences take precedence over your personal defaults within the discretion the project allows. Where a [Program Profile](../program-profile.md) applies, follow its constants and its rules for recording overrides. [LEAP Core](../leap-core.md#instruction-priority), tool limits, and the project's approval rules apply throughout. A companion can narrow your actions, for example by limiting tracker updates to drafts. Record external systems by reference and keep their records in those systems.

Proactive follow-up recommendations support a setting at all three levels. See [Recommendation setting](../proactive-work-discovery.md#recommendation-setting).

1. Copy the [project companion template](../../templates/leap-project-companion-template.md) to an approved location. To give the companion its own repository, use [Set up LEAP Companion Repo](../../prompts/leap-repo-setup-standard.md#set-up-leap-companion-repo); for your cross-project guidance, preferences, writing style and Skills, use [Set up LEAP Personal Repo](../../prompts/leap-repo-setup-standard.md#set-up-leap-personal-repo). Use a pinned Framework release or reviewed commit and fill in only the fields you need. Keep credentials in the existing tool configuration. For a team project, use an approved agent environment and storage location for project material.
2. Open the intended project in the agent and explicitly give it the companion path or link. A nearby file or sibling repo needs an explicit reference. For an agent without checkout access, supply the authorized repository source it can inspect and treat unavailable checkout details as unverified.
3. Start with a read-only check. Use this kickoff with the populated companion:

   ```text
   Read the project companion at <approved path or link> and follow its session check.
   Keep this onboarding read-only. Report the verified repository, the tracker if used,
   and any material conflicts or source or permission gaps before starting project work.
   ```

If the companion is missing or inaccessible, use verified project guidance for work that does not depend on it. Report missing information only when it affects the task. After onboarding, use the project's normal workflow and approval process. Share durable decisions in its established docs, tracker, or PRs. If the team later adopts an artifact such as a Project Charter, propose it through its usual review process.

## Create companion and personal repositories

[Repository setup](../../prompts/leap-repo-setup-standard.md#start-with-the-script) creates either one with a single command. Each carries a pinned copy of the Framework, so it works offline and changes only when you update it:

| Command, run in the repository | Does |
|---|---|
| `python3 .leap/framework/scripts/setup_repos.py check` | Verifies the pin, the Skill copies and the layout. In a companion, it also warns when a dossier contradicts itself |
| `python3 .leap/framework/scripts/setup_repos.py sync` | Copies Framework, personal and project Skills to where assistants look |
| `python3 .leap/framework/scripts/setup_repos.py update` | Previews the latest release. `--apply` installs it, changing only `.leap/` and the Skill copies |
| `python3 .leap/framework/scripts/setup_repos.py orchestration` | Adds the orchestrator's `orchestration/bindings.md` and its git-ignored state folder to a companion that predates them. Never overwrites |

In a companion, [LEAP Dream](../leap-dream.md) turns recent sessions into knowledge you approve.

## Set up the orchestrator

The [orchestrator](../agent-orchestration.md) works from your companion repository, and writes nothing into the project's repositories while work is in progress. Its workspace is the companion itself, with one pinned Framework copy in `.leap/framework/`.

1. Create the companion as above, or update an existing one to this release: `python3 .leap/framework/scripts/setup_repos.py update --apply`.
2. In a companion created before this release, run `python3 .leap/framework/scripts/setup_repos.py orchestration`. A new companion already has its files.
3. Fill the `TBD` lines in `orchestration/bindings.md` that your project's own `AGENTS.md` does not settle: the tracker, the base branch of each repository, the tracker statuses. Use references that contain no credentials. Commit the file.
4. Start the [`leap-orchestrator`](../../skills/leap-orchestrator/SKILL.md) Skill with `/leap-orchestrator trial` from the companion or a project checkout. It refuses, and says what is missing, when the project has no companion or the companion's pin predates the orchestrator.

`scripts/setup_workspace.py` no longer creates `.leap/workspace/` in a project. It still verifies a workspace an earlier version created there; keep that folder, and any `.leap/handoffs/` files, as history. [Upgrade notes](../../agent-pack/docs/install-and-upgrade.md#move-orchestration-into-the-companion).

## Step 4: Run the first LEAP workflow

Most work needs no ceremony: use a normal prompt or a [Quick LEAP Brief](quick-leap-brief.md). When something is unclear:

```text
Run LEAP Recon on <feature, risk, dependency, contract, or design question>.
Run LEAP Charter for this repo.          # only if direction or source truth is unclear
Run LEAP Cleanup on <stale docs or artifacts>.
Run LEAP Validation on <branch or PR>.
```

Add **No Gate** to a request to proceed on disclosed safe assumptions instead of questions. It never overrides a hard stop.

See the [workflow chooser](which-leap-workflow.md) for which to use.
