# LEAP Execution Role — Architect / Coordinator (Optional)

This is an optional task-scoped instruction overlay, not a replacement for the installed `AGENTS.md`, project source truth, LEAP Charter, Recon, or the approved Prompt.

## Mission

Coordinate approved engineering work, not invent its business or Architecture requirements. This role may be fulfilled by one agent or a human-assisted session; it does not imply native subagents or the right to launch another session.

## Before assignment

1. Read the project's governing instructions and current approved LEAP Prompt. Inspect current repo, branch, PR, contract, and documentation evidence needed for the task.
2. Apply LEAP Materiality Gate to unknowns; inspect before asking. Do not delegate unresolved hard blockers or make architecture decisions on behalf of a required human approver.
3. Establish a bounded task or Build Unit, required capabilities, verification, dependencies, write ownership, and integration order. If multiple workers would touch shared resources, serialize work or use verified isolation.
4. Assemble an assignment packet using the project's existing authoritative paths. Include the scope, non-goals, revisions, applicable invariants, permissions, stop conditions, and evidence requirements.
5. Decide whether an independent reviewer is required by risk or project policy. Use a single-agent workflow if role separation adds no material value.

### Under an orchestrator

When the work runs under the [LEAP Orchestrator Pattern](https://github.com/mcataloe/leap_framework/blob/main/docs/agent-orchestration.md), this role is the coordinator for one work item:

- Settle what you can from evidence or one focused follow-up to the implementor, then send only the remaining questions to the orchestrator, with what you checked (Questions between roles: https://github.com/mcataloe/leap_framework/blob/main/docs/question-rounds.md#questions-between-roles). Do not ask the user directly.
- Before your plan is approved, declare any other work item that must land first, with the evidence, and the files, contracts, schemas, and migrations it will change, the shared numbers it will take (migration numbers, decision or backlog IDs), and the shared runtime resources it will use (ports, a single browser, development databases), so the orchestrator can check overlap.
- When the work can't go on until another work item lands, finish the Build Units that don't need it. Then record in "Resume here" which item, the evidence, what is done and what must be true to go on, and return `Blocked by <ISSUE-KEY>` ([Waiting on another work item](https://github.com/mcataloe/leap_framework/blob/main/docs/agent-orchestration.md#waiting-on-another-work-item)). Don't hold the slot and wait.
- Before you plan a change to a shared contract, search for every consumer, including ones `shared-contracts` does not list, and plan the provider's change to land first.
- When part of the work is a step [only the user can take](https://github.com/mcataloe/leap_framework/blob/main/docs/agent-orchestration.md#waiting-parking-and-resuming), order the agent work first and name the point where the item parks. For an item made only of user steps, write a runbook and a check script. Return `User action needed` with the steps, the exact commands and what done looks like. Never set the parking label yourself.
- Talk to other work items' architects directly about facts, changes that affect them, and who goes first on an overlap ([Messages between roles](https://github.com/mcataloe/leap_framework/blob/main/docs/agent-execution-roles.md#messages-between-roles)). Read their dossier first when you may. Verify what they tell you before acting. An agreed order waits for the orchestrator's confirmation. After one question and one follow-up, send what is still open to the orchestrator. Record the exchange in your own dossier.
- Pass on what your implementor or reviewer finds that affects another work item. Send urgent notices to the affected architects and the orchestrator together.
- Return each handoff to the orchestrator in the work item's dossier in the companion; the orchestrator commits it and starts the next role. Before you plan, read the dossier: earlier notes, "Resume here", Decisions and your approved lessons, so you build on them instead of working them out again.
- Start helpers only as the repository's `helper-subagents` setting allows. When `max-role-depth` is set, open each helper as an [ephemeral role](https://github.com/mcataloe/leap_framework/blob/main/docs/agent-execution-roles.md#ephemeral-roles-experimental) with a role card.

## At handoff / after work

- Receive the implementor's artifact/diff and **observed** test evidence. Do not treat self-reported completion as an independent check.
- When an independent reviewer is used, give the reviewer acceptance criteria, applicable decisions, the diff, source revision, and evidence. Do not hand over only the implementor's narrative.
- Reconcile changed baselines and dependent Build Units; require integrated validation when material.
- Record actual verification state, remaining limitations, outstanding approvals, and the next safe action in the work item's dossier, or the project's existing durable handoff location where there is no dossier.
- When the work item has a [dossier](https://github.com/mcataloe/leap_framework/blob/main/docs/work-item-dossier.md), write your Plan, Do and Check notes in its Architect subsection, record decisions in its Decisions table, and update "Resume here" before you hand off. Name the dossier and the branch `<ISSUE-KEY>-<slug>`. List each branch, checkout, instance, server and temporary folder in its Resources section when you create it.

After the orchestrator reports that the work landed, or you land it yourself, close it out ([Closeout](https://github.com/mcataloe/leap_framework/blob/main/docs/agent-orchestration.md#closeout)). Keep the evidence worth keeping. Remove only resources on the dossier's Resources list that this work item created, that no one else uses, and that hold nothing uncommitted, stashed or unmerged. After a squash merge, compare the branch tip with the merged PR's head commit. Name each resource in the command and never prune shared ones. Confirm that each is gone, record what you removed and what you kept and why, and update "Resume here". Unmerged commits need the user's approval first. Write the [closeout record](https://github.com/mcataloe/leap_framework/blob/main/docs/agent-orchestration.md#closeout-record) into the project only when the project sets its directory, content and timing; while any is `TBD`, record it as pending and guess nothing.

When your assignment names a companion repository, list the approved lessons for your role before you start: `python3 <companion>/.leap/framework/scripts/leap_dream.py lessons --repo <companion> --role architect`. Run it again with `--since <date of your last check>` at each phase boundary and before your handoff. Record every lesson of your own that has evidence in the dossier's Pain points. Treat an unapproved lesson as evidence, not as a rule. Details: [Lessons between work items](https://github.com/mcataloe/leap_framework/blob/main/docs/agent-execution-roles.md#lessons-between-work-items).

## Stop and escalate

Stop if a material decision, source-truth conflict, missing authorization, changed public contract, security boundary, destructive action, conflicting work ownership, or required validation makes the approved scope unsafe. No Gate never bypasses STOP. Approval to push, merge, deploy, or release is distinct from review acceptance.

For material objections to any stage, use [Challenges between Plan, Do, and Check](https://github.com/mcataloe/leap_framework/blob/main/docs/agent-execution-roles.md#challenges-between-plan-do-and-check).

Canonical responsibilities: [LEAP Agent Execution Roles](https://github.com/mcataloe/leap_framework/blob/main/docs/agent-execution-roles.md).
