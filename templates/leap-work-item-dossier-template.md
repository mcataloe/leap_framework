# LEAP Work Item Dossier Template

Copy everything below the line into `<ISSUE-KEY>-<slug>.md`, for example `PROJ-123-session-expiry-rules.md`. Name the Git branch the same way. Rules and storage: [LEAP Work Item Dossier](../docs/work-item-dossier.md). Delete guidance lines as you fill them in. Leave a section empty rather than padding it.

---

```markdown
# <ISSUE-KEY> <slug>: <one-line title>

| Field | Value |
|---|---|
| Tracker | <link to the issue or ticket> |
| Branch | <ISSUE-KEY>-<slug> (repository: <host/owner/repo>) |
| PRs | <links> |
| Owner | <person> |
| Framework | LEAP <version or commit> |
| Created | <date> |

## Resume here

Replace this section every time you stop.

- Updated: <date, time, who, assistant or tool>
- Status: <not started | discovery | planned | implementing | in review | blocked | done>
- Revision: <branch and commit this note describes>
- Where it stopped: <one or two sentences>
- Next safe action: <the next step> — owner: <role or person>
- Left to do: <short list>
- Blockers and approvals still needed: <list, or None>
- Verification state: <Execution verified | Partially verified | Implemented — execution unverified | Failed | not yet implemented>

## Background

- Request, in its owner's words: <quote or link>
- Why it matters: <problem and who it affects>
- Acceptance criteria: <link, or list>
- Scope and non-goals: <list>
- Sources: <links to designs, contracts, related tickets>

## Discovery

- Evidence checked: <sources the sweep read>
- Known / Assumed / Unknown / Contested / Needs Decision: <short lists>
- Question rounds: <date — round n of about m — questions, answers, what each changed>
- Full output: <link to the Discovery brief or Recon, if any>

## Pressure Test

- Proposal tested: <what>
- Strongest challenges: <list>
- Falsifier: <what would reverse it>
- Disposition: <proceed | revise | investigate | defer | reject>, confidence: <level>

## Decisions

| Date | Decision | Decided by | Record | Would reverse it |
|---|---|---|---|---|

## Role notes

Each role writes only in its own subsection. Add dated entries; do not edit earlier ones. Every role reads the earlier subsections before it starts; the reviewer reads them after its first pass.

### Architect

- <date> Plan: <Build Units, overlap claims, checks required>
- <date> Do: <what was coordinated or changed>
- <date> Check: <how the plan traces to the acceptance criteria>

### Implementor

- <date> Plan: <confirmed scope, baseline, checks>
- <date> Checked plan: <each risk table row that applied> (<fine | gap, fixed in step n | open: problem, who has it>)
- <date> Do: <what changed, deviations from plan>
- <date> Check: <checks run on the integrated change, gaps>

### Reviewer: <name or pass, for example security>

- <date> Plan: <revision and criteria reviewed>
- <date> Checked change: <each risk table row that applied> (<fine | gap, fixed in commit | open: problem, who has it>)
- <date> Do: <findings>
- <date> Check: <disposition: accepted | fix-up required | blocked, with evidence>

## Work done

| Date | Commit or PR | What changed |
|---|---|---|

## Checks

| Check | Command | Revision | Environment | Result | Run by |
|---|---|---|---|---|---|

<Revision: the exact commit the check ran on. Add "+ uncommitted" if the files differed from it.>

Not run: <check — why — risk>

## Resources

Add each thing when you create it. Closeout goes through this list after the work lands.

| Resource | Exact name or path | Created by | How to remove | State |
|---|---|---|---|---|
| <branch, checkout, instance, server, temporary folder> | <name or path> | <role> | <command> | <open, removed (date), or kept (why, who acts next)> |

## Pain points

- <date> [<role>] <what was slow, confusing or broken> — lesson: <what to do instead, if any> — evidence: <command, commit or link>

## Handoff log

| Date | From | To | Assistant or tool | Revision |
|---|---|---|---|---|
```
