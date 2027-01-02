# Plan check trials

What was tried while drafting [Viewpoints and the plan check](../docs/risk-taxonomy.md#viewpoints-and-the-plan-check).

All runs used Claude Code 2.1.358 on 2027-01-01 with no tools. LEAP Core was in the system prompt. A larger model (Opus) prepared the plans and scored the results without knowing which rules a run had used. The tickets were made up.

## Does the table help someone checking a plan?

Twelve plans had four planted gaps each. Each plan was reviewed three times under each set of rules by each of two models, for 432 reviews.

| How the plan was checked | Sonnet 5.6: gaps found | Haiku 5.5: gaps found |
|---|---|---|
| LEAP 0.23.0 | 67% | 58% |
| The plan ends with a line naming the viewpoints its author considered | 67% | 56% |
| That line, compared with the table | 83% | 65% |
| No table: "work out who the work affects" | 75% | 72% |
| The table: find the step for each match | 81% | 77% |

- The gain from the table over 0.23.0 was 7 to 23 points on Sonnet and 9 to 30 on Haiku (90% ranges that allow for differences between tickets).
- The table added about 6 points over the question with no table. On Haiku that could be chance.
- Wrong findings averaged 0.1 per review on Sonnet with the table, and none without. On Haiku they averaged 1.2 and 1.6.
- A Sonnet review cost about 12% more.
- So the table goes to whoever checks the plan, and plans carry no extra line.

## Does the table help someone writing a plan?

No clear gain. Sonnet covered 97% of the concerns without it and 98 to 99% with it, on seven tickets. Haiku covered 81% without it and 81 to 87% with it, on five. Plans that carried the viewpoints line were 7 to 12% longer on Sonnet and 9 to 25% longer on Haiku.

## Is the record written as asked?

Six of the plans were given once to each model, acting as the implementor with the rules on the page. All 12 runs wrote the `Checked plan:` line in the implementor's notes. In the first wording, Haiku also listed the rows that did not apply, so the page now says to leave them out. After that change, both models wrote the line again in all 12 runs, and 1 of the 6 Haiku runs still named such rows. Haiku also left out who has an open item in some runs. This shows that the line gets written. It does not show that it is accurate or that it helps anyone triage.

## Limits

- The gaps were chosen with the table's rows in view, which favors the table.
- The plans were short, and the evidence was already gathered.
- The checker was a dedicated reviewer. An implementor about to build, and one agent checking its own plan, were not tested.
- The author of the rules wrote the tickets and chose the gaps in seven of the twelve plans.

## Not tested

The reviewer using the table on a finished change, the `Checked` record and whether it helps triage, real repositories, long sessions, Codex, and any other runtime. The scenario files keep `not_tested`.
