# Backlog cleanup

Reference for the Clean up mode of [LEAP Scrum Master](../SKILL.md). The goal is a backlog where every open ticket is still wanted, appears once, and is not already done. Cleanup changes the tracker, so it is discovery-only until the user approves the exact batch.

This mode is to tickets what [LEAP Cleanup](../../../docs/repository-cleanup.md) is to repository files: inventory, propose, approve, then act.

## 1. Set the scope

Use the scope the user gave: a project, board, team, epic, label, component or saved query. With none, use the open, unresolved items of the project in context that are not in the active sprint, and say so. Record the exact query so the run can be repeated.

## 2. Inventory

For each open ticket, read: key, title, type, status, created, last updated, last comment date, assignee, reporter, priority, labels, sprint, parent, links (duplicates, blocks, relates), and any linked PRs or branches. Read the description when the classification depends on it.

Also read what shows a ticket is done or covered elsewhere: recently closed tickets, merged PRs and release notes, the project's roadmap or Charter, and the repository when a ticket names code that may be gone.

## 3. Classify

| Class | Evidence needed | Proposed action |
|---|---|---|
| Done | Merged PR, release note or closed child that delivers every acceptance criterion | **Retire** as done, linking the evidence |
| Duplicate | Another open or closed ticket asks for the same outcome | **Retire** as duplicate of the survivor (below) |
| Superseded | A newer ticket, epic or design replaces it | **Retire**, linking the replacement |
| Obsolete | The feature, service, customer or platform it targets is gone or replaced | **Cancel** as obsolete |
| Out of scope | The Charter, roadmap or an owner decision rules it out | **Cancel** as won't do, citing the decision |
| Stale | No activity past the threshold, and nothing above applies | **Needs your call** (default Keep) |
| Unclear | Too vague to groom, no owner, no reply to earlier questions | **Needs your call**: groom, ask the reporter, or cancel |
| Protected | See below | **Flag only**, never in the batch |
| Keep | Still wanted and not covered | No change; Groom or Prioritize may follow |

**Retire versus cancel.** Retire when the need is met or carried by another ticket, so nothing is lost. Cancel when the need itself is no longer wanted, so the work will not happen anywhere. The tracker's close reasons for each are in [trackers.md](trackers.md).

**Stale threshold.** Use the project's own rule when it has one. Otherwise: no update for 180 days in the backlog, or 30 days in an in-progress status with no linked activity. A stale in-progress ticket is a question for its assignee, never a cancellation.

**Protected.** Never batch a ticket that is in the active or next sprint, was updated in the last 14 days, is linked from an open PR or branch, carries a security, legal, privacy, compliance or customer label, is assigned to someone other than the user, or has a priority of Highest or its equivalent. List it with the reason it looks like a candidate.

**Duplicates.** Keep the survivor with the most useful history: the one with linked work, then the richer description, then the older one. Before retiring the duplicate, propose a comment on the survivor that carries anything only the duplicate had (criteria, reporter, customer links). Never merge two tickets whose acceptance criteria differ; Groom them instead.

## 4. Propose one batch

```markdown
### Backlog cleanup proposal: <scope> (<date>)

Query: `<exact query>`. Read: <n> open tickets, <sources>. Not reached: <sources>.

**Retire (<n>)**
| # | Key | Title | Class | Evidence | Survivor or link | Confidence |
|---|---|---|---|---|---|---|

**Cancel (<n>)**
| # | Key | Title | Class | Evidence | Confidence |
|---|---|---|---|---|---|

**Needs your call (<n>)**: default Keep unless you say otherwise
| # | Key | Title | Why it is here | Suggested action |
|---|---|---|---|---|

**Flagged, not in the batch (<n>)**
| Key | Title | Why it looks like a candidate | Why it is protected |
|---|---|---|---|

Approve all, approve by row number, or exclude rows. Nothing changes until you do.
```

Low-confidence rows go in Needs your call, not Retire or Cancel. Keep each Evidence cell to a link and a few words.

## 5. Apply what was approved

The approval covers exactly the rows approved, in this run. For each row, in order:

1. Re-read the ticket. If its status, assignee, sprint, priority or last update changed since the proposal, skip it and report why.
2. Add the link (duplicate of, superseded by, done in).
3. Add a comment: what is changing, why, the evidence, and "Closed by LEAP Scrum Master cleanup on <date>, approved by <user>. Reopen if this is wrong."
4. Transition with the close reason from [trackers.md](trackers.md). Never delete.
5. Re-read and confirm the new state.

Stop the run if three writes in a row fail, and report where it stopped.

## 6. Report

Counts and keys for retired, cancelled, skipped (with reason), failed and flagged, the query to see them again, and how to reverse: reopen the ticket and remove the link. Record the run in the project's companion or memory when the project keeps one, so the next run starts from it.
