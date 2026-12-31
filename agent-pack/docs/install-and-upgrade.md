# Install, Upgrade, and Customize

First-time install steps are in the [README](../README.md#install). This page covers existing files, local changes, and versions.

## File structure

Every template uses the same markers:

| Marker pair | Owner | Edit during population? |
|---|---|---|
| `LEAP_MANAGED_SECTION_BEGIN` / `END` | Agent Pack (LEAP Core) | No; replace it wholesale on upgrade |
| `LEAP_PROJECT_SECTION_BEGIN` / `END` | Your repository | Yes |
| `LEAP_LOCAL_OVERRIDES_BEGIN` / `END` | An individual or team | Optional |

The hidden `LEAP_AGENT_PACK_TEMPLATE` comment at the top records the template, version, and `local_modification_notes`. Record meaningful local edits there so customization can be told apart from drift.

## Upgrade an existing AGENTS.md

Upgrades are manual. Never overwrite project guidance automatically.

1. Read the version in the downstream file's metadata comment and compare it with [`manifests/latest.json`](../manifests/latest.json). Check `breakingChanges` there.
2. Replace everything between the managed markers with the current template's managed section.
3. Keep the project section and local overrides intact. Review any cleanup of project guidance as a separate change.
4. Copy the template's `source`, `version`, and `last_updated` metadata. Keep your `local_modification_notes`.
5. Ask the agent to quote the LEAP Core heading to confirm the file loads.

Each release since 0.18.0 has a `To upgrade:` line in the [Framework changelog](../../CHANGELOG.md). Read those lines from your version to the new one. For a companion or personal repository, `setup_repos.py update` prints them before it changes anything. The version steps below cover only the early candidates.

## Move orchestration into the companion

From 0.19.0 the [orchestrator](../../docs/agent-orchestration.md#companion-storage) works from the developer's companion repository. While a work item is in progress, its dossier, handoffs, questions, answers and the orchestrator's state live only there. Nothing new goes into the project's repositories, and `scripts/setup_workspace.py` no longer creates `.leap/workspace/` in a project.

For a project that already has `.leap/handoffs/` or `.leap/workspace/`:

1. **Leave the history in place.** Do not move, rewrite or delete those files. They record finished and running work, and other people's branches may point at them. The orchestrator reads an old handoff as history when it resumes that work item.
2. **Move new work only.** Create a companion (`python3 scripts/setup_repos.py companion --path <companion> --ref <release tag> --project <checkout>`), or update an existing one with `setup_repos.py update --apply` and then run `setup_repos.py orchestration`.
3. **Finish running work where it is,** or resume it from the companion: open its dossier there, link the old handoff from it, and write from then on only in the dossier.
4. **Copy the workspace settings once.** Put the tracker and decision channel from `.leap/workspace/workspace.json` into the companion's `orchestration/bindings.md`. The companion's `.leap/framework/` is now the only pin; the workspace's `framework/` copy is no longer read.
5. **Personal overrides** move from the project's `.leap/local.md` to the companion's `.leap/local.md`. The project's ignore rule for `.leap/local.md` can stay.

To check it worked: `python3 .leap/framework/scripts/setup_repos.py check` in the companion passes, and `git status` in the project shows no new files after a trial run. To roll back, keep using the earlier pin: `setup_repos.py update --ref <earlier tag> --apply`.

### Migrate from the standalone Agent Pack

The standalone repository, `mcataloe/leap_agent_pack`, is retired and may not be readable. Its final content was imported here, so these steps need only the Framework.

1. Record the standalone tag or commit you use today and pin a Framework release or reviewed commit containing `agent-pack/`. Save a downstream baseline in Git. Back up any global instruction files outside the repository separately.
2. Point template references and copy commands at the pinned Framework checkout's `agent-pack/` directory. Keep the same combined or separated setup. Use the matching template and follow the upgrade steps above. In the separated setup, review both the repository and global files. The optional LEAP Skill still comes from `skills/leap/SKILL.md` at the Framework root.
3. Review the diff for the managed sections, metadata, and source pin. Check that project rules, local overrides, and unrelated files match the baseline. Commit the migration separately.
4. To roll back a committed migration, revert its commit on your downstream branch and restore any global files from their backups. If later edits overlap, resolve the revert conflicts before applying the rollback. Rerun your project checks. The rollback uses your own Git history and backups, not the retired repository.

### From 0.2.0-candidate.5 to 0.2.0-candidate.6

Additive. Markers, the managed section, and LEAP Core are unchanged.

- **Repository files that use the Orchestration subsection:** `max-helpers-per-agent` now defaults to `none`; set a number only if you want a cap. Optionally add `max-agents-per-work-item` and `max-agents-per-session` (default `none`). Replace the single tracker blocked-status line with the started, ready-for-review, done, and blocked mapping, and add tracker approval bundles if the owner wants them.
- **Execution overlays:** the orchestrator resumes existing work before starting an item, moves tracker statuses through the mapping, and keeps active branches current after each landing; the implementor merges the base branch at its next phase boundary.

### From 0.2.0-candidate.4 to 0.2.0-candidate.5

Additive. Markers, the managed section, and LEAP Core are unchanged.

- **Repository files that use the Orchestration subsection:** optionally add the `intake-ranking` and plan-gates lines. A repository with no PR or MR flow sets `landing: local` with `approval-signal: orchestrator`; the user publishes the base branch. Git-ignore `.leap/local.md` only, not `.leap/`, so `.leap/handoffs/` files can be committed. (Superseded in 0.19.0: see [Move orchestration into the companion](#move-orchestration-into-the-companion).)
- **Execution overlays:** the orchestrator, architect, and reviewer overlays cover the intake list, plan gates, local landing, parking without a PR, wider claims, and scanners that run only in CI.

### From 0.2.0-candidate.3 to 0.2.0-candidate.4

Additive. Markers, the managed section, and LEAP Core are unchanged. Nothing to do unless you want the new slots or the orchestrator pattern.

- **Repository files:** optionally add the `Base branch:` line under "Branches and commits". Add the "Orchestration (optional)" subsection only if the repository adopts the [LEAP Orchestrator Pattern](https://github.com/mcataloe/leap_framework/blob/main/docs/agent-orchestration.md); personal overrides go in a git-ignored `.leap/local.md` (the companion's, from 0.19.0).
- **Execution overlays:** `templates/execution/orchestrator.md` is new; the architect, implementor, and reviewer overlays gain orchestrator, story-check, and security-pass guidance.

### From 0.2.0-candidate.2 to 0.2.0-candidate.3

Not a structural change. Markers and the project section are unchanged.

- **Managed section:** replace with the current template's. LEAP Core's Instruction priority now says lower layers may add or tighten rules but never relax a hard stop, honest verification, or a program constant ([program profile](https://github.com/mcataloe/leap_framework/blob/main/docs/program-profile.md)).
- **Repository files:** if your managed section still says "Rules in this file take precedence over LEAP Core for this repository", replace it with the current template's sentence. If your project section relaxes a LEAP Core hard stop, that rule no longer applies; tighten it or move it to an explicit approval.

### From 0.2.0-candidate (or earlier) to 0.2.0-candidate.2

This is a breaking change to template structure.

- **Markers:** in combined files, rename `LEAP_MASTER_GLOBAL_SECTION_START` / `END` to `LEAP_MANAGED_SECTION_BEGIN` / `END`, and `LEAP_MASTER_REPO_SECTION_START` / `END` to `LEAP_PROJECT_SECTION_BEGIN` / `END`. Files that nest both schemes should keep only the new one.
- **Managed section:** replace with LEAP Core. The planning hierarchy, Planning Boundary Review, E0–E4 tiers, and the 13-step work pattern are no longer always loaded; they remain in the framework docs.
- **Project section:** the repository template now has seven short slots. Map old content as follows:

| Old section | New home |
|---|---|
| Project identity | Project |
| Strategic and planning sources | Project: one "work tracking / planning sources" line; detailed paths go in `docs/` |
| LEAP Baseline State table | Source truth: one "last reconcile" line |
| Repository layout, Technology stack | Layout and stack |
| Setup and validation commands | Commands |
| Architecture, data, contract, UX, AI, security rules | Project rules: keep only concrete, repository-specific rules |
| Stop conditions | Project stop conditions, each with an approver |
| Delivery system pointers, Advisory delivery estimates and source pointers | Project: "work tracking" and "allocation / capacity source" lines |
| Advisory delivery estimates (managed section) | Remove; the method is in the framework's [delivery estimation](https://github.com/mcataloe/leap_framework/blob/main/docs/team-delivery-estimation.md) doc |
| Generic testing, docs, completion, Charter, Recon rules | Remove; LEAP Core and the framework cover them |

When moving estimation guidance, keep the work tracker and allocation system authoritative. Fill the pointer lines only from verified sources; never move rosters, timesheets, or accepted estimates into `AGENTS.md`, and do not overwrite accepted estimates without separate authorization.

Keep the project section under about 800 words. Rules that are still `TBD` after population usually belong as open questions in `docs/`, not in a file every session loads.

## Customize safely

- Put project facts, paths, commands, and rules in the project section, never in the global file.
- Link to canonical docs instead of copying them into `AGENTS.md`.
- Each project rule should prevent a real failure and be concrete enough to check. Remove rules that never fire.
- Do not edit the managed section locally. Propose changes to [LEAP Core](https://github.com/mcataloe/leap_framework/blob/main/docs/leap-core.md) instead.
- Optional [execution role overlays](optional-execution-roles.md) and [continuity templates](execution-continuity.md) are extra context for tasks that need them. Do not copy them into the managed section.
- Native Skills: do not edit installed copies of the standard LEAP navigator. Write a separate project Skill with the [starter](../templates/skills/project-skill-starter/SKILL.md) instead.

## Versioning

The bundled pack follows the [Framework release process](../../docs/maintainer/releasing.md) and uses Framework release tags. The bundled `scripts/release.py` command delegates to the Framework tool and updates its manifest, template metadata, README, and changelog from the shared release version. From `agent-pack/`, run `python3 scripts/check_pack.py --framework ..` to validate the pack against the Framework.

The standalone Agent Pack repository is retired. The [changelog](../CHANGELOG.md) records its earlier versions, which used `leap-agent-pack-vX.Y.Z` tags.
