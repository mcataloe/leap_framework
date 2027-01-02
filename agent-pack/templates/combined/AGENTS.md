<!--
LEAP_AGENT_PACK_TEMPLATE:
  template: combined
  version: 0.25.0
  compatible_leap_framework: ">=0.1.0 <1.0.0"
  source: https://github.com/mcataloe/leap_framework/tree/main/agent-pack
  last_updated: 2027-01-02
  local_modification_notes: Record downstream edits here.
END_LEAP_AGENT_PACK_TEMPLATE
-->

# AGENTS.md - LEAP Combined Template

One file with LEAP Core and project guidance. Do not edit the managed section during population. Fill only the project section. Preserve all markers.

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

# Project Guidance

<!-- Keep this section under about 800 words. It loads every session. Link to docs/ for detail. Write TBD plus the exact owner question for anything evidence does not show. -->

## Project

- Name: `{{PROJECT_NAME}}`
- Summary: `{{ONE_PARAGRAPH_PROJECT_DESCRIPTION}}`
- Start here: `{{PATH_TO_SOURCE_TRUTH_ENTRYPOINT_OR_README}}`
- Work tracking / planning sources (if any): `{{JIRA_ADO_GITHUB_PROJECT_OR_DOC_PATHS_OR_NONE}}`
- Allocation / capacity source (if any): `{{ALLOCATION_OWNER_OR_SYSTEM_OR_NONE}}`

These are pointers only. Do not copy rosters, allocations, worklogs, or accepted estimates here. For effort or delivery estimates, follow [LEAP delivery estimation](https://github.com/mcataloe/leap_framework/blob/main/docs/team-delivery-estimation.md).

## Source truth

- Canonical docs: `{{CANONICAL_DOC_PATHS}}`
- Draft, archived, or do-not-use docs: `{{NON_CANONICAL_DOC_PATHS_OR_NONE}}`
- Last reconcile: `{{YYYY-MM-DD_OR_NEVER}}` via `{{Brownfield Charter / Governance / Manual}}`; known drift: `{{PATH_OR_NONE}}`

Do not invent reconcile history.

## Layout and stack

- `{{PATH}}`: `{{PURPOSE_AND_STACK}}`
- `{{PATH}}`: `{{PURPOSE_AND_STACK}}`

## Commands

```bash
{{INSTALL_COMMAND}}
{{TEST_COMMAND}}
{{LINT_OR_TYPECHECK_COMMAND}}
{{BUILD_COMMAND}}
```

Do not invent commands. Write `TBD` for unknown ones. Name any check that needs services, credentials, or a specific environment.

## Project rules

Rules that prevent a real failure in this repository: Architecture, data and migrations, contracts, security, UX, or AI behavior. Each rule should be concrete enough to check.

- `{{PROJECT_RULE_1}}`
- `{{PROJECT_RULE_2}}`

## Project stop conditions

- `{{STOP_CONDITION_1}}`: approver `{{OWNER_OR_ROLE}}`
- `{{STOP_CONDITION_2}}`: approver `{{OWNER_OR_ROLE}}`

## Branches and commits

- Base branch: `{{BASE_BRANCH_OR_TBD}}`
- `{{BRANCH_PR_OR_COMMIT_RULE_OR_TBD}}`

## Parking for user action (optional)

Delete this section unless the repository uses [Parking for the user's own action](https://github.com/mcataloe/leap_framework/blob/main/docs/user-action-parking.md), with or without the orchestrator.

- Parked label: `parked-label: {{PARKED_LABEL_OR_NONE}}`
- Label and comment without asking: `park-for-user-action` in the standing grants, `{{GRANTED_OR_NOT_GRANTED}}`

## Orchestration (optional)

Delete this section unless the repository uses the [LEAP Orchestrator Pattern](https://github.com/mcataloe/leap_framework/blob/main/docs/agent-orchestration.md). Settings this section leaves unset come from your companion repository's `orchestration/bindings.md`, and personal overrides go in the companion's git-ignored `.leap/local.md`. Work item material stays in the companion while work is in progress.

- Limits: `max-active-work-items: 3`, `max-waiting-on-user: 3`
- Helpers and agents: `helper-subagents: auto`, `max-helpers-per-agent: none`, `max-agents-per-work-item: none`, `max-agents-per-session: none`
- Intake: `intake-ranking: {{PRIORITY_SOURCE_THEN_TIE_BREAK_OR_TRACKER_PRIORITY_THEN_OLDEST}}`
- Plan gates: `{{GATE_EVIDENCE_AND_APPROVER_OR_NONE}}`
- Landing: `approval-signal: code-host`, `landing: merge-queue-if-available` (with no PR flow: `landing: local` and `approval-signal: orchestrator`; the user publishes), `automatic-landing: off`
- Tracker statuses (started, ready-for-review, done, blocked): `{{TRACKER_STATUSES_OR_TBD}}`
- Tracker approval bundles: `{{INTAKE_START_LANDING_CLOSE_OR_NONE}}`
- Decision channel: `{{DECISION_CHANNEL_OR_TRACKER_COMMENT}}`
- Standing grants: `{{STANDING_GRANTS_OR_NONE}}`
- Shared contracts, each with its consumers: `shared-contracts: {{CONTRACTS_AND_CONSUMERS_OR_NONE}}`

<!-- LEAP_PROJECT_SECTION_END -->

<!-- LEAP_LOCAL_OVERRIDES_BEGIN -->
<!-- Optional local team or developer notes. Keep durable project guidance in the project section. -->
<!-- LEAP_LOCAL_OVERRIDES_END -->
