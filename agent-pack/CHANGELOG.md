# Changelog

All notable LEAP Agent Pack changes are documented here.

## 0.26.0 - 2027-01-02

### Blocked work items give up their lane

To upgrade: if you copied the role templates, copy the orchestrator and architect files again.

- The orchestrator template looks for prerequisites before it fills lanes, and frees the lane of a work item that can't go on until another one lands.
- The architect template names prerequisites with its claims, and returns `Blocked by <ISSUE-KEY>` instead of holding its lane.

## 0.25.0 - 2027-01-02

### Plan check in LEAP Core

To upgrade: copy the managed section of the combined or global template into your `AGENTS.md` again.

- The combined and global templates carry the new LEAP Core sentence: before building anything beyond a tiny, obvious change, check the plan against the risk table and record it in one `Checked plan:` line; whoever reviews the change records `Checked change:`.

## 0.24.0 - 2027-01-02

### Check the plan before building

To upgrade: if you copied the role templates, copy the implementor, reviewer, implementation report and independent review files again.

- The implementor template checks the plan against the Framework's risk table before its first edit and records the result in one line.
- The reviewer template matches the same table against the diff before it reads the implementor's line, and records its own.
- The implementation report and independent review templates have a place for that line.

## 0.23.0 - 2027-01-01

### Parking for the user's own action

To upgrade: nothing is required. Fill in or delete the new optional section when the template is next applied.

