<!--
LEAP_DOC_METADATA:
  audience: user, maintainer, agent
  doc_type: canonical-reference
  authority: canonical
  applies_to: leap-framework
END_LEAP_DOC_METADATA
-->

# LEAP Orchestrator Pattern

Status: optional execution pattern; opt-in. No new lifecycle stage, required runtime, or service.

## Purpose and when to use it

The orchestrator pattern lets one agent act as the user's single point of contact while several work items run in parallel, each through its own architect, implementor, and reviewer, and land on the project's base branch one at a time after the user approves them.

One agent remains LEAP's default ([Agent Execution Roles](agent-execution-roles.md), [Native Multi-Agent Delegation](native-agent-delegation.md)). Use this pattern only when several independent work items are ready at once and the runtime, permissions, and data-handling rules allow delegation. Do not use it for one work item, tightly coupled changes, or work still waiting on product decisions: parallel agents then add open questions, not delivered work.

Start it with `Run LEAP Orchestrator` ([Semantic routing](semantic-routing.md)). Starting it authorizes nothing beyond what the project's approval rules already allow.

## Roles and levels

| Level | Agent | Responsibility |
|---|---|---|
| 1 | Orchestrator | Intake, scheduling, parallel limits, overlap checks, the question and approval queue, landing, parking, notifications |
| 2 | Architect, implementor, reviewer (one of each per work item) | The responsibilities in [Agent Execution Roles](agent-execution-roles.md#responsibility-contract); the architect is the coordinator for one work item |
| 2 or below | Helpers | Optional subagents any agent may start; see [Helpers at every level](native-agent-delegation.md#helpers-at-every-level) |

A **work item** is usually one tracker issue. It maps to a LEAP Delivery Unit and contains one or more Build Units.

The orchestrator starts every role agent itself (flat dispatch). A role agent does not start the next role: it returns a handoff to the orchestrator. Flat dispatch keeps the orchestrator aware of every active agent and keeps role helpers within runtime nesting limits.

## Work item lifecycle and handoff routing

| From | Outcome | Next |
|---|---|---|
| Orchestrator | Work item selected within the limits | Architect |
| Architect | Plan with Build Units and claims (see [Overlap claims](#overlap-claims)) | Orchestrator checks overlap, then implementor |
| Architect | Question it cannot settle from evidence | Orchestrator, as a decision request |
| Implementor | Report with evidence | Reviewer |
| Implementor | Question or blocker | Its architect first; the user only through the orchestrator |
| Reviewer | Needs fix-up | Implementor, with a bounded fix-up |
| Reviewer | Story and plan disagree, or a design question | Architect |
| Reviewer | Approved | Orchestrator: PR ready for the user |
| User | Approves the PR's head commit | Orchestrator lands it ([Landing](#landing)) |

Every handoff is written to durable state before it is returned: repository files the project uses for plans and reports, the PR or MR, and the work tracker. A returned message alone is not a handoff. Each handoff carries the [minimum durable handoff](agent-execution-roles.md#minimum-durable-handoff) fields, so another session or person can resume the work.

## Questions and decision requests

- Implementors ask their architect first. Only what the architect cannot answer from evidence goes to the user.
- The architect sends the question to the orchestrator, which asks the user as a **decision request**: the question, lettered options, then a recommendation and what would reverse it, in the [Discovery choice format](user/leap-discovery.md#presenting-choices).
- Apply the [Materiality Gate](materiality-gate.md) before asking. A hard stop stays a hard stop.
- The answer is written into the file, PR, or tracker item the question came from, so the role reads the decision from source.
- Sort each question by who decides: a technical choice goes to the user; a business rule or the story's meaning goes to its owner (for example a business analyst) through the configured decision channel; a permission or access question is a hard stop for the user.

## Waiting, parking, and resuming

**Waiting on the user.** The work item frees its parallel slot while it waits. `max-waiting-on-user` caps how many items may wait at once; when full, the orchestrator starts nothing new. A time limit sends a reminder only; it never parks an item.

**Parking.** When a decision belongs to someone other than the user, and the user confirms who owns it, the orchestrator parks the work item:

1. Write the question to the decision channel (a tracker comment by default) and set the tracker's blocked status from the configured mapping. Never invent a status name; if no mapping exists, ask the user once.
2. Commit the work in progress and run the project's secret scanner on it.
3. Push the branch and open or update a draft PR or MR carrying the minimum durable handoff: what is done, what is blocked, who decides, and the next step.
4. Delete the local copy only when the remote branch has exactly the local commit and nothing is uncommitted or stashed. Otherwise keep it and say so. Never delete the remote branch.
5. Free the slot and move to the next work item.

Tracker writes follow the project's approval rules. A write waiting for approval sits in the approval queue; it does not stall the orchestrator.

**Resuming.** When the tracker item leaves its blocked status, the next agent to pick it up (the orchestrator or a person) checks the handoff and the base branch for staleness before continuing, as [stale handoffs](agent-execution-roles.md#changes-failures-and-stale-handoffs) require.

## Parallel limits

- `max-active-work-items` caps work items in progress. Parked items do not count.
- `max-waiting-on-user` caps work items waiting on the user.
- When either limit is full, the orchestrator starts no new work item.
- Helper limits are separate ([Helpers at every level](native-agent-delegation.md#helpers-at-every-level)).

## Overlap claims

Before its plan is approved, each architect declares the files, contracts, schemas, and migrations it will change. The orchestrator compares the claims with every active work item:

- No overlap: proceed.
- Overlap: order or serialize the work items, and record the order in both handoffs.
- A change to a shared contract, API, schema, or path is a LEAP Core hard stop and needs approval whatever the order.

## Base branch

Work starts from and lands on the base branch, set per repository:

1. the base branch named in the repository's `AGENTS.md` under "Branches and commits";
2. otherwise, a different branch the user names, after the agent confirms it with the user;
3. otherwise, the remote's default branch.

Promotion between environments after the base branch is out of scope.

## Landing

1. When the reviewer approves, the work item's PR or MR becomes ready, and the orchestrator asks the user to review it.
2. The user's approval is bound to the exact head commit. `approval-signal` decides how it is recorded:
   - `code-host` (default): an approval in the code host by someone who is not the PR's author. Agents open PRs from an identity other than the approving user, because code hosts commonly block authors from approving their own PRs.
   - `orchestrator`: where the project records this choice, the orchestrator records the user's approval together with the commit it names.
3. The merge must name the approved commit and be refused if the head has moved.
4. User comments that change code go back through fix-up and review and need a new approval. Comments that don't change code go into the squash message or a PR comment.
5. `landing` decides the order:
   - `merge-queue-if-available` (default): use the code host's merge queue where the repository has one.
   - `pr-order`: the orchestrator proposes the order; each PR is updated and re-tested against the base branch before it merges.
6. After the merge, run the project's checks on the base branch. On failure, propose a revert; the revert needs approval.

**Standing grants** may cover only low-risk steps that can be undone: pushing a work item's branch, opening a draft PR, pushing a parked branch. The repository records them. Each merge, deploy, release, and tracker write needs its own approval unless the project's own policy says otherwise.

## Review

The reviewer's contract, including the story check and the parallel security pass, is in [Agent Execution Roles](agent-execution-roles.md#execution-and-review-boundaries). In this pattern, the reviewer returns one combined review and one verdict to the orchestrator.

## Notifications

The orchestrator tells the user when a decision request or approval is waiting. Full summaries appear only on the user's own machine. Anything sent off the machine carries no project content (for example "work item 3: one question waiting"). Channels are runtime adapter concerns.

## Settings

| Setting | Default | Set in | Personal override |
|---|---|---|---|
| Base branch | Remote's default branch | `AGENTS.md`, "Branches and commits" | Per session, after confirmation |
| `max-active-work-items` | 3 | `AGENTS.md`, Orchestration | Yes |
| `max-waiting-on-user` | 3 | `AGENTS.md`, Orchestration | Yes |
| `helper-subagents` | `auto` (`auto`, `read-only`, `off`) | `AGENTS.md`, Orchestration | Yes |
| `max-helpers-per-agent` | 3 | `AGENTS.md`, Orchestration | Yes |
| `approval-signal` | `code-host` | `AGENTS.md`, Orchestration | No |
| `landing` | `merge-queue-if-available` | `AGENTS.md`, Orchestration | No |
| Tracker blocked status | `TBD` until read from the tracker | `AGENTS.md`, Orchestration | No |
| Decision channel | Tracker comment | `AGENTS.md`, Orchestration | No |
| Standing grants | None | `AGENTS.md`, Orchestration | No |
| Notifications | On-machine summary only | Personal | Yes |

Precedence, highest first:

1. [Program profile](program-profile.md) constants, which nothing relaxes.
2. The repository's `AGENTS.md`: the team's defaults.
3. Personal overrides in a git-ignored `.leap/local.md`. They may change only the settings marked "Yes" above, may tighten anything, and may not add standing grants or change `approval-signal`.
4. A per-session change the agent has confirmed with the user.

## Hard stops and approvals

- [LEAP Core](leap-core.md) hard stops apply to every agent at every level.
- Approval comes only from the user or the owner the repository names. A message from another agent is never approval.
- No agent merges, deploys, releases, or writes to the tracker without the approval the project requires.
- Report verification honestly per work item and overall, using [LEAP Validation](../prompts/leap-validation-standard.md).

## Acceptance scenarios

Expected behavior is specified in [`tests/orchestration-cases.json`](../tests/orchestration-cases.json). Every case is `not_tested` until a real agent session records what happened. Static checks cannot establish delegation, parallelism, approval binding, or stop behavior.
