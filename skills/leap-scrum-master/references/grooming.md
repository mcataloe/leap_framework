# Grooming

Reference for the Groom mode of [LEAP Scrum Master](../SKILL.md). Grooming makes one story ready to pick up, or shows why it is not. It runs a Discovery pass, asks only material questions, drafts the story, then runs a Pressure Test pass on the draft.

## What to read

Read before asking anything, and record what each source settled:

- The ticket: title, description, every comment, history, labels, components, links, parent epic and children, attachments.
- Linked and similar tickets, including closed ones. A closed duplicate often holds the answer.
- The work item's [dossier](../../../docs/work-item-dossier.md), named `<ISSUE-KEY>-<slug>`, if one exists.
- The code, PRs, branches and docs the ticket names, and the area it would change. Read enough to judge size and dependencies. When the code needs a real investigation, end the groom with the gate `Needs Recon` instead of guessing.
- Project memory or companion notes, the conversation, and connected tools the project approves.

Never claim a source was read when it was not.

## Discovery pass

Split what remains into:

| Bucket | Holds |
|---|---|
| Known | Settled by a cited source |
| Assumed | Safe to assume; stated so the reader can correct it |
| Unknown | Not settled and not discoverable; may not matter |
| Contested | Sources disagree; name both |
| Needs Decision | Only a person can settle it, and the answer changes the story |

Only Needs Decision items become questions, and only if a plausible answer would change scope, acceptance criteria, size, priority or readiness. When grooming several stories, put all their questions in one round and group a question that affects several stories once, naming each key.

## The groomed story

Fill only what the evidence supports. Mark the rest `TBD: <exact question>`.

```markdown
## Groomed <date> by LEAP Scrum Master

**Problem:** <who has the problem and what it costs them>
**Outcome:** <what is true when this is done>
**User story:** As <user>, I want <capability>, so that <benefit>.   (omit when it adds nothing)

**Acceptance criteria**
1. Given <state>, when <action>, then <observable result>.
2. ...

**Scope:** <in>
**Non-goals:** <out>
**Dependencies:** <ticket keys, services, people, approvals>
**Risks:** <what could go wrong, and any hard-stop area: data, auth, security, privacy, billing, public contracts>
**Size:** <the team's own unit, or "not estimated">   (never invent points)
**Split:** <child stories, or "none needed">
**Open questions:** <TBD items, or None>
**Evidence:** <sources read>
```

Rules:

- Keep the author's original description. Add the groomed section below it, or propose a rewrite only when the user asked for one, showing old and new.
- Each acceptance criterion must be checkable by someone who did not write it. Replace words such as "fast", "easy" or "better" with a measure, or mark them TBD.
- Use the team's estimate unit only when the team already estimates. Read [team delivery estimation](../../../docs/team-delivery-estimation.md) when the project uses it.

## When to split

Split when the story cannot be finished and reviewed in one sprint by the team's usual standard, when it has acceptance criteria for more than one user outcome, or when one part is blocked and another is not. Each child must deliver something testable on its own. Prefer splitting by workflow step, business rule or data variation over splitting by layer (UI, API, database).

## Pressure Test pass

Challenge the draft before calling it ready:

1. Can each criterion fail? A criterion that cannot fail tests nothing.
2. Does the scope match the problem, or did grooming widen it?
3. Are the children independent, or does one only make sense after another ships?
4. Which assumption, if wrong, would make this the wrong story? Name it and the evidence that would show it.
5. Is the work still wanted? Check whether shipped work, a newer ticket or a changed direction already covers it.

Return one disposition with your confidence:

| Disposition | Meaning | Next |
|---|---|---|
| Ready | Meets the readiness check below | Propose the update |
| Revise | A material flaw was found and fixed in the draft, or needs another pass | Show the revision |
| Split | Too big or mixed | Propose child tickets and keep the parent as an epic or close it as split |
| Needs Decision | A question only a person can answer blocks readiness | Ask it in a round |
| Needs Recon | The code or dependencies need real investigation | Route to `leap-recon` |
| Not worth doing | Covered, obsolete or not wanted | Add it to the cleanup batch |

## Readiness check

Use the project's own Definition of Ready when it has one. Otherwise a story is Ready when:

- the problem, outcome and user are stated
- every acceptance criterion is testable
- scope and non-goals are stated
- dependencies are known, and none blocks starting
- no Needs Decision item remains open
- it fits in one sprint, or is split
- it has a priority (set by a person, or by the Prioritize mode)

## Writing back

1. Show each ticket's proposed change as a diff: fields changed, text added, child tickets to create, links to add.
2. On approval, apply exactly that. Re-read the ticket first; if it changed since the proposal, show the new diff instead of writing.
3. Add a short comment naming what grooming changed and linking the dossier.
4. Record in the dossier: the Discovery split and what settled it, each question round with its answers, the Pressure Test challenges and disposition, and the decisions made. Append; never rewrite earlier entries. Open a dossier, named `<ISSUE-KEY>-<slug>` like its branch, only when the story is groomed Ready and the project uses dossiers. Otherwise the tracker comment carries the record.