- The orchestrator card names the `park-for-user-action` standing grant and links [Parking for the user's own action](https://github.com/mcataloe/leap_framework/blob/main/docs/user-action-parking.md).
- The separated repository and combined templates gain an optional *Parking for user action* section: the parked label and whether the grant is recorded.

### Working rules in LEAP Core

- The managed section of the combined and global `AGENTS.md` templates carries the new LEAP Core rules: plan first, the smallest coherent change, error and security paths, local commits, debugging, and a hard stop before pushing or publishing without a recorded standing approval.

### Justified Core rules instead of a fixed word cap

- `scripts/check_pack.py` checks LEAP Core against a 1,000-word backstop ceiling, the same as the Framework's `docs/leap-core-rationale.md`, instead of a fixed 650-word cap.

## 0.22.1 - 2027-01-01

### Two details for landing requests and instance checks

- The reviewer and independent review templates name what would settle a reason to wait.
- The implementor template has an instance check clear inherited environment settings first.

## 0.22.0 - 2027-01-01

### Clearer landing requests and checks against the facts

- The orchestrator template writes each request to land for the decision and holds one without its proof. The reviewer and independent review templates give confidence, the strongest reason to wait and the deciding check.
- The orchestrator template leaves project files to the role agents and checks the main checkout and base branch after every return. The Claude Code adapter describes an optional hook for it.
- The orchestrator template orders what waits on the user by urgency and age, and each item keeps its number.
- The orchestrator template reads CI results back after a local landing is published.
- The implementor template has a check that drives a running instance refuse the live one.

## 0.21.1 - 2026-12-31

### Retired Agent Pack references

- The README and upgrade guide no longer send readers to the retired standalone repository. Migration and rollback need only the Framework and your own Git history.

## 0.21.0 - 2026-12-31

### Automatic answers for local landings

- The orchestrator template accepts an automatic answer only for a local landing under `automatic-landing: local`, and the `AGENTS.md` templates carry the setting, off by default.

## 0.20.0 - 2026-12-31

### Lessons from two downstream projects

- The architect, implementor and reviewer templates return `User action needed` for a step only the user can take. The architect also searches for every consumer of a shared contract, and the implementor keeps test instances away from live state.
- The orchestrator template holds items a live session owns, marks who may answer each item, takes the landing lock, and has a bundle verified before unmerged commits are deleted.
- The `AGENTS.md` templates add an optional `shared-contracts` line.
- The native delegation adapters cover a Claude Code subagent that cannot switch into its worktree, and recovery after a context compaction.

## 0.19.0 - 2026-12-27

### Companion-first orchestration

- The orchestrator template runs from the companion: it reads the companion's bindings and `.leap/local.md`, puts the dossier first in durable state, records answers there, and alone commits the companion. Parking adds no handoff file to the project's branch.
- The architect, implementor and reviewer templates read the dossier and build on it; the reviewer's first pass stays on the diff and the criteria.
- The `AGENTS.md` templates and population prompts add no `.leap/` folder to the project.
- The upgrade guide adds [Move orchestration into the companion](docs/install-and-upgrade.md#move-orchestration-into-the-companion), and the Skills installation guide adds `leap-orchestrator`.

## 0.18.0 - 2026-12-27

### Work records, quiet agents and upgrade notes

- The orchestrator template covers roles that go quiet and fix-ups that keep failing.
- The implementor, reviewer, implementation report and independent review templates record the commit each check ran on.
- The upgrade guide points to the `To upgrade:` line in each Framework release.

## 0.17.0 - 2026-12-25

### Closeout after landing

- The role templates list what they create in the dossier and close out a work item after it lands.

## 0.16.2 - 2026-12-24

No bundled Agent Pack changes.

## 0.16.1 - 2026-12-23

No bundled Agent Pack changes.

## 0.16.0 - 2026-12-23

### Material answers

- The orchestrator template lists only options that pass the option test in LEAP question rounds.
- The Skills that ask questions now carry the question format in `references/`. Copy the whole folder when installing them.

## 0.15.0 - 2026-12-23

### Ephemeral roles (experimental)

- The orchestrator, architect, implementor and reviewer templates open helpers as ephemeral roles when a repository sets `max-role-depth`.
- The delegation adapters show how the depth setting maps to Claude Code, Codex, VS Code and Gemini CLI, and give Claude Code's current limit on agents running at once.

## 0.14.0 - 2026-12-23

### Lessons across work items

- The role templates load approved lessons at the start and at each phase boundary, and record new ones in the dossier.

## 0.13.0 - 2026-12-23

### Communication between agents

- The orchestrator, architect, implementor and reviewer templates follow the Framework's rules for messages between roles and between work items.
- The orchestrator template requires an independent check of questions to a decision owner when a wrong answer would be costly to undo.

## 0.12.1 - 2026-12-23

No bundled Agent Pack changes.

## 0.12.0 - 2026-12-23

### LEAP Dream Skill

- Install the `leap-dream` Skill with the other LEAP Skills.

## 0.11.1 - 2026-12-15

- Route story and plan mismatches from the reviewer to the coordinator through the shared question handoff.

## 0.11.0 - 2026-12-15

No bundled Agent Pack changes.

## 0.10.0 - 2026-12-15

### Questions between roles

- The orchestrator, architect and implementor templates settle questions from evidence before passing them on, forward only what remains with the evidence checked, and send required approvals separately from question rounds.

## 0.9.2 - 2026-12-15

No bundled Agent Pack changes.

## 0.9.1 - 2026-12-15

### Consistency fixes and single definitions

- LEAP Core in the combined and separated global templates links to Proactive Work Discovery by absolute URL and carries the shorter scope rule.
- The execution implementation-report template lists all four verification states, including **Failed**.

## 0.9.0 - 2026-12-15

### Scrum Master Skill

#### Scrum Master Skill

- Install the `leap-scrum-master` workflow Skill, with its `references/` folder, with the other LEAP Skills.

## 0.8.0 - 2026-12-15

### Recon as a workflow Skill

#### Whole-folder Skill installs

- Install each LEAP Skill by copying its whole folder, and add the `leap-recon` workflow Skill with the others.

## 0.7.0 - 2026-12-15

### Question rounds and writing style

- The orchestrator overlay asks decision requests as LEAP question rounds.
- Install the `leap-writing-style` Skill with the other LEAP Skills.
- The architect, implementor, reviewer and orchestrator overlays record into the work item dossier, named `<ISSUE-KEY>-<slug>` like its branch.

## 0.6.0 - 2026-12-15

### Discovery and Pressure Test Skills

- Install the `leap-discovery` and `leap-pressure-test` Skills with the navigator in the project install commands.

## 0.5.0 - 2026-12-13

### Proactive work discovery

- Include the default for draft-only follow-up recommendations in the combined and separated global LEAP Core templates.

## 0.4.1 - 2026-12-13

No bundled Agent Pack changes.

## 0.4.0 - 2026-12-13

No bundled Agent Pack changes.

## 0.3.0 - 2026-12-13

### 0.3.0-candidate.15

### 0.3.0-candidate.14

- LEAP Core checks both scope and outcome. The role overlays link to the shared rules for challenging any stage.
- The combined and separated global templates include LEAP Core's Plan → Do → Check rule for role and helper output.

### 0.3.0-candidate.13

### 0.3.0-candidate.12

### 0.3.0-candidate.11

### 0.3.0-candidate.10

### 0.3.0-candidate.9

### 0.3.0-candidate.8

### 0.3.0-candidate.7

### 0.3.0-candidate.6

- The bundled manifest records its location within the Framework checkout. The [upgrade guide](docs/install-and-upgrade.md#migrate-from-the-standalone-agent-pack) covers existing standalone installs and rollback.

### 0.3.0-candidate.5

### 0.3.0-candidate.1

Not breaking. From the orchestrator trial of 2026-12-06; follows framework 0.3.0-candidate.1.

#### Changed

- `docs/native-delegation-adapters.md`, No-regression trial: step 1's plans may seed step 2; the user's answers carry over, approvals are asked again.
- Claude Code adapter: each role confirms it is in its work item's worktree before its first edit, with no absolute-path workaround. `EnterWorktree` from a subagent is recorded as unverified until a trial runs it.
- Orchestrator overlay: decision-request rounds, approval requests that name what they cover, and the worktree check. Implementor overlay: the worktree check.

## 0.2.0 - 2026-12-06

### 0.2.0-candidate.7

Not breaking. Adds versioning and release tooling; nothing to do downstream.

#### Added

- `scripts/release.py` (standard library only): `current`, `candidate [--next minor|patch|major]`, `release`, `tag`, `notes`, `check`, and `selftest`. A candidate bump updates the manifest, every template's metadata, and the README together, and adds its CHANGELOG heading. A release drops the candidate suffix and rolls every unreleased section into one `## X.Y.Z - DATE` section. This candidate was made with it.
- `.github/workflows/prepare-release.yml`: a manual workflow that bumps the candidate or prepares a release, runs the checks, and opens a PR. `.github/workflows/publish-release.yml`: when a release PR merges, creates the tag `leap-agent-pack-vX.Y.Z` and a GitHub Release from the CHANGELOG section. `check.yml` runs `release.py check` and `selftest`.
- `docs/install-and-upgrade.md`: how to bump and release.

#### Fixed

- The `## 0.2.0-candidate.3` heading, lost when candidate.4 was added, is restored, so those entries no longer appear under candidate.4.

### 0.2.0-candidate.6

Not breaking. See [Install, Upgrade, and Customize](docs/install-and-upgrade.md#from-020-candidate5-to-020-candidate6). Follows the framework's four orchestrator rules.

#### Changed

- Repository and combined templates: `max-helpers-per-agent: none` (was 3) plus optional `max-agents-per-work-item` and `max-agents-per-session`, default `none`; the tracker line now maps started, ready-for-review, done, and blocked, with an optional tracker approval bundles line. Population prompts read all four statuses from the tracker's workflow.
- Orchestrator overlay: the pattern caps work items, not agents, and reports when the runtime ceiling is hit; it resumes existing durable state before starting an item; it moves tracker statuses only through the mapping and approval bundles; after any landing, active work items merge the base branch at their next phase boundary and their claims are re-checked before the next gate.
- Implementor overlay: merge the base branch at the next phase boundary after anything lands.
- `docs/native-delegation-adapters.md`: the runtime's concurrency ceiling is usually the binding limit, since the pattern's agent caps default to `none`.

### 0.2.0-candidate.5

Not breaking. See [Install, Upgrade, and Customize](docs/install-and-upgrade.md#from-020-candidate4-to-020-candidate5). Follows the framework's orchestrator pattern revisions.

#### Added

- Repository and combined templates: `intake-ranking` and plan-gates lines in the optional Orchestration subsection, and the `landing: local` option (with `approval-signal: orchestrator`) for repositories with no PR flow. Population prompts record plan gates only from documented process and git-ignore `.leap/local.md` only.
- `.gitignore`: ignores `__pycache__/` and compiled Python files.

#### Changed

- Orchestrator overlay: an intake list the user approves; plan gates before the implementor; local landing where the user publishes; parking that pushes whenever a shared remote exists, uses a committed `.leap/handoffs/` file without a PR, and asks before pushing when no secret scanner is available.
- Architect overlay: claims include shared number sequences and shared runtime resources.
- Reviewer overlay: scanners that run only in CI are reported as pending; local substitutes are reported as substitutes.

#### Removed

- `scripts/__pycache__/check_pack.cpython-313.pyc`, committed by mistake in candidate.4.

### 0.2.0-candidate.4

Not breaking. See [Install, Upgrade, and Customize](docs/install-and-upgrade.md#from-020-candidate3-to-020-candidate4).

#### Added

- `templates/execution/orchestrator.md`: optional overlay for the framework's [LEAP Orchestrator Pattern](https://github.com/mcataloe/leap_framework/blob/main/docs/agent-orchestration.md), listed in the manifest, `docs/optional-execution-roles.md`, the README, and the example context manifest.
- Repository and combined templates: a `Base branch:` line under "Branches and commits", and an optional "Orchestration" subsection with the pattern's settings and defaults. Population prompts read the remote's default branch, ask whether work starts from another branch, and fill the Orchestration subsection only when the owner adopts the pattern.
- `docs/native-delegation-adapters.md`: "Orchestrator pattern adapters" for Claude Code (flat dispatch, nesting depth, questions returned to the orchestrator, resuming, concurrency), Codex (unverified; sequential), code hosts (author self-approval, merge queue availability, head-commit guard), and notifications.

#### Changed

- Architect, implementor, and reviewer overlays: guidance under an orchestrator; the reviewer adds the story check and a parallel security pass. Removed the stale note that their framework link needed Framework PR #25.

### 0.2.0-candidate.3

Not breaking. See [Install, Upgrade, and Customize](docs/install-and-upgrade.md#from-020-candidate2-to-020-candidate3).

#### Changed

- LEAP Core synced with the framework's `docs/leap-core.md`: lower layers may add or tighten rules, but none relaxes a hard stop, honest verification, or a program constant. Program constants come from the framework's new optional [program profile](https://github.com/mcataloe/leap_framework/blob/main/docs/program-profile.md).
- Repository template and example: "Rules in this file take precedence over LEAP Core for this repository" is replaced, because it let a repository file relax a hard stop. Repository rules now add to or tighten LEAP Core.
- `docs/execution-continuity.md` no longer names a specific external coordination tool; it says the guidance needs no coordination software.

### 0.2.0-candidate.2

Breaking template-structure change. See [Install, Upgrade, and Customize](docs/install-and-upgrade.md#from-020-candidate-or-earlier-to-020-candidate2).

#### Changed

- Managed sections of the global and combined templates are now LEAP Core: about 600 words, embedded verbatim from the framework's `docs/leap-core.md`. LEAP Core adds the Materiality Gate with No Gate, the lightest-workflow ladder, Cleanup and Validation routing, and the four verification states. It drops the always-loaded planning hierarchy, Planning Boundary Review, E0–E4 tiers, and the 13-step work pattern.
- Repository template reduced from about 1,980 to 275 words of project-specific slots. Planning sources become one optional line, Baseline State becomes one line, and every stop condition names an approver.
- Combined template markers renamed to `LEAP_MANAGED_SECTION_*` / `LEAP_PROJECT_SECTION_*`, matching the separated templates. `LEAP_MASTER_*` markers are retired.
- Population prompts rewritten to match, with an 800-word budget for the project section.
- LEAP Core synced with the framework's current `docs/leap-core.md`: stop before changing (not only breaking) public contracts, APIs, schemas, or paths; stop before acting on an unclear business rule that would change the result; extend the existing implementation and add or update tests for changed behavior; `Failed` covers an unexplained out-of-scope change.
- Documentation collapsed into `README.md` (setups, per-tool table, macOS/Linux and Windows install), `docs/install-and-upgrade.md`, and `docs/skills-installation.md`.
- Manifests consolidated into `manifests/latest.json`.

#### Added

- `scripts/check_pack.py` and a CI workflow: markers, metadata versus manifest, manifest-to-file consistency, LEAP Core drift (also against the framework), word budgets, links, and anchors.
- Per-tool setup table for Codex and Claude Code, and a "guardrails beyond instructions" section.

#### Reconciled with `main` (#5–#9)

The work merged to `main` after #4 is kept and adapted to the slimmer structure:

- #5 advisory delivery estimates: the managed-section estimation rules give way to LEAP Core, which reaches the framework's `docs/team-delivery-estimation.md` on demand. The repository and combined project sections keep the work tracker pointer and gain an "allocation / capacity source" pointer. Population prompts record pointers only, never rosters, allocations, or accepted estimates.
- #6 template metadata dates: superseded by the `0.2.0-candidate.2` metadata.
- #7 `docs/native-delegation-adapters.md`, #8 `docs/optional-execution-roles.md` and role overlays, and #9 `docs/execution-continuity.md` and continuity templates: kept unchanged apart from links. All of `templates/execution/` is listed in `manifests/latest.json`, and the README links them under "Optional add-ons".
- Links that #5–#9 added to the removed quickstart, upgrade, customization, and versioning docs now live in the README and `docs/install-and-upgrade.md`.

#### Removed

- `docs/quickstart.md`, `docs/LEAP_AGENTS_Quickstart.md`, `docs/LEAP_AGENTS_Separate_Global_and_Repo_Method.md`, `docs/upgrade-guide.md`, `docs/customization-guide.md`, `docs/versioning.md` (merged into the README and `docs/install-and-upgrade.md`).
- `manifests/template-inventory.json`, `manifests/compatibility.json` (merged into `manifests/latest.json`).
- `examples/global-AGENTS.example.md`, `examples/combined-local-trial-AGENTS.example.md` (identical to the templates).

### 0.2.0-candidate

#### Added

- Added advisory delivery-capacity estimation rules to separated global/repo and combined templates, and external system-of-record pointers in editable project sections (#5).
- Extended population prompts to locate approved work-tracker and allocation sources without importing a live roster or individual activity history (#5).
- Added optional native multi-agent delegation adapters (#7), execution role overlays and context mapping (#8), and execution continuity templates (#9).

- Added optional native Skill installation, project Skill starter and evidence-based population prompt.
- Added minimal LEAP help and semantic routing behavior to global, combined and repository Agent Pack templates.
- Aligned missing LEAP Cleanup invocation in supported bootstrap tables.

- Added capability- and cost-aware execution routing to the global and combined templates.
- Added E0-E4 capability classes and the `Implemented — execution unverified` versus `Execution verified` distinction.
- Added distributed guidance for the current LEAP project-documentation model:

  ```text
  Mission / Project Charter
          ↓
  Strategic Outcome
          ↓
  Initiative
          ↓
  Delivery Unit
          ↓
  Build Unit
  ```

- Added explicit Roadmap, Domain Map, Architecture, Planning Boundary Review, Delivery Unit collapse, and legacy Layer classification guidance.
- Added parallel-Initiative and current traceability examples.
- Added migration notes to `manifests/latest.json` and compatibility details to `manifests/compatibility.json`.

#### Changed

- Updated global, repository, and combined canonical templates.
- Required validation/capability analysis before execution-surface selection and prohibited cost optimization from weakening Definition of Done.
- Updated all three population Prompts.
- Replaced Layer-first sequential implementation guidance with Initiative, Delivery Unit, and bounded Build Unit behavior.
- Clarified that Roadmap is a scheduling and dependency view rather than permanent Initiative ownership.
- Clarified that Domains are persistent boundaries with many-to-many Initiative relationships.
- Clarified that Build Units are not necessarily independently deployable.
- Preserved the LEAP name, Layered House Standard, LEAP LHS, qualified Architecture Layers, public paths, and compatibility references.
- Updated examples, README, quickstart, upgrade, and customization guidance.
- Corrected manifests and navigation to use the repository's real canonical paths under `templates/separated/` and `templates/combined/`.
- Removed manifest claims that nonexistent top-level `global/`, `repo/`, `combined/`, or compatibility mirror files are canonical.

#### Compatibility

- No release tag has been created.
- Existing downstream Layer-based guidance remains a supported migration input.
- Downstream updates remain manual and review-based.
- Project-specific and local-override sections must be preserved during updates.

#### Previous unreleased candidate work

- Added setup-scenario guidance for separated, repository-only, and combined local-trial adoption.
- Added Agent Pack manifests and inventory.
- Added dependency and contract adapter guidance.
- Added LEAP Baseline State and Baseline Freshness Check guidance.
- Established the dedicated Agent Pack repository for distributable `AGENTS.md` templates.
