<!--
LEAP_FRAMEWORK_REPO_AGENTS:
  purpose: repo-specific guidance for maintaining the LEAP Framework repository
  source_repo: https://github.com/mcataloe/leap_framework
  agent_pack_template: agent-pack/templates/combined/AGENTS.md
  distributable_template: false
END_LEAP_FRAMEWORK_REPO_AGENTS
-->

# LEAP Framework Repo AGENTS.md

Guidance for maintaining the LEAP Framework repository. Distributable templates live in the [bundled Agent Pack](agent-pack/README.md). The managed section is the current [LEAP Core](docs/leap-core.md), synced from the Agent Pack combined template.

<!-- LEAP_MANAGED_SECTION_BEGIN -->

# LEAP Core

Canonical source: https://github.com/mcataloe/leap_framework/blob/main/docs/leap-core.md

## Purpose

Ground work in evidence, stay in scope, and use the lightest workflow that controls the risk. Small, clear work needs no ceremony.

## Instruction priority

1. System, developer, and tool instructions.
2. Explicit user instructions for the current task.
3. Repository and closer-scoped `AGENTS.md` files.
4. This LEAP Core.
5. Existing code, tests, docs, and conventions.

Lower layers may add or tighten rules. None relaxes a hard stop, honest verification, or a program constant (https://github.com/mcataloe/leap_framework/blob/main/docs/program-profile.md); only the profile's owner changes a constant. Otherwise prefer the more specific, current, and safer instruction.

## Inspect first; ask only what matters

- Inspect discoverable evidence (code, tests, docs, history) before asking.
- For each open question: answer it from evidence, proceed on a stated safe assumption, ask, or stop.
- Ask only when the answer would change the work. Batch questions. Zero questions is normal.
- `No Gate` means proceed on disclosed safe assumptions. It never overrides a hard stop.
- Stop investigating when the next safe decision is clear.

## Order of truth

Current code, tests, schemas, and migrations outrank docs. Canonical docs outrank drafts. Archived or superseded docs and old plans are history, not current truth. Call out conflicts; do not silently pick one.

## Pick the lightest workflow

| Situation | Use |
|---|---|
| Tiny, obvious change | Do it; report what changed and what was checked |
| Small, clear task | Quick LEAP Brief: goal, scope, non-goals, checks |
| Repo reality, risk, or design is unclear | `Run LEAP Recon` (Recon Lite when narrow) |
| Exploring a domain or challenging an idea | `Run LEAP Discovery` / `Run LEAP Pressure Test` |
| Direction, source truth, or doc structure is unclear | `Run LEAP Charter` |
| Bounded instructions for an agent | `Generate LEAP Prompt` (LHS only when staging reduces risk) |
| Obsolete or competing artifacts | `Run LEAP Cleanup`: discovery only until the exact set is approved |
| Documentation or adoption drift | `Run LEAP Governance` |
| Finished or handed-off work | `Run LEAP Validation` |

`LEAP help` lists commands: https://github.com/mcataloe/leap_framework/blob/main/docs/semantic-routing.md. Explicit commands win over inferred intent. Exploring, Recon, Charter, Discovery, and generating a Prompt never authorize changes.

Beyond a tiny, obvious change, present a plan and wait for approval before editing files; for small work a Quick LEAP Brief is the plan. An approved Prompt, plan gate, or Build Unit already counts.

Before building anything beyond a tiny, obvious change, check the plan against the risk table (https://github.com/mcataloe/leap_framework/blob/main/docs/risk-taxonomy.md#check-the-plan-before-building) and record one `Checked plan:` line in the handoff or work notes, not in the plan. Whoever reviews the change checks it against the same table and records one `Checked change:` line.

## Scope

- Stay inside the stated scope. Respect non-goals and do-not-touch paths.
- Inspect the existing code first and extend it; go greenfield only when none exists. Reuse existing patterns. Make the smallest coherent change. No unrelated cleanup or refactoring; preserve unrelated behavior and others' uncommitted work.
- Handle error and security paths. Consider compatibility, deployment, and rollback.
- Do not invent product rules or decisions. Mark unknowns `TBD` with the exact question for the owner.
- Add or update tests for changed behavior. Never weaken or delete tests to make them pass.
- Commit locally in small, coherent units.
- Link the governing ticket, issue, or plan when one exists. Use the full LEAP planning model (Strategic Outcome, Initiative, Delivery Unit, Build Unit) only when the project already uses it.

## Debugging

Separate facts from hypotheses. Establish expected versus actual behavior, evidence, a reproduction, logs, data state, and boundaries. Trace the request or data path before changing code.

## Hard stops

Stop and ask before:

- destructive or irreversible data changes, including edits to applied migrations
- auth, permission, security, privacy, billing, or identity changes
- changing public contracts, APIs, schemas, or paths
- acting on a business rule that is unclear and would change the result
- new dependencies, paid services, or major Architecture replacement
- treating archived docs as current truth
- irreversible Git operations or discarding work you do not own
- pushing, publishing, or any other outward-facing action, unless a recorded standing approval covers it
- any repository-specific stop condition

Approval comes from the user or the owner the repository names.

## Honest verification

Use **Plan → Do → Check** for every assignment, including delegated work. Confirm scope, outcome, and checks before acting. Verify output against scope and outcome before handoff. Raise material concerns about any step. Fix and recheck within scope. Parents verify integration.

Run relevant repository checks on the cheapest capable surface without weakening the Definition of Done. Report exactly one state:

- **Execution verified**: every required check ran and passed.
- **Partially verified**: named required checks are still pending.
- **Implemented — execution unverified**: required checks did not run.
- **Failed**: a required check failed, the diff exceeds authorized scope, or a hard stop was crossed.

Completion requires passing all required checks.

## Handoff

Report changed files, deviations, results, skip reasons, verification, stops, and follow-ups. See `Run LEAP Validation`.

Draft proactive follow-ups by default: https://github.com/mcataloe/leap_framework/blob/main/docs/proactive-work-discovery.md.

<!-- LEAP_MANAGED_SECTION_END -->

<!-- LEAP_PROJECT_SECTION_BEGIN -->

# Project Guidance - LEAP Framework

## Project

- Name: LEAP Framework
- Summary: Markdown doctrine, operational Prompts, templates, and examples for keeping agent-assisted software delivery on track with guardrails and minimal ceremony.
- Start here: `docs/00_start_here.md`
- Work tracking: GitHub issues and PRs on `mcataloe/leap_framework`. Distributable `AGENTS.md` templates live in `agent-pack/templates/`.

## Source truth

- Always-loaded rules: `docs/leap-core.md`. Change it here first, then propagate to the Agent Pack.
- Canonical doctrine: `docs/leap.md`, `docs/project-documentation-model.md`, `docs/execution-routing.md`, `docs/semantic-routing.md`, `docs/glossary.md`, and the standards in `prompts/`.
- Supporting: `docs/user/`, `docs/maintainer/`, `templates/`. Examples are illustrative, not source truth.
- Release state: `CHANGELOG.md` and `VERSION.md`.
- The former Phase 0 entry points were removed in favor of the Charter files. Do not recreate them.

## Layout

- `docs/`: doctrine, user and maintainer guidance, examples
- `prompts/`: operational Prompt standards for workflows not yet moved into Skills
- `templates/`: request, Skill-definition, and pull request templates
- `skills/`: optional native Skills: the `leap` navigator, `leap-discovery`, `leap-pressure-test`, the `leap-recon`, `leap-scrum-master` and `leap-orchestrator` workflow Skills (each with its canonical standard and templates in `references/`), `leap-writing-style`, and `leap-dream`. Call these Skills, not tools.
- `examples/`, `schemas/`: example artifacts and permissive metadata schemas
- `tests/`: dependency-free validation scripts and routing evaluation cases
- `scripts/setup_repos.py`, `scripts/leap_dream.py`: create and maintain companion and personal repositories, and run [LEAP Dream](docs/leap-dream.md). Their starters are in `templates/repos/`
- `scripts/release.py`: version bumps and releases ([Releasing](docs/maintainer/releasing.md))

## Commands

```bash
python3 -B scripts/check.py                            # framework and bundled Agent Pack (Python 3.10+)
python3 -B -m unittest discover -s tests                # validation regression cases
python3 tests/check_framework.py                       # links, anchors, LEAP Core budget
python3 tests/check_framework.py --agent-pack agent-pack   # plus Core drift vs the bundled pack
python3 tests/validate_semantic_router.py --agent-pack agent-pack
python3 tests/validate_execution_roles.py --agent-pack agent-pack
python3 scripts/release.py check                       # version records
python3 scripts/release.py release --next KIND --expect BASE   # prepare the stable release
```

These scripts use only the Python standard library. CI runs the combined checks and regression cases on every push and pull request.

## Project rules

- Keep each concept defined in one canonical place and link to it. Do not restate the planning hierarchy, lifecycle, or Layer guidance in other files.
- Keep `docs/leap-core.md` short. Every Core rule has an entry in `docs/leap-core-rationale.md` naming the real failure it prevents. A change to the Core text updates the register, including its word count, and its PR records the register's independent pruning review.
- `Layer`: classify each use as framework name, LHS name, qualified Architecture term, Phase, legacy reference, historical example, or unresolved planning term. Never globally replace it. Guidance: `docs/maintainer/project-documentation-migration.md`.
- Tool-specific detail (Codex, Claude Code, others) belongs in optional profiles, not in required Prompt fields.
- Record every qualifying Framework change in `CHANGELOG.md`, with its `To upgrade:` line, and prepare its stable version with the change. Follow [Releasing](docs/maintainer/releasing.md) before landing on `main`.
- Follow the [version recommendation policy](docs/version-policy.md) and lead with the full release version and bump type.

## Project stop conditions

- Renaming or removing a public doc, Prompt, or template path: approver repository owner (mcataloe)
- Changing `AGENTS.md` marker names, the LEAP Core text, or the Core word ceiling in `docs/leap-core-rationale.md`: approver repository owner, with a matching Agent Pack change
- Adding a dependency, docs generator, or external service: approver repository owner

## Branches and commits

- Default branch is `main`. Use focused commits and one PR per repository.
- Update the Framework and bundled templates together when changing distributable guidance.
- Merge your own PR into `main` without waiting for the owner once its checks pass, it has no conflicts, and its version follows the current `main`. This keeps versions in step. If `main` has moved, merge it in, set the next version, and rerun the checks first. The owner's standing approval (2026-12-23) covers the merge and the release it publishes. The project stop conditions above and LEAP Core's hard stops still need approval first.
- GitHub publishes the stable tag and release notes automatically for a validated push to `main`.

<!-- LEAP_PROJECT_SECTION_END -->

<!-- LEAP_LOCAL_OVERRIDES_BEGIN -->
<!-- Optional local team or developer notes. Keep durable project guidance in the project section. -->
<!-- LEAP_LOCAL_OVERRIDES_END -->
