<!--
LEAP_DOC_METADATA:
  audience: user, maintainer, agent
  doc_type: canonical-reference
  authority: canonical
  applies_to: leap-framework
END_LEAP_DOC_METADATA
-->

# Parking for the user's own action

Status: optional pattern; opt-in. A project turns it on by setting `parked-label`. It works with or without the [LEAP Orchestrator Pattern](agent-orchestration.md), which adds its own steps ([Waiting on the user's own action](agent-orchestration.md#waiting-parking-and-resuming)).

Automated work eventually reaches a step no agent can take. Without a pattern for it, the work stalls silently, the agent keeps asking, or it works around the step. Parking does what agents can, hands the rest to the user in one self-contained record, and picks the work up again when the user is done.

## When it applies

The next step is one only the user can take: an environment stand-up, an access request, a change in a system no agent can reach or is allowed to change.

A command the user can run on the same machine in one sitting is not one. Ask for it instead, with the exact commands ready to paste. Where the output is for the agent to read, the commands write it to a named file, so the user only has to say they are done.

## Park the work

1. **Do everything agents can first**, such as code, a runbook or a check script, and commit it.
2. **Record the user's part** in the work's handoff:
   - what is needed: the steps, the exact commands, and what done looks like;
   - what is done: the commits, the branch, and what was checked.
3. **Mark the tracker item.** Add the project's `parked-label`, keeping the item's other labels, and comment with the same content as step 2. Leave the item's status as it is; the label marks it.
4. **Keep the branch** where the project's rules put it. Push it where they allow, as [parking](agent-orchestration.md#waiting-parking-and-resuming) does, so someone else can pick it up. Otherwise keep it local and say so.
5. **Tell the user** in the next reply or round, as an item that needs no reply, and list the work as parked in every report until it resumes.

The label and the comment are tracker writes, and a comment is outward-facing. They follow the project's approval rules, unless the project records the `park-for-user-action` standing grant. That grant covers only this label and this comment: not a status change, another comment, or a push.

## Where the work waits

- **In a session of its own**, the session stops once the work is parked. Its branch and working copy stay as they are for the resumption.
- **Under the orchestrator**, the work item frees its slot. [Waiting on the user's own action](agent-orchestration.md#waiting-parking-and-resuming) says what the orchestrator and the roles each do.

## Work that is all user steps

Start it anyway. Do the preparation (the runbook, the check script, the exact commands) and park at the plan stage with the steps listed. Don't leave it unstarted because nothing in it is agent work.

## Resuming

The work resumes when the label is gone; the user removes it once their part is done.

1. **Check what can be checked** about the user's part.
2. **If it isn't done**, put the label back with a comment saying what the check found, and stop.
3. **Otherwise**, comment that the work has resumed, run the [stale-handoff check](agent-execution-roles.md#changes-failures-and-stale-handoffs), merge the base branch, and carry on from the branch.

## Settings

| Setting | Default | Where |
|---|---|---|
| `parked-label` | none: the pattern is off | Repository `AGENTS.md`, or the companion's `orchestration/bindings.md` under the orchestrator |
| `park-for-user-action` standing grant | Not granted: the label and comment wait for approval | The standing grants in the same place |
