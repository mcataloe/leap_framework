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
| 1 | Orchestrator | Intake, scheduling, parallel limits, overlap checks, project gates, the question and approval queue, landing, parking, notifications |
| 2 | Architect, implementor, reviewer (one of each per work item) | The responsibilities in [Agent Execution Roles](agent-execution-roles.md#responsibility-contract); the architect is the coordinator for one work item |
| 2 or below | Helpers | Optional subagents any agent may start; see [Helpers at every level](native-agent-delegation.md#helpers-at-every-level) |

A **work item** is usually one tracker issue. It maps to a LEAP Delivery Unit and contains one or more Build Units.

The orchestrator starts every role agent itself (flat dispatch). A role agent does not start the next role: it returns a handoff to the orchestrator. Flat dispatch keeps the orchestrator aware of every active agent and keeps role helpers within runtime nesting limits.

## Intake

The user approves which work items run and in what order.

1. The orchestrator proposes an **intake list**: the ready work items, ranked by `intake-ranking` (a priority source, then a tie-break). The default ranks by the tracker's own priority or rank order, then oldest first.
2. The user approves the list, and may reorder it, add to it, or remove items.
3. The orchestrator fills free slots from the approved list, in order. It starts nothing that is not on the approved list.
4. When new work becomes ready, or the priority source changes the order, the orchestrator proposes an updated list. It never reorders or extends the approved list on its own.

Keep advisory drafts in the handoff. Admit discovered work through the existing readiness and intake approval steps. [Proactive Work Discovery](proactive-work-discovery.md)

**Resume before starting.** Before starting any work item from the approved list, the orchestrator looks for existing durable state for it: a handoff file on any local or remote branch, a branch named for it, an open PR or MR, the tracker's status and comments, and an existing worktree or clone. It also looks for the work item's [dossier](work-item-dossier.md). If it finds any of these, it resumes that work item, running the [stale-handoff check](agent-execution-roles.md#changes-failures-and-stale-handoffs), and never starts a second one for the same item.

## Work item lifecycle and handoff routing

| From | Outcome | Next |
|---|---|---|
| Orchestrator | Work item reached on the approved intake list, within the limits | Architect |
| Architect | Plan with Build Units and claims (see [Overlap claims](#overlap-claims)) | Orchestrator checks overlap, then runs any [plan gates](#plan-gates) |
| Architect | Question it cannot settle from evidence | Orchestrator, as a decision request |
| Plan gate | Passed, with its approval recorded | Next gate, or the implementor |
| Plan gate | Waiting on its approver | Waiting on the user, or parked when the approver is someone else |
| Implementor | Report with evidence | Reviewer |
| Implementor | Question or blocker | Its architect first; the user only through the orchestrator |
| Reviewer | Needs fix-up | Implementor, with a bounded fix-up; the architect after a [second failed fix-up](#quiet-roles-and-repeated-fix-ups) |
| Reviewer | Story and plan disagree, or a design question | Architect |
| Architect | Fact, notice or overlap to raise with another work item | That work item's architect ([Between work items](#between-work-items)) |
| Any role | Ends or goes quiet without a handoff, question or blocker | Orchestrator checks durable state first ([Quiet roles](#quiet-roles-and-repeated-fix-ups)) |
| Any role | Material challenge to a plan, implementation, or review finding | Route through the orchestrator using [Challenges between Plan, Do, and Check](agent-execution-roles.md#challenges-between-plan-do-and-check) |
| Reviewer | Approved | Orchestrator: ready for the user's review ([Landing](#landing)) |
| User | Approves the head commit | Orchestrator lands it |
| Orchestrator | Landed, or abandoned by the user | Architect closes it out ([Closeout](#closeout)) |
| Architect | Closeout recorded | Orchestrator frees the slot |

## Durable state

Every handoff is written to durable state before it is returned. A returned message alone is not a handoff. Each handoff carries the [minimum durable handoff](agent-execution-roles.md#minimum-durable-handoff) fields, so another session or person can resume the work.

Durable state is, in order of preference:

1. the files the project already uses for plans and reports;
2. the PR or MR;
3. the work tracker;
4. where the project has none of the first two, a committed handoff file on the work item's branch: `.leap/handoffs/<work-item>.md`.

Each work item also keeps a [dossier](work-item-dossier.md), named `<ISSUE-KEY>-<slug>` like its branch. The orchestrator opens it from the [template](../templates/leap-work-item-dossier-template.md) at intake, and each role updates its own notes and "Resume here" before returning a handoff. Where the dossier is the committed handoff file, `<work-item>` is that name.

A state file inside the Git directory (for example under `.git/`) does not count. It survives a lost session, but not removal of the worktree or clone, and no one else can see it. Use it only as a local cache. Git-ignore `.leap/local.md` only, not the whole `.leap/` folder, so handoff files can be committed.

## Quiet roles and repeated fix-ups

**A role goes quiet** when its session ends, or it stops reporting, without a handoff, a question or a blocker. Silence is neither completion nor failure. The orchestrator looks for quiet roles whenever it routes a handoff, and before it reports progress or stops to wait.

1. **Look first.** Compare the dossier, the branch and its worktree (including uncommitted changes), and the PR with what they held before. A check that is still running is activity, not silence.
2. **If a complete handoff is already in durable state,** route it as usual.
3. **Otherwise ask the same role to continue** from what it left, and name what is there and what is missing. If its session cannot continue, start a new one for the same role in the same worktree, once the old one has ended.
4. **After two attempts in a row with no new activity, stop.** Tell the user which work item it is, what exists, what is missing, and what could be done next. The item then waits on the user, and other work items continue.

The orchestrator does not discard or redo a quiet role's work, finish it itself, or report it as done. Work without its checks stays Implemented — execution unverified.

**Fix-ups that keep failing.** When a second fix-up for the same problem fails review, the implementor does not get a third. The work goes to the architect with each finding and what each fix-up tried. The architect decides whether the plan, the assignment or the finding is wrong, and returns a corrected one. A changed plan needs its approval and [plan gates](#plan-gates) again. If the next fix-up fails too, the orchestrator tells the user. A finding about a different problem starts its own count.

## Questions and decision requests

- Implementors ask their architect first. At every hop, follow [Questions between roles](question-rounds.md#questions-between-roles): check outgoing questions, settle what the evidence or a focused follow-up can, and forward only what remains, with the evidence already checked.
- The architect sends unresolved questions to the orchestrator, which first tries to settle them within its authority, including from other work items' evidence. It asks the user what remains as a **decision request** in the [LEAP question rounds](question-rounds.md#question-format) format.
- Apply the [Materiality Gate](materiality-gate.md) before asking. A hard stop stays a hard stop.
- The answer is written into the file, PR, or tracker item the question came from, so the role reads the decision from source.
- Sort each question by who decides: a technical choice goes to the user; a business rule or the story's meaning goes to its owner (for example a business analyst) through the configured decision channel; a permission or access question is a hard stop for the user.
- **Rounds.** Decision requests go out in rounds. A round holds every request waiting when the orchestrator stops, that is, when no work item can continue without an answer. The orchestrator does not hold a round back to wait for a slow work item, unless that item's claims overlap another waiting item's; then it waits for the overlapping evidence. If that evidence settles the waiting question, record the answer and close the owner request. Track any remaining implementation evidence separately. The [round limit](question-rounds.md#round-limit) applies: overflow stays visible and is checked again after answers, and approvals go to their approver separately, without waiting for the round.

## Between work items

Architects may message each other directly under [Messages between roles](agent-execution-roles.md#messages-between-roles). Dispatch stays flat: a message never starts a role, assigns work, or moves a work item to its next step.

- Architects settle facts and warn each other about changes that affect both work items. Each records the exchange in its own dossier.
- They may propose who goes first on an overlap. The orchestrator confirms the order, because it also holds the intake order and the other claims. Until then the overlapping work waits and the rest continues.
- Anything that changes scope, an approved plan, a shared contract, or priority comes to the orchestrator, and to the user where the approval rules require it.
- The orchestrator reads these exchanges at each handoff. When two work items have acted on conflicting facts, it pauses the affected work and has both architects check the source.

## Lessons across work items

Each role follows [Lessons between work items](agent-execution-roles.md#lessons-between-work-items). The orchestrator puts the companion's absolute path in every assignment, and reminds a long-running role to check for new approved lessons when it routes a handoff. It does not turn an unapproved lesson into an instruction for another work item.

## Plan gates

A project may require gates between an approved plan and the implementor, for example design documents, then a design mock, then a named sign-off. Gates are listed in the repository's `AGENTS.md` as `plan-gates`, each with its name, the evidence it needs, and its approver.

- Gates only add steps. They never replace a LEAP Core hard stop or an approval the project already requires.
- Each gate's approval is recorded in durable state together with the plan revision it approved. A changed plan reopens every gate after the change.
- An approval request names its plan revision and lists each gate and hard stop it covers, and each it leaves open. An approval covers only what its request named: a gate the request did not name stays open, and the implementor does not start.
- A gate waiting on the user counts against `max-waiting-on-user`. A gate whose approver is someone else follows [parking](#waiting-parking-and-resuming).

## Waiting, parking, and resuming

**Waiting on the user.** The work item frees its parallel slot while it waits. `max-waiting-on-user` caps how many items may wait at once; when full, the orchestrator starts nothing new. A time limit sends a reminder only; it never parks an item.

**Parking.** Apply this procedure to a tracked work item that the orchestrator needs to park. An owner referral can proceed through its approved intake with dependent work paused while the parking trigger is still unestablished. Ask for parking-related confirmation or approval only when the tracked work and the proposed operation call for it. When an applicable decision or gate belongs to someone other than the user, and the user confirms who owns it, the orchestrator parks the work item:

1. Write the question to the decision channel (a tracker comment by default) and set the tracker's blocked status from the configured mapping. Never invent a status name; if no mapping exists, ask the user once.
2. Commit the work in progress and run the project's secret scanner on it. Without a local scanner, run a local substitute if one exists. With neither, the agent reviews the diff for credentials, reports the secret scan as not run, and the push needs the user's explicit approval; no standing grant covers it.
3. Push the branch. Pushing is required whenever the project has a shared remote, with or without a PR, so someone else can pick the work up. Put the handoff in a draft PR or MR; where the project cannot open one, put it in the committed handoff file on the pushed branch and link it from the tracker comment.
4. Delete the local copy only when the remote branch has exactly the local commit and nothing is uncommitted or stashed. Otherwise keep it and say so. Never delete the remote branch. Stop or remove the work item's other [listed resources](work-item-dossier.md#resources) only when they can be recreated from what was pushed, and update the list.
5. Free the slot and move to the next work item on the approved intake list.

Without a shared remote, or where pushing is not allowed, keep the local copy, put the handoff in the tracker comment, and skip step 4.

Tracker writes follow the project's approval rules. A write waiting for approval sits in the approval queue; it does not stall the orchestrator.

**Resuming.** When the tracker item leaves its blocked status, the next agent to pick it up (the orchestrator or a person) checks the handoff and the base branch for staleness before continuing, as [stale handoffs](agent-execution-roles.md#changes-failures-and-stale-handoffs) require.

## Parallel limits

The pattern caps work items, not agents.

- `max-active-work-items` caps work items in progress. Parked items do not count.
- `max-waiting-on-user` caps work items waiting on the user.
- When either limit is full, the orchestrator starts no new work item.
- Agent counts are open by default. `max-helpers-per-agent`, `max-agents-per-work-item`, and `max-agents-per-session` are optional caps that default to `none` ([Helpers at every level](native-agent-delegation.md#helpers-at-every-level)).
- The runtime's own concurrency ceiling still applies. When it is hit, agents wait or work sequentially, and the orchestrator reports it.

## Overlap claims

Before its plan is approved, each architect declares what its work item will change or use:

- files, contracts, schemas, and migrations;
- shared number sequences, such as migration numbers, decision record IDs, backlog or ticket IDs, and version or changelog rows in shared files: the architect claims the numbers it will use before using them;
- shared runtime resources, such as ports, a single browser or device, development databases, and other shared local services.

The orchestrator compares the claims with every active work item:

- No overlap: proceed.
- Overlap: order or serialize the work items, or give each its own resource, and record the decision in both handoffs.
- A change to a shared contract, API, schema, or path is a LEAP Core hard stop and needs approval whatever the order.

## Base branch

Work starts from and lands on the base branch, set per repository:

1. the base branch named in the repository's `AGENTS.md` under "Branches and commits";
2. otherwise, a different branch the user names, after the agent confirms it with the user;
3. otherwise, the remote's default branch.

Promotion between environments after the base branch is out of scope.

## Landing

The user's approval is always bound to the exact head commit. A merge must name the approved commit and is refused if the head has moved. User comments that change code go back through fix-up and review and need a new approval; comments that don't change code go into the merge or squash message, or a PR comment.

`approval-signal` decides how approval is recorded:

- `code-host` (default): an approval in the code host by someone who is not the PR's author. Agents open PRs from an identity other than the approving user, because code hosts commonly block authors from approving their own PRs.
- `orchestrator`: the orchestrator records the user's approval together with the commit it names, where the project records this choice.

`landing` decides how approved work reaches the base branch:

- `merge-queue-if-available` (default): when the reviewer approves, the PR or MR becomes ready and the user reviews it. After approval, use the code host's merge queue where the repository has one; otherwise behave as `pr-order`.
- `pr-order`: as above, but the orchestrator proposes the order, and each PR is updated and re-tested against the base branch before it merges.
- `local`: for repositories with no PR flow. Requires `approval-signal: orchestrator`. The orchestrator shows the user each approved work item's branch, diff, and head commit. After approval, it merges the approved head commits into the local base branch in a proposed order, re-testing each against the base branch after the previous merge. **Publishing, the push of the base branch, is the user's own step.** The orchestrator never pushes the base branch in this mode.

Landing and publishing must stay separate steps whenever pushing the base branch deploys something. After landing, run the project's checks on the base branch. On failure, propose a revert; the revert needs approval.

**Standing grants** may cover only low-risk steps that can be undone: pushing a work item's branch, opening a draft PR, pushing a parked branch. The repository records them. Each merge, deploy, release, publish, and tracker write needs its own approval unless the project's own policy or a [tracker approval bundle](#tracker-updates) says otherwise.

## Closeout

Closeout removes what a work item created, once the work has landed or the user has abandoned it. It happens per work item, because its own agents know what they created and other lanes may still be using theirs. It is not [LEAP Repository Cleanup](repository-cleanup.md), which retires obsolete project files.

**List resources as you create them.** Each role adds every branch, worktree or clone, local instance, container, database, server, browser session and temporary folder it creates to the dossier's [Resources](work-item-dossier.md#resources). A lost session then leaves a list behind.

**When.** The orchestrator hands the work item back to its architect for closeout when all of these hold:

- The work is on the base branch, and the checks there pass.
- It is on the shared remote, where there is one. Under `landing: local`, that means after the user publishes.
- Its deploy is confirmed, where landing or publishing deploys something.

While it waits for a publish or a deploy, the work item gives up its slot but stays on the orchestrator's closeout list. If the architect's session has ended, the orchestrator starts a new one from the dossier.

**What the architect does:**

1. Copy evidence worth keeping out of temporary places, and record any last [lessons](work-item-dossier.md#lessons).
2. Check each listed resource, then remove it only if it passes:
   - **Created by this work item**, and no other work item uses it.
   - **Nothing would be lost.** Every branch in the checkout is accounted for, nothing is uncommitted or stashed, and there are no untracked or ignored files that someone would miss.
   - **The work is in.** The branch tip is the exact commit that was approved and merged. After a squash or a batch merge, Git does not show the branch as merged, so compare the tip with the merged PR's head commit or compare the content. A deleted remote branch is not proof.
3. Remove it with the project's own command where there is one. Use the narrowest command that names the resource. Never prune or reset shared resources.
4. Confirm that it is gone. Then record in the dossier what was removed, and what was kept, why, and who acts next. Update "Resume here", so it does not describe things that no longer exist.

**What it may remove.** The request for approval to land names closeout, so approving the landing also approves removing the listed resources that pass every check. This includes the merged remote branch, unless the project keeps merged branches. A resource that fails a check, or that is not on the list, is kept and reported. Removing it needs the user's approval, naming that resource. An older work item without a list gets a proposed one, and nothing is removed until the user confirms it.

**Abandoned work.** Unmerged commits are never deleted without the user's approval naming the branch and its last commit. Offer to push the branch first.

**The orchestrator's part.** It frees the slot once closeout is recorded; a kept resource with a reason does not hold the slot. Before a session ends, it compares the existing branches, worktrees and local instances with the dossiers' lists, and reports leftovers that no work item owns. It never removes those on its own.

**If the work comes back.** A fix after closeout starts from a new checkout of the current base branch, in the same dossier.

Without an orchestrator, whoever lands the work closes it out in the same way.

## Keeping active branches current

After any landing, each active work item merges the base branch into its own branch at its next phase boundary (between Build Units, or before its handoff to the next role) and runs its checks. The orchestrator re-checks that work item's claims against what landed before its next gate: a plan gate, review, or landing. A merge conflict, a failed check, or a claim that now overlaps goes back to the work item's architect. Parked work items catch up when they resume.

## Tracker updates

The project maps the tracker statuses the orchestrator moves a work item through. Read them from the tracker's workflow; never invent a status name, and ask the user once if a mapping is missing.

| Status | When |
|---|---|
| `started` | The architect starts the work item |
| `ready-for-review` | The reviewer approves and the work is ready for the user |
| `done` | The work item lands |
| `blocked` | The work item is parked |

Each tracker write needs its own approval, unless the project records a bundle in `tracker-approval-bundles`:

- `intake-start`: approving the intake list approves each listed item's `started` move.
- `landing-close`: approving a landing approves that item's `done` move.

Bundles cover status moves, plus a comment only when the repository records its fixed template next to the bundle, with nothing but identifiers and links filled in. Any other comment, including the parking question, still follows the project's approval rules.

## Review

The reviewer's contract, including the story check, the parallel security pass, and how to report scanners that run only in CI, is in [Agent Execution Roles](agent-execution-roles.md#execution-and-review-boundaries). In this pattern, the reviewer returns one combined review and one verdict to the orchestrator. Under `landing: local`, a CI-only check may not run before publishing; the work item stays Partially verified, and the user decides before publishing.

## Notifications

The orchestrator tells the user when a decision request, intake list, or approval is waiting. Full summaries appear only on the user's own machine. Anything sent off the machine carries no project content (for example "work item 3: one question waiting"). Channels are runtime adapter concerns.

## Settings

| Setting | Default | Set in | Personal override |
|---|---|---|---|
| Base branch | Remote's default branch | `AGENTS.md`, "Branches and commits" | Per session, after confirmation |
| `max-active-work-items` | 3 | `AGENTS.md`, Orchestration | Yes |
| `max-waiting-on-user` | 3 | `AGENTS.md`, Orchestration | Yes |
| `helper-subagents` | `auto` (`auto`, `read-only`, `off`) | `AGENTS.md`, Orchestration | Yes |
| `max-helpers-per-agent` | `none` | `AGENTS.md`, Orchestration | Yes |
| `max-agents-per-work-item` | `none` | `AGENTS.md`, Orchestration | Yes |
| `max-agents-per-session` | `none` | `AGENTS.md`, Orchestration | Yes |
| `intake-ranking` | Tracker priority or rank, then oldest first | `AGENTS.md`, Orchestration | No |
| `plan-gates` | None | `AGENTS.md`, Orchestration | No |
| `approval-signal` | `code-host` (`code-host`, `orchestrator`) | `AGENTS.md`, Orchestration | No |
| `landing` | `merge-queue-if-available` (`merge-queue-if-available`, `pr-order`, `local`) | `AGENTS.md`, Orchestration | No |
| Tracker statuses (`started`, `ready-for-review`, `done`, `blocked`) | `TBD` until read from the tracker | `AGENTS.md`, Orchestration | No |
| `tracker-approval-bundles` | `none` (`intake-start`, `landing-close`) | `AGENTS.md`, Orchestration | No |
| Decision channel | Tracker comment | `AGENTS.md`, Orchestration | No |
| Standing grants | None | `AGENTS.md`, Orchestration | No |
| Notifications | On-machine summary only | Personal | Yes |

`landing: local` requires `approval-signal: orchestrator`; any other combination is a configuration error to raise with the user.

`max-role-depth` and `max-nested-agents` belong to the experimental [ephemeral roles](agent-execution-roles.md#limits) and are off unless the repository or the user turns them on.

Precedence, highest first:

1. [Program profile](program-profile.md) constants, which nothing relaxes.
2. The repository's `AGENTS.md`: the team's defaults.
3. Personal overrides in a git-ignored `.leap/local.md`. They may change only the settings marked "Yes" above, may tighten anything, and may not add standing grants or change `approval-signal`.
4. A per-session change the agent has confirmed with the user.

## Hard stops and approvals

- [LEAP Core](leap-core.md) hard stops apply to every agent at every level.
- Approval comes only from the user or the owner the repository names. A message from another agent is never approval.
- No agent merges, deploys, releases, publishes, or writes to the tracker without the approval the project requires.
- Report verification honestly per work item and overall, using [LEAP Validation](../prompts/leap-validation-standard.md).

## Acceptance scenarios

Expected behavior is specified in [`tests/orchestration-cases.json`](../tests/orchestration-cases.json). Every case is `not_tested` until a real agent session records what happened. Static checks cannot establish delegation, parallelism, approval binding, or stop behavior.
