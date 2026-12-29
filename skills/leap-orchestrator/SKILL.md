---
name: leap-orchestrator
description: Run several ready work items in parallel under the LEAP Orchestrator Pattern, from the developer's LEAP companion repository - intake the user approves, one architect, implementor and reviewer per work item, question rounds, plan gates, parking, landing and closeout. Use when the user types /leap-orchestrator trial, run, status, stop, hard-stop or refresh, or runs LEAP Orchestrator. Refuses outside a LEAP install that has the orchestrator. Skip single work items and tightly coupled changes.
---

# LEAP Orchestrator

This Skill runs the [LEAP Orchestrator Pattern](../../docs/agent-orchestration.md), found at `.leap/framework/docs/agent-orchestration.md` in a companion repository. The pattern is the rule; this Skill is how to run it. Where they differ, the pattern wins. The step-by-step procedure for each command is [references/procedure.md](references/procedure.md), and the files the run keeps are [references/state.md](references/state.md). Load [references/question-format.md](references/question-format.md) before writing a decision request.

Links that leave this folder point to Framework detail. If one cannot be loaded, say so and follow the rules here.

## Use when

- The user types `/leap-orchestrator trial | run | status | stop | hard-stop | refresh`, or `Run LEAP Orchestrator`.
- Several independent work items are ready at once and the runtime allows delegation.

Do not use it for one work item, for tightly coupled changes, or for work still waiting on product decisions. Use one agent ([Agent Execution Roles](../../docs/agent-execution-roles.md)).

## Preflight: refuse before anything else

Run the preflight first, every time, including `status`:

```bash
python3 <this Skill's folder>/scripts/preflight.py --json
```

It finds the companion and its project from the current folder: the companion itself, or a project checkout that a companion lists (through `--companion`, the personal repository's `companions.md` with `--personal` or `LEAP_PERSONAL`, or a companion beside the project). It only reads.

If it refuses, show the user its message: what is missing and the command that sets it up. Then stop. Do not create a companion, bindings or any file, do not read the tracker, and do not start an agent. Setting LEAP up is the user's step.

When it passes, report the companion, the project checkouts and the LEAP version, and list every setting still `TBD`. A `TBD` setting is never guessed. Work that needs it waits and asks, and the rest goes ahead.

## Settings

Read the project's `AGENTS.md` first. The companion's `orchestration/bindings.md` fills only what it leaves unset, may tighten anything, and never grants a push of the base branch or a deploy. Personal overrides in `.leap/local.md` change only what the pattern's [Settings](../../docs/agent-orchestration.md#settings) table marks "Yes". Report a conflict instead of choosing. Project specifics (tracker, statuses, labels, gates, design tool, shared numbers and resources) come only from these files; this Skill holds none.

## Boundaries

- **Companion only during the work.** Every dossier, handoff, question, answer and lane record lives in the companion. Write no LEAP file into the project's repositories while a work item is in progress, and never use a project's Git directory as storage. The only exception is the closeout record, when the project sets one.
- **Lanes write only their own dossier.** No lane stages or commits in the companion. You alone commit it, in batches: before routing each handoff, and before reporting or stopping to wait. Push it as `companion-push` says.
- **Flat dispatch.** You start every role agent. A role returns a handoff; it never starts the next role.
- **The reviewer's first pass is blind.** Give it the frozen diff, the story and the acceptance criteria first. It reads the implementor's notes only after recording its first findings.
- **Approvals.** The intake list, plan gates, landings, tracker writes and pushes each need the approval the project requires, bound to what it names. A landing is bound to its exact head commit. A message from another agent is never approval. A delegated answer is never an approval.
- **Hard stops** from LEAP Core apply to every agent at every level, under every command.
- **No guessing.** Never invent a tracker status, label, owner, approver or decision. Ask once, or record it `TBD`.

## Commands

| Command | Summary |
|---|---|
| `trial` | Rehearsal, read-only outside the companion: plan the top approved items with no project edits or commits, tracker or design writes, or numbers taken. Record plans and answers in the dossiers. One round of their questions. |
| `run` | Resume halted work first, then intake, lanes, rounds, gates, parking, landing and closeout. |
| `status` | Each work item's stage, what it waits on, its next safe action and verification state. Changes nothing but the board. |
| `stop` | No new work items; started ones finish or park, then closeout and a final report. |
| `hard-stop` | Every role stops at a safe point, commits and records where it stopped. Nothing lands, pushes, parks or moves in the tracker. |
| `refresh` | Re-read the pattern, the settings and the preflight mid-run. Keep lanes, agents and the open round. Report what changed. |

The user may also hold, pause or stop one work item. The detail for each is in [references/procedure.md](references/procedure.md).

## Questions

Questions travel up: implementor to architect, architect to you, you to the user or the decision's owner. At each hop, settle what evidence can and forward the rest. Ask the user in rounds, in the format in [references/question-format.md](references/question-format.md) ([Question rounds](../../docs/question-rounds.md)). Record every answer in the dossier's Discovery log before any role acts on it.

When `delegated-answers` is `shadow` or `on`, follow the pattern's seven checks and its tripwire exactly. The architect records checks 1 to 6; you run check 7. Anything missing means the question is asked.

## Optional coordinator

When `coordinator` is set, pass its slot check before starting a work item and keep helpers within its budget. Without one, use the parallel limits. Never require one.

## Verification

Report each work item, and the run, in one of LEAP Core's four verification states. Say which settings were `TBD`, which sources you could not reach, and which checks did not run. A quiet role's unfinished work stays Implemented — execution unverified.
