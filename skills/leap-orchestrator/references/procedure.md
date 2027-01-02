# Orchestrator procedure

How the [`leap-orchestrator`](../SKILL.md) Skill runs each command. The rules are in the [LEAP Orchestrator Pattern](../../../docs/agent-orchestration.md); each step below names the section it follows. Run the preflight before every command, and stop if it refuses.

## Every command

1. **Preflight.** Run `scripts/preflight.py --json`. Note the companion, the project checkouts, and every `TBD` setting.
2. **Read the settings** in the Skill's precedence order: the project's `AGENTS.md`, then `orchestration/bindings.md`, then `.leap/local.md`. Report a conflict between them instead of choosing.
3. **Read the state** in `.leap/orchestration/` ([state.md](state.md)), then [check the board against the facts](../../../docs/agent-orchestration.md#checking-the-board-against-the-facts): the dossier, the branch, the worktree and the base branch. Correct a board that is behind, journal the correction, and list it in the next report. When the facts disagree with each other, change neither, hold that item, and show the user both.
4. **Look for quiet roles** before you report or stop to wait ([Quiet roles](../../../docs/agent-orchestration.md#quiet-roles-and-repeated-fix-ups)).
5. **Commit the companion** before you report or stop to wait, with only the dossiers and committed files that changed. Push it as `companion-push` says.

## trial

1. Build the intake list from `intake-query`, ranked by `intake-ranking`, and show it. The user approves which items the trial covers. If the tracker or query is `TBD`, ask for it and stop.
2. Start one architect per approved item, up to `max-active-work-items`, each told this is a trial, read-only outside its own dossier: no project edits, commits, branches, tracker or design writes, and no shared numbers taken.
3. Each architect returns a plan, its claims and its questions. Record them in its dossier, marked as a trial.
4. Check the claims for overlap and [prerequisites](../../../docs/agent-orchestration.md#prerequisites), then send the remaining questions as one round.
5. Report the plans and what a `run` would do first. Answers carry over to a later run. Approvals do not: they are asked again.

## run

1. **Resume first.** For each approved item and each item halted earlier, look for its dossier, branch, PR or MR, tracker status and worktree ([Intake](../../../docs/agent-orchestration.md#intake)). Resume what exists, after the stale-handoff check. Never start a second copy. Hold an item that a live session outside this run owns, and ask the user which branch to take over.
2. **Intake.** Look for each candidate's [prerequisites](../../../docs/agent-orchestration.md#prerequisites) first. Propose the ranked list with each prerequisite ahead of what needs it. Start nothing that is not on the approved list. Propose an updated list when new work becomes ready or the order changes.
3. **Fill free slots** within the parallel limits and the coordinator's slot check when one is set: first a started item that can go on again, then a prerequisite a started item waits for, then the next item on the list. Pass over an item whose prerequisite has not landed. For each new item, open its dossier from the template, record its resources as they are created, and start its architect with the companion's absolute path and its dossier path.
4. **Route handoffs** by the lifecycle table ([Work item lifecycle](../../../docs/agent-orchestration.md#work-item-lifecycle-and-handoff-routing)). Before routing each one, check that it is in the dossier, that the board matches the facts, and that [the main checkout and the base branch are as you recorded them](../../../docs/agent-orchestration.md#roles-and-levels) before that agent started. Then commit the companion.
5. **Plans.** Check each plan's claims against every active item ([Overlap claims](../../../docs/agent-orchestration.md#overlap-claims)). Order, serialize or separate overlapping items and record the decision in both dossiers. Then run the plan gates in order, each approval recorded with its plan revision.
6. **Build and review.** The implementor [checks the plan](../../../docs/risk-taxonomy.md#check-the-plan-before-building) before its first edit, and sends gaps to the architect. It builds in its own worktree or clone. The reviewer gets the frozen diff, the story and the criteria first, and the implementor's notes after its first pass. Before routing either handoff, check that its `Checked` line is in the dossier. A second failed fix-up goes to the architect.
7. **Questions.** Settle what evidence can. Send the rest as a round when no work item can continue without an answer, in the order and under the numbers of [the waiting list](../../../docs/agent-orchestration.md#questions-and-decision-requests). Send approvals to their approver without waiting for the round.
8. **Waiting and parking.** An item waiting on the user frees its slot, within `max-waiting-on-user`. So does an item that [waits on another work item](../../../docs/agent-orchestration.md#waiting-on-another-work-item), straight away and without asking: have its roles commit, release shared resources and end, then fill the slot as step 3 says. A prerequisite anywhere on the approved list starts without asking. Ask at once for one that isn't on it, and meanwhile fill the slots with other listed items. When nothing can run, tell the user what would free it. Park items waiting on someone else, or on the user's own action (a role returns `User action needed`), as [Waiting, parking, and resuming](../../../docs/agent-orchestration.md#waiting-parking-and-resuming) says.
9. **Landing.** Send [the request to land](../../../docs/agent-orchestration.md#landing) with every part it lists, and ask for approval bound to the head commit and naming its closeout. Hold a request whose proof is missing. Accept an automatic answer only under [Automatic landing](../../../docs/agent-orchestration.md#automatic-landing-optional), and list those landings before the user publishes. Take the landing lock when another process may also move the base branch. Land it as `landing` says. Run the checks on the base branch. Then each active item merges the base branch in at its next phase boundary.
10. **Closeout.** Hand the item back to its architect when it is on the base branch and the shared remote, and its deploy is confirmed where there is one. Under `landing: local`, first read [the results only CI produces](../../../docs/agent-orchestration.md#results-only-ci-produces) for the published commit into the dossier. A failure becomes a proposed fix-up work item, and a result you can't read is reported as unread. Free the slot once closeout is recorded.

Keep the other lanes working while some wait on the user. Report progress at each round, each approval request and each landing.

## status

Read only. For each work item: its stage, its lane, what it waits on and on whom, its next safe action, and its verification state. Then [what waits on the user](../../../docs/agent-orchestration.md#questions-and-decision-requests), in its order and with its numbers, the parked items with what resumes each, leftovers no dossier owns, and each correction to the board or disagreement between the facts. Update the board, and nothing else.

## stop

Start no new work items. Started items carry on through every gate, review and landing, or park. One waiting for an item that never started keeps its place, and the report names what it needs. When nothing else is left, run closeout, compare existing branches, worktrees and local instances with the dossiers' resource lists, and give a final report.

## hard-stop

1. Tell every running role to stop at a safe point, commit its work on its own branch, and record in its dossier where it stopped and its next step.
2. Let a landing already under way finish. Start no landing, push, parking or tracker write.
3. Mark each item halted on the board, commit the companion, and report each item's state. A later `run` resumes the halted items first.

## refresh

Re-read the pattern, the settings and the preflight. Keep the lanes, the running agents and any open round. Ask nothing already approved again. Report each setting that changed and what it changed: a lower limit takes effect as slots free up, and a new gate applies to plans not yet past it.

## One work item

- **Hold:** it does not start. **Pause:** it gives up its slot at its next handoff. **Stop:** it halts as `hard-stop` does.
- Record the change on the board and in the queue, and journal it.
