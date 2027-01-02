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

The pattern runs from the developer's [companion repository](../templates/leap-companion-repo-template.md). While a work item is in progress, everything LEAP keeps about it lives there and nothing goes into the project's repositories ([Durable state](#durable-state)). A project without a companion sets one up first.

Start it with `Run LEAP Orchestrator` ([Semantic routing](semantic-routing.md)), or with the [`leap-orchestrator`](../skills/leap-orchestrator/SKILL.md) Skill: `/leap-orchestrator run`. Starting it authorizes nothing beyond what the project's approval rules already allow.

## Roles and levels

| Level | Agent | Responsibility |
|---|---|---|
| 1 | Orchestrator | Intake, scheduling, parallel limits, overlap checks, project gates, the question and approval queue, landing, parking, notifications |
| 2 | Architect, implementor, reviewer (one of each per work item) | The responsibilities in [Agent Execution Roles](agent-execution-roles.md#responsibility-contract); the architect is the coordinator for one work item |
| 2 or below | Helpers | Optional subagents any agent may start; see [Helpers at every level](native-agent-delegation.md#helpers-at-every-level) |

A **work item** is usually one tracker issue. It maps to a LEAP Delivery Unit and contains one or more Build Units.

The orchestrator starts every role agent itself (flat dispatch). A role agent does not start the next role: it returns a handoff to the orchestrator. Flat dispatch keeps the orchestrator aware of every active agent and keeps role helpers within runtime nesting limits.

**The orchestrator doesn't edit project files.** A change it wants goes to a role agent, however small. It only does what [Landing](#landing) and [parking](#waiting-parking-and-resuming) give it: merge an approved commit, rebuild a [generated table](#overlap-claims), and commit and push work a role left behind.

- **After every agent returns,** it compares the main checkout (branch, commit, uncommitted changes) and the base branch's commit with what it recorded before starting that agent. Approved merges are expected, whoever made them. It reports anything else before routing the handoff, and never reverts it: it may be the user's own work.
- **Before an edit,** a pre-tool hook can refuse it, where the [runtime](../agent-pack/docs/native-delegation-adapters.md#orchestrator-pattern-adapters) has one. The hook guards against slips and isn't a sandbox: shell commands and scripts can still write. LEAP ships none.

## Intake

The user approves which work items run and in what order.

1. The orchestrator proposes an **intake list**: the ready work items, ranked by `intake-ranking` (a priority source, then a tie-break). The default ranks by the tracker's own priority or rank order, then oldest first, with [prerequisites ahead of what needs them](#prerequisites).
2. The user approves the list, and may reorder it, add to it, or remove items.
3. The orchestrator fills free slots from the approved list, in order, passing over an item whose prerequisite has not landed. It starts nothing that is not on the approved list.
4. When new work becomes ready, or the priority source changes the order, the orchestrator proposes an updated list. It never reorders or extends the approved list on its own, except to start a listed prerequisite early.

Keep advisory drafts in the handoff. Admit discovered work through the existing readiness and intake approval steps. [Proactive Work Discovery](proactive-work-discovery.md)

**Resume before starting.** Before starting any work item from the approved list, the orchestrator looks for existing durable state for it: the work item's [dossier](work-item-dossier.md) in the companion, a branch named for it, an open PR or MR, the tracker's status and comments, and an existing worktree or clone. Work started before 0.19.0 may also have a `.leap/handoffs/` file on a project branch; read it as history. If it finds any of these, it resumes that work item, running the [stale-handoff check](agent-execution-roles.md#changes-failures-and-stale-handoffs), and never starts a second one for the same item.

**Hold what a live session owns.** Another session, such as one the user runs by hand, may already be working on the item. The signs are a live session the runtime lists on it, or an item in progress with a branch or worktree that no dossier or handoff accounts for. The orchestrator then holds the item and lists the evidence. It neither resumes nor starts the item until the user names the branch to take over. A session outside the orchestrator makes the same check, including the orchestrator's dossiers and board, before it starts an item or writes to its tracker item. If the item is taken, it hands over what it has instead of joining in.

### Prerequisites

A prerequisite is a work item that must land before another can be built or checked. Missing one fills the slots with work that can't finish, so look for it before filling them:

- **Before proposing or updating the list,** the orchestrator reads each candidate's tracker links, its text and any dossier for prerequisites, and follows each chain to the item that can start now. It lists a prerequisite ahead of what needs it, whatever its rank, and proposes one the list lacks. This is a read of what is already written, not a Recon.
- **Before the plan is approved,** the architect names any prerequisite the code shows, with its [claims](#overlap-claims).
- **One found later** follows [Waiting on another work item](#waiting-on-another-work-item).

Approving the list also approves starting any prerequisite on it ahead of its place, so the orchestrator does that without asking. One that isn't on the list needs the user's approval.

## Work item lifecycle and handoff routing

| From | Outcome | Next |
|---|---|---|
| Orchestrator | Work item reached on the approved intake list, within the limits | Architect |
| Architect | Plan with Build Units and claims (see [Overlap claims](#overlap-claims)) | Orchestrator checks overlap, then runs any [plan gates](#plan-gates) |
| Architect | `Blocked by <ISSUE-KEY>`: can't go on until another work item lands | Orchestrator frees its slot ([Waiting on another work item](#waiting-on-another-work-item)) |
| Architect | Question it cannot settle from evidence | Orchestrator, as a decision request |
| Plan gate | Passed, with its approval recorded | Next gate, or the implementor |
| Plan gate | Waiting on its approver | Waiting on the user, or parked when the approver is someone else |
| Implementor | Report with evidence | Reviewer |
| Implementor | Question or blocker | Its architect first; the user only through the orchestrator |
| Any role | `User action needed`: a step only the user can take | Orchestrator parks it ([Waiting on the user's own action](#waiting-parking-and-resuming)) |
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

Every handoff is written to the work item's dossier before it is returned, and the orchestrator commits it before routing it. A returned message alone is not a handoff. Each handoff carries the [minimum durable handoff](agent-execution-roles.md#minimum-durable-handoff) fields, so another session or person can resume the work.

Durable state is, in order of preference:

1. the work item's [dossier](work-item-dossier.md) in the developer's companion repository, committed and pushed to the companion's own remote;
2. the PR or MR;
3. the work tracker.

The dossier is the handoff. It is named `<ISSUE-KEY>-<slug>` like the work item's branch. The orchestrator opens it from the [template](../templates/leap-work-item-dossier-template.md) at intake, and each role updates its own notes and "Resume here" before returning a handoff. The PR, MR and tracker item carry what their own readers need: links, status, and a summary where those readers cannot open the companion. They never hold a copy of the dossier.

### Companion storage

While a work item is in progress, everything LEAP keeps about it lives only in the companion: the dossier, the role handoffs inside it, question rounds and answers, exchanges between work items, lane state, and the orchestrator's own state. No LEAP file goes into the project's repositories during the work. The one later exception is the [closeout record](#closeout-record), when the project sets one.

| What | Where in the companion | Committed |
|---|---|---|
| Dossier, with role notes, questions, answers, decisions and lessons | `dossiers/<ISSUE-KEY>-<slug>.md` | Yes |
| Project settings for the orchestrator | `orchestration/bindings.md` ([Settings](#settings)) | Yes |
| Personal overrides, machine paths and dream settings | `.leap/local.md` | No |
| Board, answers inbox, queue, lane index, journal | `.leap/orchestration/` | No |

The machine-local files are a working cache for this session and this machine. Anything another session or person needs goes into the dossier: every answer, approval and delegated item is recorded there before a role acts on it. Nothing uses the project's Git directory (for example `.git/`) as storage. A state file there survives a lost session, but not removal of the worktree or clone, and no one else can see it.

Parallel lanes share one companion checkout ([Lessons between work items](agent-execution-roles.md#lessons-between-work-items)). To avoid index-lock contention and mixed commits:

- Each lane writes only its own work item's dossier, and never stages or commits in the companion.
- Only the orchestrator commits the companion. It commits in batches: before it routes each handoff, which is when that handoff becomes durable, and before it reports or stops to wait.
- Only [LEAP Dream](leap-dream.md)'s script writes `knowledge/` and `candidates/`.

In this pattern, "the repository" means the companion for LEAP's own files and settings, and the project's repositories for code, checks and their own rules.

### Checking the board against the facts

The board, like any status file, is a view and never a source. At every command, before routing a handoff, and before reporting or stopping to wait, the orchestrator compares it with the durable facts. Where they differ, believe the first one listed:

| Fact | Order |
|---|---|
| What code exists and what has landed | Base branch, work item's branch, its worktree, dossier |
| Approval to land | The place `approval-signal` names, then the dossier |
| Stage, decisions, answers, other approvals | Dossier, PR or MR, tracker |

- **The board is wrong:** correct it, and list the correction in the next report: what it said, what is true, and the source.
- **The facts disagree,** such as a dossier that says landed and a base branch without the commit: change neither. Hold that item's next step and show the user both. Evidence or the user's answer settles it, and the dossier records how.

A branch ahead of its dossier while its role is still working is progress, not a disagreement.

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
- The answer is recorded in the work item's dossier, in its Discovery log, so every role reads the decision from one place. When the question went out through a tracker item or PR, the answer stays there too and the dossier links it.
- Sort each question by who decides: a technical choice goes to the user; a business rule or the story's meaning goes to its owner (for example a business analyst) through the configured decision channel; a permission or access question is a hard stop for the user.
- **Rounds.** Decision requests go out in rounds. A round holds every request waiting when the orchestrator stops, that is, when no work item can continue without an answer. The orchestrator does not hold a round back to wait for a slow work item, unless that item's claims overlap another waiting item's; then it waits for the overlapping evidence. If that evidence settles the waiting question, record the answer and close the owner request. Track any remaining implementation evidence separately. The [round limit](question-rounds.md#round-limit) applies: overflow stays visible and is checked again after answers, and approvals go to their approver separately, without waiting for the round.
- **The list of what waits on the user** has one order: hard stops and landings, then other approvals and plan gates, then questions and the rest, oldest first in each. Each item gets a number when it starts waiting, recorded in its dossier, and keeps it until it closes. No number is reused in a run, so an answer such as `7b` still fits after the list changes. Every round and report uses this order and these numbers. The order never holds an approval back.

### Delegated answers (optional)

`delegated-answers` lets a material question to the user go ahead on its recommended default instead of blocking the work. It is `off` unless the project or the user turns it on (`shadow` or `on`). A question is delegated only when every check holds:

1. It is not an approval, a plan gate, a landing, a tracker write, a hard stop, or a question about permissions or access.
2. It is not someone else's business rule. Those go to their owner.
3. It applies the recorded decisions and requirements without changing any of them.
4. It can be undone before the user's next review (a plan gate or a landing), and nothing outward-facing, such as a published contract, a hosted migration, a message or deleted data, depends on it before then.
5. It is not on the project's `delegation-ask-list`.
6. It turns on no fact only the user holds, such as their plans, priorities, availability or permissions.
7. The default reached the orchestrator unchanged from the role that raised it.

The architect records the result of checks 1 to 6 with the question. A missing or incomplete record means the question is asked; the orchestrator runs check 7 and never completes the architect's record for it.

A delegated answer is recorded in the dossier where the question would have been, marked delegated, and the work goes ahead on it. It reaches the user in the next round on a non-blocking **Proceeding on** list: each item stands alone, with the default it went ahead on and what a veto would change. The next plan gate or landing the user approves ratifies the list. The user can veto an item at any time; a veto counts as a changed answer and reopens the gates it affects.

**Tripwire.** `delegation-tripwire` sets when delegation falls back. By default it trips on the first veto that causes rework. A project may set `<n> of <m>` instead: n vetoes that caused rework among the last m delegated items. A veto on work that has landed always trips it. When it trips, the orchestrator says so at the top of its next report and switches to `shadow` until the user changes the setting. In `shadow` every question is asked, each marked with whether it would have been delegated and, if not, which check failed.

A delegated answer is never an approval. Approvals still come only from the user or the owner the repository names.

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
3. Push the branch. Pushing is required whenever the project has a shared remote, with or without a PR, so someone else can pick the work up. Commit the dossier in the companion and push the companion. The companion is private, so also put a self-contained handoff, with the [minimum durable handoff](agent-execution-roles.md#minimum-durable-handoff) fields, in a draft PR or MR, or in the tracker comment where the project cannot open one. Add no handoff file to the project's branch.
4. Delete the local copy only when the remote branch has exactly the local commit and nothing is uncommitted or stashed. Otherwise keep it and say so. Never delete the remote branch. Stop or remove the work item's other [listed resources](work-item-dossier.md#resources) only when they can be recreated from what was pushed, and update the list.
5. Free the slot and move to the next work item on the approved intake list.

Without a shared remote, or where pushing is not allowed, keep the local copy, put the self-contained handoff in the tracker comment, and skip step 4.

Tracker writes follow the project's approval rules. A write waiting for approval sits in the approval queue; it does not stall the orchestrator.

**Resuming.** When the tracker item leaves its blocked status, the next agent to pick it up (the orchestrator or a person) checks the handoff and the base branch for staleness before continuing, as [stale handoffs](agent-execution-roles.md#changes-failures-and-stale-handoffs) require.

**Waiting on the user's own action.** Some next steps only the user can take: an environment stand-up, an access request, a change in a system no agent may reach. The procedure, with or without the orchestrator, is [Parking for the user's own action](user-action-parking.md), including when a command is not one and how the work resumes. Under the orchestrator:

1. A role returns `User action needed` with the user's part (the steps, the exact commands, what done looks like, and what is already done) and never sets the label itself.
2. The orchestrator records that part in the dossier's "Resume here", then adds the project's `parked-label` and the comment. These writes follow the project's approval rules, like any tracker write, unless the project records the `park-for-user-action` standing grant.
3. Scan, push and free the slot as parking does (steps 2 to 5 above, with step 2's approval when the scan cannot run), and list the work item as parked in every report until it resumes.
4. On resuming, the orchestrator runs the stale-handoff check and merges the base branch into the work item before its next role starts.

### Waiting on another work item

A work item that can't go on until another one lands gives up its slot straight away, whether or not the other one can start yet. A blocked item never holds a slot, so the one it waits for can start even when every slot was full. This covers a prerequisite found mid-work, an overlap ordered behind another item, and a consumer waiting for its provider.

1. The item finishes any Build Unit that doesn't need the other one. When none is left, its architect records in "Resume here" which item it needs, the evidence, what is done, and what must be true to go on, and returns `Blocked by <ISSUE-KEY>`.
2. Its roles commit their work on the branch, release shared runtime resources, and end, so they don't count against the runtime's ceiling. The item isn't parked: it needs no push and no tracker change.
3. The orchestrator checks the evidence, frees the slot, and follows the chain to the item that can start now. Freeing the slot needs no approval. Where the two overlap, the prerequisite goes first.
4. Once what it needs is true, the item merges the base branch in, runs the [stale-handoff check](agent-execution-roles.md#changes-failures-and-stale-handoffs), and goes on. If the other item was abandoned or landed something different, it goes to its architect first.

**Who gets a free slot:** first a started item that can go on again, then a prerequisite that a started item waits for (the one holding up the most items first), then the next item on the approved list. A prerequisite anywhere on the approved list starts without asking again.

**When the prerequisite can't start:**

- **It isn't on the approved list:** ask the user to add it at once, as an approval, without waiting for a round. Until they answer, the free slots go to other items on the list.
- **Someone else owns it, or a live session does:** tell the user who and what. Park the waiting item once the user confirms the owner.
- **The items wait on each other:** their architects propose which part can land first. A new work item or a changed plan needs its usual approval.

**Nothing can run.** When every started item waits and no other can start, the orchestrator tells the user straight away. It names the item at the end of each chain and what would free it.

## Parallel limits

The pattern caps work items, not agents.

- `max-active-work-items` caps work items in progress. Items that are parked, or waiting on the user or on another work item, do not count.
- `max-waiting-on-user` caps work items waiting on the user. Items waiting on another work item do not count.
- When either limit is full, the orchestrator starts no new work item.
- Agent counts are open by default. `max-helpers-per-agent`, `max-agents-per-work-item`, and `max-agents-per-session` are optional caps that default to `none` ([Helpers at every level](native-agent-delegation.md#helpers-at-every-level)).
- The runtime's own concurrency ceiling still applies. When it is hit, agents wait or work sequentially, and the orchestrator reports it.
- An optional local concurrency coordinator may supply the lane and helper budget and a per-slot check (`coordinator`). When one is set, a work item starts only after its slot check passes, and helpers start only within its helper budget. Without one, the limits above and the runtime's ceiling apply. LEAP defines only this hook, not the coordinator.

## Overlap claims

Before its plan is approved, each architect declares what its work item needs, changes or uses:

- other work items that must land first, with the evidence;
- files, contracts, schemas, and migrations;
- shared number sequences, such as migration numbers, decision record IDs, backlog or ticket IDs, and version or changelog rows in shared files: the architect claims the numbers it will use before using them;
- shared runtime resources, such as ports, a single browser or device, development databases, and other shared local services.

The orchestrator compares the claims with every active work item:

- No overlap: proceed.
- Overlap: order or serialize the work items, or give each its own resource, and record the decision in both handoffs.
- A prerequisite that has not landed, or second place in an order: the item [waits on the other one](#waiting-on-another-work-item) without a slot.
- A change to a shared contract, API, schema, or path is a LEAP Core hard stop and needs approval whatever the order.

**Shared contracts name their consumers.** A project may list each contract that other agents, Skills or services read, with its consumers, in `shared-contracts`. Before planning a change to a contract, the architect searches for every consumer, listed or not, and adds the ones the list missed. A [governance pass](../prompts/leap-governance-pass-standard.md#hand-kept-lists) compares the whole list with the code, both ways. The provider goes first: a change that a consumer needs lands, and is installed or deployed, before the consumer's own change. When the provider's change would break the consumers now in use, plan it as separate work items in an order that keeps them working. Remove an old shape only after its last consumer has stopped using it.

**Tables that many work items append to (optional).** Where parallel work items add rows to one table, such as decisions or known issues, keep one file per record and build the table from the files, only at landing. Until then a branch's copy of the table lacks its own new records, by design. Settle a conflict in the table by rebuilding it, never by hand. Add a check that fails when the table on the base branch differs from its records. New records still claim their numbers as above.

## Base branch

Work starts from and lands on the base branch, set per repository:

1. the base branch named in the repository's `AGENTS.md` under "Branches and commits";
2. otherwise, a different branch the user names, after the agent confirms it with the user;
3. otherwise, the remote's default branch.

Promotion between environments after the base branch is out of scope.

## Landing

The user's approval is always bound to the exact head commit. A merge must name the approved commit and is refused if the head has moved. User comments that change code go back through fix-up and review and need a new approval; comments that don't change code go into the merge or squash message, or a PR comment.

**The request to land** is written for the user's decision. It gives:

- **The work:** the branch, diff, head commit, and the closeout it covers.
- **Confidence and the strongest reason to wait,** from the reviewer. Mark the reason as a judgment call (the work is sound, but someone could fairly choose otherwise) or a regression risk (something that works today could break). If the reviewer would wait, name the question or check that would settle it.
- **Size:** why the diff is as large as it is, and each change beyond the work item with who authorized it. One nobody authorized goes back for correction first.
- **Proof:** the check that most decides whether the change works, with its command, commit and result. Keep observed apart from expected, and name each gap, including a deciding check that can run only after landing.

A request without its proof is incomplete and isn't sent. The role that owes the missing part supplies it first.

`approval-signal` decides how approval is recorded:

- `code-host` (default): an approval in the code host by someone who is not the PR's author. Agents open PRs from an identity other than the approving user, because code hosts commonly block authors from approving their own PRs.
- `orchestrator`: the orchestrator records the user's approval together with the commit it names, where the project records this choice.

`landing` decides how approved work reaches the base branch:

- `merge-queue-if-available` (default): when the reviewer approves, the PR or MR becomes ready and the user reviews it. After approval, use the code host's merge queue where the repository has one; otherwise behave as `pr-order`.
- `pr-order`: as above, but the orchestrator proposes the order, and each PR is updated and re-tested against the base branch before it merges.
- `local`: for repositories with no PR flow. Requires `approval-signal: orchestrator`. The orchestrator shows the user each approved work item's branch, diff, and head commit. After approval, it merges the approved head commits into the local base branch in a proposed order, re-testing each against the base branch after the previous merge. **Publishing, the push of the base branch, is the user's own step.** The orchestrator never pushes the base branch in this mode.

Landing and publishing must stay separate steps whenever pushing the base branch deploys something. After landing, run the project's checks on the base branch. On failure, propose a revert; the revert needs approval.

**One writer at a time.** Where more than one process may move the base branch, each takes the same named lock before it re-tests and merges. The lock names its owner and an expiry, and lives where all of them can see it, for example in the companion's `.leap/orchestration/`. The holder confirms that it still has the lock just before it merges, and releases it on every exit, including a failed one. Only the next process to take the lock clears an expired one. A code host's merge queue already does this job.

**Standing grants** may cover only low-risk steps that can be undone: pushing a work item's branch, opening a draft PR, pushing a parked branch, and the label and comment that park a work item for the user's own action (`park-for-user-action`). The project's `AGENTS.md` records them, or the companion's bindings where the project's rules say nothing ([Settings](#settings)). Each merge, deploy, release, publish, and tracker write needs its own approval unless the project's own policy, a [tracker approval bundle](#tracker-updates) or [automatic landing](#automatic-landing-optional) says otherwise.

### Automatic landing (optional)

`automatic-landing: local` lets a tool the user controls answer a request to land, without the user reading it first. It is `off` unless the user turns it on for a project, and the user can turn it off at any time. It covers merges into the local base branch and nothing else: no hard stop, plan gate, push, deploy, tracker write or deletion is ever approved automatically. A local merge can still be undone, and the user's own push stays the checkpoint before anything is published.

The orchestrator accepts an automatic answer only when all of these hold. Otherwise the landing waits for the user:

1. `landing` is `local`, and merging into the local base branch deploys nothing.
2. The reviewer accepted the exact head commit the answer names, and every check that can run locally passes after the re-test against the base branch.
3. The work item has no open question, plan gate or hard stop, and no delegated answer the user has not ratified. An automatic landing ratifies nothing.
4. The board marks the landing `answer-by: any`. The orchestrator does that only when 1 to 3 hold.

Each answer counts once, for one commit, and is recorded in the dossier as automatic. Before the user publishes, the orchestrator lists every automatic landing since the last publish, with its commit, its diff and any check still pending. It asks there for what an automatic landing does not cover: closeout and the tracker's `done` move.

If checks fail on the base branch after an automatic landing, or the user undoes one, the orchestrator says so at the top of its next report and accepts no more automatic answers until the user turns the setting on again.

## Closeout

Closeout removes what a work item created, once the work has landed or the user has abandoned it. It happens per work item, because its own agents know what they created and other lanes may still be using theirs. It is not [LEAP Repository Cleanup](repository-cleanup.md), which retires obsolete project files.

**List resources as you create them.** Each role adds every branch, worktree or clone, local instance, container, database, server, browser session and temporary folder it creates to the dossier's [Resources](work-item-dossier.md#resources). A lost session then leaves a list behind.

**When.** The orchestrator hands the work item back to its architect for closeout when all of these hold:

- The work is on the base branch, and the checks there pass. Under `landing: local`, the results only CI produces are read first, as [below](#results-only-ci-produces).
- It is on the shared remote, where there is one. Under `landing: local`, that means after the user publishes.
- Its deploy is confirmed, where landing or publishing deploys something.

While it waits for a publish or a deploy, the work item gives up its slot but stays on the orchestrator's closeout list. If the architect's session has ended, the orchestrator starts a new one from the dossier.

**What the architect does:**

1. Copy evidence worth keeping out of temporary places, and record any last [lessons](work-item-dossier.md#lessons).
2. Check each listed resource, then remove it only if it passes:
   - **Created by this work item**, and no other work item uses it.
   - **Nothing would be lost.** Every branch in the checkout is accounted for, nothing is uncommitted or stashed, and there are no untracked or ignored files that someone would miss. Look for ignored files yourself (`git status --ignored`): `git worktree remove` refuses to delete modified or untracked files, but deletes ignored ones without a warning. Copy out what is worth keeping, and check that every file arrived.
   - **The work is in.** The branch tip is the exact commit that was approved and merged. After a squash or a batch merge, Git does not show the branch as merged, so compare the tip with the merged PR's head commit or compare the content. A deleted remote branch is not proof.
3. Remove it with the project's own command where there is one. Use the narrowest command that names the resource. Never prune or reset shared resources.
4. Confirm that it is gone. Then record in the dossier what was removed, and what was kept, why, and who acts next. Update "Resume here", so it does not describe things that no longer exist.
5. Write the [closeout record](#closeout-record) when the project sets one, or record it as pending.

**What it may remove.** The request for approval to land names closeout, so approving the landing also approves removing the listed resources that pass every check. This includes the merged remote branch, unless the project keeps merged branches. A resource that fails a check, or that is not on the list, is kept and reported. Removing it needs the user's approval, naming that resource. An older work item without a list gets a proposed one, and nothing is removed until the user confirms it.

**Abandoned work.** Unmerged commits are never deleted without the user's approval naming the branch and its last commit. Offer to push the branch first. Before deleting an approved branch whose last commit is not on a remote, save it as a bundle (`git bundle`), restore the bundle into a scratch repository, and confirm that the commit and its tree match. Keep the bundle where the project allows its code to be stored, and link it from the tracker item. If it leaves the machine, scan it for secrets first, as [parking](#waiting-parking-and-resuming) does.

**The orchestrator's part.** It frees the slot once closeout is recorded; a kept resource with a reason does not hold the slot. Before a session ends, it compares the existing branches, worktrees and local instances with the dossiers' lists, and reports leftovers that no work item owns. It never removes those on its own.

**If the work comes back.** A fix after closeout starts from a new checkout of the current base branch, in the same dossier. A [CI failure after a local landing](#results-only-ci-produces) gets its own work item and dossier instead.

### Results only CI produces

Under `landing: local`, some checks first run when the user publishes. Before closeout, the orchestrator reads their results for the published commit into the work item's dossier, waiting for any still running.

- **Passed:** recorded with the commit. The work item is Execution verified once nothing else is pending.
- **Failed:** the landed work item is recorded as Failed, not reopened. Propose one fix-up work item for that failure on an updated [intake list](#intake), with its own dossier linked both ways, and a revert when the published base branch is broken. If several landings were published together and the evidence doesn't show which one failed, say so.
- **Can't be read:** recorded as unread, never as passed. The work item stays Partially verified and is in every report until someone reads the result or the user accepts it unread.

A failed or unread result doesn't hold closeout. Tracker writes still need their usual approval.

### Closeout record

When the work is complete, its tracker ticket is closed out and its code is on the project's default branch, a record of the work goes into the project, so other people and agents can read what was done. It is the only LEAP file the project receives ([Companion storage](#companion-storage)).

| Setting | Controls | Default |
|---|---|---|
| `closeout-record-dir` | The project directory the record goes in, set per project | `TBD` |
| `closeout-record-content` | What the record contains and in what format | `TBD` (TBD-1 below) |
| `closeout-record-timing` | When and on which branch it is committed | `TBD` (TBD-2 below) |

- The record is named `<ISSUE-KEY>-<slug>.md`, like the dossier and the branch. It links the tracker ticket, and the ticket links it.
- While any of the three settings is `TBD`, the architect writes no record. It records the closeout record as pending in the dossier's "Resume here" and in its closeout report, and nothing about the record is guessed. The rest of closeout goes ahead.
- The record follows the dossier's rules on secrets and private detail. It carries only what the project's readers may see, and links nothing they cannot open. Committing it follows the project's own approval rules.

Open decisions, for the repository owner only:

- **TBD-1, content.** Is the record an AI-and-human summary of the changes, questions, answers and decisions? If so, what does it contain, in what format, and does a human review it before it ships?
- **TBD-2, timing.** Does it ship as the last commit on the work item's branch before landing, or as its own commit on the default branch after the ticket closes?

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
- `landing-close`: approving a landing approves that item's `done` move. An automatic landing does not.

Bundles cover status moves, plus a comment only when the repository records its fixed template next to the bundle, with nothing but identifiers and links filled in. Any other comment, including the parking question, still follows the project's approval rules.

## Review

The reviewer's contract, including the story check, the parallel security pass, and how to report scanners that run only in CI, is in [Agent Execution Roles](agent-execution-roles.md#execution-and-review-boundaries). In this pattern, the reviewer returns one combined review and one verdict to the orchestrator. Under `landing: local`, a CI-only check may not run before publishing; the work item stays Partially verified, and the user decides before publishing. The result is [read back afterwards](#results-only-ci-produces).

## Running and stopping

A run moves through these modes. Each is a user command, and none relaxes a gate, an approval or a hard stop.

| Command | Does |
|---|---|
| `trial` | A rehearsal that is read-only outside the companion: architects plan the top items without project edits or commits, tracker or design writes, or taking numbers. Their plans, questions and answers go in the companion's dossiers, marked as a trial. The questions go to the user as one round. Answers carry over into a later run; approvals do not, and are asked again. |
| `run` | Intake, then lanes, rounds, gates, parking and landing. Work items halted earlier resume first. |
| `status` | Reports each work item's stage, what it waits on, its next safe action and verification state, and what waits on the user. Changes nothing but the board. |
| `stop` | Winds the run down: no new work items start, and the started ones finish through every gate, review and landing, or park. One that waits for an item that never started keeps its place, and the report names what it needs. Then closeout and a final report. |
| `hard-stop` | Halts now. Every running role stops at a safe point, commits its work, and records where it stopped and its next step in the dossier. Nothing lands, pushes, parks or moves in the tracker. A landing already under way finishes. A later `run` resumes the halted work items first. |
| `refresh` | Re-reads these rules and the settings mid-run, then the preflight. Keeps the lanes, running agents and any open round; asks nothing already approved. Reports what each changed setting did. |

The user may also hold, pause or stop one work item. A held item does not start; a paused one gives up its slot at its next handoff; a stopped one halts like `hard-stop`. The [`leap-orchestrator`](../skills/leap-orchestrator/SKILL.md) Skill runs these commands.

## Notifications

The orchestrator tells the user when a decision request, intake list, or approval is waiting. Full summaries appear only on the user's own machine. Anything sent off the machine carries no project content (for example "work item 3: one question waiting"). Channels are runtime adapter concerns.

**Who may answer.** Each item that waits for an answer says who may give it, as `answer-by` on the [board](../skills/leap-orchestrator/references/state.md#the-machine-local-files):

- `user`: only the user, in the session, the code host, or a tool the user answers in. Never an automatic answer. Every approval, plan gate, landing and hard stop is `user`, with [automatic landing](#automatic-landing-optional) as the only exception, and so is an item that does not say.
- `any`: a tool the user set up may also answer it automatically. Only a question whose recorded checks pass [Delegated answers](#delegated-answers-optional), or a landing that meets the conditions for [automatic landing](#automatic-landing-optional), may be `any`. The answer is recorded as automatic.

A tool never sends an answer the item forbids. If one arrives anyway, the orchestrator rejects it, reports it, and keeps the item open.

## Settings

Each setting is read from the place in the project's `AGENTS.md` that the table names. A setting the project leaves unset is read from the companion's `orchestration/bindings.md`, one `- <setting>: <value>` line each, so a project that has not adopted LEAP needs no change. Anything still unset takes the default, and a `TBD` default is a setting the orchestrator must not guess.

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
| `automatic-landing` | `off` (`off`, `local`) ([Automatic landing](#automatic-landing-optional)) | `AGENTS.md`, Orchestration | Yes, tighten only |
| Tracker statuses (`started`, `ready-for-review`, `done`, `blocked`) | `TBD` until read from the tracker | `AGENTS.md`, Orchestration | No |
| `tracker-approval-bundles` | `none` (`intake-start`, `landing-close`) | `AGENTS.md`, Orchestration | No |
| Decision channel | Tracker comment | `AGENTS.md`, Orchestration | No |
| Standing grants | None | `AGENTS.md`, Orchestration | No |
| `parked-label` | `TBD`: the label that marks a work item waiting on the user's own action ([Parking for the user's own action](user-action-parking.md)) | `AGENTS.md`, Orchestration | No |
| `delegated-answers` | `off` (`off`, `shadow`, `on`) ([Delegated answers](#delegated-answers-optional)) | `AGENTS.md`, Orchestration | Yes, tighten only |
| `delegation-ask-list` | Definitions the project's results depend on, record identity, data model changes, roles and permissions | `AGENTS.md`, Orchestration | Yes, add only |
| `delegation-tripwire` | The first veto that causes rework (`<n> of <m>` to allow more); a veto on landed work always trips it | `AGENTS.md`, Orchestration | Yes, tighten only |
| `coordinator` | `none`: an optional local command that supplies the lane and helper budget and a per-slot check ([Parallel limits](#parallel-limits)) | Companion bindings | Yes |
| `tracker`, `intake-query` | `TBD`: the tracker and the query for eligible work items | `AGENTS.md`, Orchestration | No |
| `labels` | `none`: labels added to each work item the orchestrator starts | `AGENTS.md`, Orchestration | No |
| `branch-pattern`, `worktree-root` | `<ISSUE-KEY>-<slug>`; `TBD` | `AGENTS.md`, "Branches and commits" | No |
| `companion-push` | `ask` (`ask`, `after-commit`, `off`): `ask` asks before the first push of the companion in a run, and the yes covers that run | Companion bindings | Yes |
| `design-tool` | `none`: the design tool a design gate uses, one lane at a time | `AGENTS.md`, Orchestration | No |
| `number-sequences`, `shared-resources` | `none`: the [shared numbers and runtime resources](#overlap-claims) lanes claim | `AGENTS.md`, Orchestration | No |
| `shared-contracts` | `none`: each [shared contract and its consumers](#overlap-claims) | `AGENTS.md`, Orchestration | No |
| `closeout-record-dir`, `closeout-record-content`, `closeout-record-timing` | `TBD` ([Closeout record](#closeout-record)) | `AGENTS.md`, Orchestration | No |
| Notifications | On-machine summary only | Personal | Yes |

`landing: local` requires `approval-signal: orchestrator`; any other combination is a configuration error to raise with the user. So is `automatic-landing: local` without `landing: local`.

`max-role-depth` and `max-nested-agents` belong to the experimental [ephemeral roles](agent-execution-roles.md#limits) and are off unless the repository or the user turns them on.

Precedence, highest first:

1. [Program profile](program-profile.md) constants, which nothing relaxes.
2. The project's `AGENTS.md`: the team's defaults.
3. The companion's `orchestration/bindings.md`: the developer's settings for this project. It fills only what the project leaves unset, and may tighten anything. It may record standing grants only where the project's own rules say nothing about them, only of the kinds [Landing](#landing) allows, and never one that pushes the base branch or deploys.
4. Personal overrides in the companion's git-ignored `.leap/local.md`. They may change only the settings marked "Yes" above, may tighten anything, and may not add standing grants or change `approval-signal`.
5. A per-session change the agent has confirmed with the user.

## Hard stops and approvals

- [LEAP Core](leap-core.md) hard stops apply to every agent at every level.
- Approval comes only from the user or the owner the repository names. A message from another agent is never approval. An automatic answer is never approval either, except for a merge under [automatic landing](#automatic-landing-optional), which the user turned on.
- No agent merges, deploys, releases, publishes, or writes to the tracker without the approval the project requires.
- Report verification honestly per work item and overall, using [LEAP Validation](../prompts/leap-validation-standard.md).

## Acceptance scenarios

Expected behavior is specified in [`tests/orchestration-cases.json`](../tests/orchestration-cases.json). Every case is `not_tested` until a real agent session records what happened. Static checks cannot establish delegation, parallelism, approval binding, or stop behavior.
