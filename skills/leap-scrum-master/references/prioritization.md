# Prioritization

Reference for the Prioritize mode of [LEAP Scrum Master](../SKILL.md). It fills in priorities the developer has not set. It never changes one a person chose.

## Which tickets are in scope

A ticket is unprioritized when:

- its priority field is empty or "None", or
- its priority equals the tracker's default, nobody changed it after creation, **and** there is evidence the tracker filled it in rather than a person: the priority field is not on the project's create screen, or an automation, integration or import created the ticket.

A value set at creation looks the same whether the tracker defaulted it or the reporter chose it. Without that evidence, or when the history cannot be read, a default value counts as **set**: list the ticket under "Possibly default" and do not change it. The user can approve those rows by name. Read the project's default from the tracker's priority scheme; do not assume it. Jira's default is often Medium, so a Medium ticket is not unprioritized on sight.

A priority set by a person is out of scope, even if it looks wrong. When the evidence argues against it, add one line to the report's "Worth a second look" list with the evidence, and leave the value alone.

A priority that LEAP Scrum Master set in an earlier run, with no person changing it since, may be re-scored. One a person changed afterwards is theirs.

## Scoring

Score each ticket from evidence, not from the title alone.

| Factor | 3 | 2 | 1 | 0 |
|---|---|---|---|---|
| Impact | Many users, revenue, data, security or a commitment at stake | A real group of users or a team | A few users or an internal nicety | No one affected now |
| Urgency | A dated commitment, incident or regulatory date within a month | A date within the quarter | Wanted, no date | Someday |
| Unblocks | Blocks work in the current or next sprint | Blocks other planned work | Blocks nothing now | — |
| Cost of delay | Gets worse or more expensive each week | Gets worse slowly | Stays the same | — |

Total 0 to 12. Use effort only to break ties, favoring the smaller ticket. When a project has its own method (WSJF, RICE, MoSCoW, value and effort), use that method instead and say so.

## Mapping to the project's scale

Read the tracker's priority values and map the score evenly onto them. For a five-level scale:

| Score | Level |
|---|---|
| 10-12 | Highest |
| 7-9 | High |
| 4-6 | Medium |
| 2-3 | Low |
| 0-1 | Lowest |

Never assign the top level from scoring alone. A ticket that scores into the top level is proposed one level down and listed under "Needs your call", because the top level usually means "drop other work", which is the developer's decision. The same applies to any value that pages someone or changes an SLA.

## Proposal

```markdown
### Priority proposal: <scope> (<date>)

Read: <n> tickets; <n> unprioritized, <n> possibly default (left alone), <n> set by a person (left alone).

| # | Key | Title | Impact | Urgency | Unblocks | Delay | Score | Proposed | Reason | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|

**Needs your call:** <top-level candidates and low-confidence rows>
**Worth a second look:** <person-set priorities the evidence disagrees with, with the evidence>
```

A request to set priorities approves only the rows shown in that run. On approval, re-read each ticket, skip any whose priority a person set since the proposal, set the value, and add a comment: "Priority set to <level> by LEAP Scrum Master on <date>: <reason>. Change it freely; later runs will not override you."
