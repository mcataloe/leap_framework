# Orchestrator bindings: {{PROJECT}}

Your settings for running the LEAP orchestrator on this project. The `leap-orchestrator` Skill reads them at every check.

- One `- key: value` per line. A key that takes a list may repeat.
- The project's own `AGENTS.md` wins. These lines fill only what it leaves unset, and may tighten anything.
- `TBD` means the orchestrator asks instead of guessing.
- Names, defaults and precedence: `.leap/framework/docs/agent-orchestration.md`, "Settings".
- No credentials, tokens or personal data here.

## Tracker

Where work items come from and how their status moves. Read the status names from the tracker's workflow; never invent one.

- tracker: TBD
- intake-query: TBD
- intake-ranking: tracker priority or rank, then oldest first
- labels: none
- parked-label: TBD
- status-started: TBD
- status-ready-for-review: TBD
- status-done: TBD
- status-blocked: TBD
- tracker-approval-bundles: none
- decision-channel: tracker comment

## Branches and landing

One `base-branch` line per project repository: `<host/owner/repo> <branch>`. `standing-grants` takes only `push-work-branch`, `open-draft-pr`, `push-parked-branch` or `park-for-user-action`, and only when the project's own rules say nothing about them. `automatic-landing: local` lets a tool you control approve merges into the local base branch, and nothing else; it needs `landing: local`.

- base-branch: TBD
- branch-pattern: <ISSUE-KEY>-<slug>
- worktree-root: TBD
- approval-signal: code-host
- landing: merge-queue-if-available
- automatic-landing: off
- standing-grants: none
- companion-push: ask

## Limits

- max-active-work-items: 3
- max-waiting-on-user: 3
- helper-subagents: auto
- max-helpers-per-agent: none
- coordinator: none

## Gates

One `plan-gates` line per gate, in order: `<name> | <evidence> | <approver>`.

- plan-gates: none
- design-tool: none

## Shared numbers, resources and contracts

One line per sequence, resource or contract. `number-sequences: <name> | <where it is recorded>`. `shared-resources: <name> | <how lanes share it>`, for example a port range, a single browser or a development database. `shared-contracts: <contract> | <consumers>`, for example a command's output that another tool reads.

- number-sequences: none
- shared-resources: none
- shared-contracts: none

## Questions

- delegated-answers: off
- delegation-ask-list: default
- delegation-tripwire: default

## Closeout record

Set per project. While any is `TBD`, no record is written. LEAP has not yet decided what a record contains or when it ships (TBD-1 and TBD-2 in "Closeout record"), so leave content and timing `TBD` unless your project has decided them.

- closeout-record-dir: TBD
- closeout-record-content: TBD
- closeout-record-timing: TBD
