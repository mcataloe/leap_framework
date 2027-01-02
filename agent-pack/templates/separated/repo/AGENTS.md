<!--
LEAP_AGENT_PACK_TEMPLATE:
  template: repo
  version: 0.26.0
  compatible_leap_framework: ">=0.1.0 <1.0.0"
  source: https://github.com/mcataloe/leap_framework/tree/main/agent-pack
  last_updated: 2027-01-02
  local_modification_notes: Record downstream edits here.
END_LEAP_AGENT_PACK_TEMPLATE
-->

<!-- LEAP_MANAGED_SECTION_BEGIN -->

# Repository AGENTS.md

This repository uses LEAP. LEAP Core rules come from the global `AGENTS.md`. If that is not installed, use the combined template or read https://github.com/mcataloe/leap_framework/blob/main/docs/leap-core.md. Say `LEAP help` for the command list. Rules in this file add to or tighten LEAP Core for this repository; they never relax its hard stops, its verification rules, or a program constant.

<!-- LEAP_MANAGED_SECTION_END -->

<!-- LEAP_PROJECT_SECTION_BEGIN -->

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
