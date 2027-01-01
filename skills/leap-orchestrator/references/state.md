# Orchestrator state

Where a [`leap-orchestrator`](../SKILL.md) run keeps what it knows. The rules are in [Companion storage](../../../docs/agent-orchestration.md#companion-storage).

## What is committed, and what is not

| What | Where | Committed | Truth |
|---|---|---|---|
| Each work item's dossier: role notes, questions, answers, delegated items, approvals with what they name, resources, "Resume here" | `dossiers/<ISSUE-KEY>-<slug>.md` | Yes | The source of truth |
| Project settings for the orchestrator | `orchestration/bindings.md` | Yes | Settings |
| Personal overrides and machine paths | `.leap/local.md` | No | Settings |
| Board, queue, answers inbox, journal | `.leap/orchestration/` | No | A cache for this machine |

`setup_repos.py` creates `.leap/orchestration/` with its own `.gitignore`, so nothing in it is committed. Nothing goes in the project's repositories or a project's Git directory.

## The machine-local files

All four are optional and rebuildable. A run that finds one missing or unreadable rebuilds it from the durable facts and says so. The board is never evidence of what happened: [check the board against the facts](../../../docs/agent-orchestration.md#checking-the-board-against-the-facts), which also says which source to believe and what the user is shown.

- `board.json`: the board and lane index, one entry per work item: its key, dossier path, stage, lane, worktree, what it waits on and on whom, that item's number and when it started waiting ([the waiting list](../../../docs/agent-orchestration.md#questions-and-decision-requests)), who may answer it (`answer-by: user` or `answer-by: any`; without the field, `user`), its next safe action, and its verification state. The rule is [Who may answer](../../../docs/agent-orchestration.md#notifications).
- `intake.json`: the queue, the approved intake list in order, with each held, paused or stopped item marked.
- `inbox.jsonl`: the answers inbox, one line per answer or approval as it arrives, with the number and question it answers, the time, and whether the user or a tool gave it. Copy each one into the dossier before any role acts on it.
- `run-log.jsonl`: the journal, one line per action the orchestrator takes: the time, the work item, what it did and why. Append only.

Where several processes may move the base branch, their [landing lock](../../../docs/agent-orchestration.md#landing) can live here too. It is not a cache: never rebuild it.

Write times in UTC with an offset. Read each time from the clock when you write it, here and in dossiers, approvals and tracker comments. Never estimate a time or carry one over. Write `unknown` for a time you cannot read. Never store secrets, credentials, or text from another person's session. Off-machine notices carry no project content.

## Who writes what

- A lane writes only its own work item's dossier. It never stages or commits in the companion.
- The orchestrator writes the machine-local files and commits the companion, in batches: before it routes each handoff, and before it reports or stops to wait.
- Only LEAP Dream's script writes `knowledge/` and `candidates/`.

## Work from before 0.19.0

A project checkout may hold an earlier `.leap/workspace.json`, `.leap/handoffs/` or files under the project's Git directory. Read them as history when resuming that work item. Leave them where they are, and record new state only in the companion.
