# Tracker mapping

Reference for [LEAP Scrum Master](../SKILL.md). The Skill is tracker-neutral. This page maps its actions to common trackers. Always read the project's actual workflow, statuses, resolutions and priority scheme first; projects customize them, and the names below are only the usual defaults.

Use the connector or API the project has approved. If none can write, produce the proposal and the exact changes for a person to apply, and say that nothing was written.

## Close reasons

| Action | Jira | GitHub Issues | Linear | Azure Boards |
|---|---|---|---|---|
| Retire: done | Done, resolution Done | Close as completed | Done | Closed or Done |
| Retire: duplicate | Resolution Duplicate, link "duplicates" | Close as duplicate, comment `Duplicate of #N` | Mark as duplicate | Removed, link Duplicate Of |
| Retire: superseded | Resolution Done or Obsolete, link "is superseded by" or "relates to" | Close as not planned, comment naming the replacement | Canceled, link related | Removed, link Related |
| Cancel: obsolete or won't do | Resolution Won't Do (or Obsolete) | Close as not planned | Canceled | Removed, reason in a comment |

When the workflow has no matching resolution, use the nearest closed status and put the reason in the comment. Never use delete, archive-and-purge or bulk delete.

## Priority fields

| Tracker | Field | Usual values | Default to check |
|---|---|---|---|
| Jira | Priority | Highest, High, Medium, Low, Lowest | Often Medium; read the priority scheme |
| GitHub Issues | A priority label or a Projects field | Project-defined | Usually none |
| Linear | Priority | Urgent, High, Medium, Low, No priority | No priority |
| Azure Boards | Priority | 1 to 4 | Often 2 |

## History, to tell who set a value

- Jira: the issue changelog lists each field change with its author.
- GitHub: the issue timeline shows label events; a Projects field has its own item history.
- Linear: the issue history shows priority changes and who made them.
- Azure Boards: the work item history lists each field change.

History does not show whether a value set at creation was a default or a person's choice. Check the create screen or field configuration (Jira screens, Linear and Azure field settings) and whether an automation or import created the ticket. When the history or that evidence is unavailable through the approved connector, treat a non-empty value as set by a person.

## Queries for the inventory

- Jira: `project = <KEY> AND statusCategory != Done AND (sprint IS EMPTY OR sprint NOT IN openSprints()) ORDER BY updated ASC`
- GitHub: `is:issue is:open repo:<owner>/<repo> sort:updated-asc`
- Linear: open issues of the team, excluding the active cycle, sorted by last updated.
- Azure Boards: work items of the area path not in Closed or Removed, excluding the current iteration.
