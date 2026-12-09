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
3. Keep the project section and local overrides. If the project section is long, move generic content out (LEAP Core now covers it) and keep only repository-specific facts and rules.
4. Update the metadata version and `last_updated`.
5. Ask the agent to quote the LEAP Core heading to confirm the file loads.

### From 0.2.0-candidate.5 to 0.2.0-candidate.6

Additive. Markers, the managed section, and LEAP Core are unchanged.

- **Repository files that use the Orchestration subsection:** `max-helpers-per-agent` now defaults to `none`; set a number only if you want a cap. Optionally add `max-agents-per-work-item` and `max-agents-per-session` (default `none`). Replace the single tracker blocked-status line with the started, ready-for-review, done, and blocked mapping, and add tracker approval bundles if the owner wants them.
- **Execution overlays:** the orchestrator resumes existing work before starting an item, moves tracker statuses through the mapping, and keeps active branches current after each landing; the implementor merges the base branch at its next phase boundary.

### From 0.2.0-candidate.4 to 0.2.0-candidate.5

Additive. Markers, the managed section, and LEAP Core are unchanged.

- **Repository files that use the Orchestration subsection:** optionally add the `intake-ranking` and plan-gates lines. A repository with no PR or MR flow sets `landing: local` with `approval-signal: orchestrator`; the user publishes the base branch. Git-ignore `.leap/local.md` only, not `.leap/`, so `.leap/handoffs/` files can be committed.
- **Execution overlays:** the orchestrator, architect, and reviewer overlays cover the intake list, plan gates, local landing, parking without a PR, wider claims, and scanners that run only in CI.

### From 0.2.0-candidate.3 to 0.2.0-candidate.4

Additive. Markers, the managed section, and LEAP Core are unchanged. Nothing to do unless you want the new slots or the orchestrator pattern.

- **Repository files:** optionally add the `Base branch:` line under "Branches and commits". Add the "Orchestration (optional)" subsection only if the repository adopts the [LEAP Orchestrator Pattern](https://github.com/mcataloe/leap_framework/blob/main/docs/agent-orchestration.md); personal overrides go in a git-ignored `.leap/local.md`.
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

The pack uses semantic versioning, independent of the framework.

- **Patch:** wording, links, and non-behavioral fixes.
- **Minor:** backward-compatible behavior, fields, or templates.
- **Major:** breaking marker, structure, compatibility, or behavior changes.

Every behavior change before a release bumps the candidate suffix (`0.2.0-candidate.2`, `.3`, and so on), so a downstream file can tell which revision it has. Tags use `leap-agent-pack-vX.Y.Z`. Do not call a version released until its tag exists.

Change the version only with `scripts/release.py` (standard library only):

- **Every behavior change:** run `python3 scripts/release.py candidate` in the same PR, then write the change under the `## X.Y.Z-candidate.N - Unreleased` heading it adds. It updates the manifest, template metadata, and README together. After a release, the first candidate also needs `--next patch`, `--next minor`, or `--next major`.
- **Releasing:** in GitHub, open **Actions → Prepare release → Run workflow** (https://github.com/mcataloe/leap_agent_pack/actions/workflows/prepare-release.yml) and choose `release`. It drops the candidate suffix, rolls every unreleased CHANGELOG section into one `## X.Y.Z - DATE` section, runs the checks, and opens a release PR. Merging that PR runs **Publish release**, which creates the tag and a GitHub Release from the CHANGELOG section. Release the framework first when both change, and set `compatibleLeapFramework` in the manifest if the compatible range changed.
- The workflow needs **Settings → Actions → General → Allow GitHub Actions to create and approve pull requests** turned on: https://github.com/mcataloe/leap_agent_pack/settings/actions.
- `python3 scripts/release.py check` confirms the manifest status, README line, and CHANGELOG heading agree with the version.

Before tagging, run `python3 scripts/check_pack.py --framework ../leap_framework`. It checks markers, metadata versions and dates against the manifest, manifest-to-file consistency, links, size budgets, and LEAP Core drift.
