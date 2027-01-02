# LEAP Risk Taxonomy

LEAP uses risk categories to decide how much clarification, Recon, approval, and verification are needed before implementation.

The taxonomy should stay lightweight. Its job is to make risk visible, not to create bureaucracy.

Higher [Implementation Gravity](glossary.md#implementation-gravity) increases the chance that the implementation Prompt should use [LEAP LHS](leap-lhs.md).

---

## Core risk categories

| Risk area | Applies when the work | Look at it as | Required control |
|---|---|---|---|
| Product risk | changes what someone can do, or how they do it | the person it is for | If it may be the wrong workflow: [LEAP Charter](leap-charter.md) / no-build review |
| Dependency contract risk | changes something another team, system or partner relies on, or relies on something of theirs | whoever depends on it | If a contract changes or may have drifted: [Dependency & Contract Recon](dependency-contract-recon.md) + evidence-based follow-up |
| Data risk | changes, moves or deletes stored records | the person who has to undo it | If data could be lost or a migration is destructive: human approval + rollback plan |
| Security risk | touches sign-in, permissions, money or secrets, or opens a new way in or out | someone trying to misuse it | If auth, sessions, permissions or secrets change: mandatory checkpoint |
| Privacy risk | shows, copies, sends or stores information about people | the person the information is about | If sensitive data could be exposed: sensitive-area approval |
| AI behavior risk | puts AI output in front of people, or lets AI act | the person who believes it and acts on it | If claims could be fabricated or an action unsafe: AI behavior constraints |
| UX risk | changes a screen, form, message or document that people use | a first-time user, and someone using a keyboard or a screen reader | If the flow could confuse or exclude someone: acceptance criteria + manual checks |
| Operations risk | runs unattended, on a schedule or in production | whoever gets the call when it fails | If a failure could go unnoticed or repeat: failure alert + safe retry + a way to switch it off |
| Public risk | is sent or published outside the organization | the person who receives it, and anyone it names | Before it goes out: approval of the final version by whoever owns the message |
| Source-truth risk | may follow stale or archived docs | | [Charter](leap-charter.md) reconciliation + manifest + doc lifecycle |
| Repository cleanup risk | leaves obsolete artifacts active, or removes them before consumers migrate | | [Repository Cleanup](repository-cleanup.md) + approved decommission set + replacement evidence |
| Architecture risk | forces a feature into a bad structure | | [Recon](../skills/leap-recon/references/lite-template.md) + architecture right-sizing |
| Collaboration risk | touches the same files or contracts as other work | | Ownership map + merge order |
| Verification risk | has no reliable way to prove success | | Define tests/checks before prompt generation |

A match in the first nine rows is a reason to look, not a finding. Their control applies only when its condition is met. The last five rows are about how the work is done, so they have no viewpoint, and their control applies whenever the row does. The sensitive-area rule below still applies either way.

---

## Viewpoints and the plan check

A **viewpoint** is a look an agent takes at the work, from the position of someone it affects. It is not a role, a persona or a separate agent. Open a separate agent for one only under the rules in [Agent Execution Roles](agent-execution-roles.md#purpose-and-relationship-to-existing-leap-contracts).

### Check the plan before building

Whoever is about to build checks the plan first. That is the implementor when roles are separate, and the same agent when one agent does the work. A tiny, obvious change skips it.

1. Match the table above against what the work touches, not only what the ticket says. Add a viewpoint no row covers only when you can say why it matters here.
2. For each match, find the step of the plan that deals with it. If there is none, ask whether that is a gap.
3. If there is a step, ask what that person would still find wrong. A step that mentions the subject is not proof.
4. Raise only the problems that should change the plan, as a [challenge to the plan](agent-execution-roles.md#challenges-between-plan-do-and-check). Nothing goes into the plan to show that the check was done.

The reviewer matches the same table against the finished change, in its first pass and before it reads the implementor's record.

### Record the check

Whoever checks writes one line in the work's notes, not in the plan. Use the checker's own subsection of the [dossier](work-item-dossier.md). Without a dossier, use the handoff, the tracker item or the PR description.

```text
Checked plan: Privacy (gap, fixed in step 2), Data (fine), Operations (open: who gets the alert? asked the owner)
```

Start the line with `Checked plan:` or `Checked change:`. Name every row that applied and every viewpoint added, each with one result in a few words. Leave out rows that did not apply.

| Result | Means |
|---|---|
| `fine` | Considered, and nothing needs to change |
| `gap, fixed in <step or commit>` | A problem was found and dealt with there |
| `open: <problem>, <who has it>` | A problem or question was found and is not settled yet |

When an open entry is settled, add how. If no row applied at all, the whole line is `Checked plan: none applied`.

If something slips through later, the line shows where to look:

- **The row is not named:** nobody considered it. The table or the match missed it.
- **The row says `fine`:** it was considered, and the judgment was wrong.
- **The row says `open`:** it was found, and the follow-up failed.

What was tried, and what was not: [plan check trials](../tests/plan-check-trials.md).

---

## Sensitive-area rule

```text
If the change can affect money, identity, privacy, data durability, legal exposure, or user trust, stop and ask.
```

Sensitive areas include:

```text
- authentication
- sessions
- permissions
- user roles
- billing
- payments
- credits
- subscriptions
- private user data
- resumes, employment history, or compensation data
- personally identifiable information
- AI-generated user-facing claims
- external messaging or application submission
- production infrastructure
- secrets
- networking
- data deletion or migration
```

---

## Destructive-change protocol

A destructive change is anything that can break, delete, rewrite, or invalidate existing state in a way that is not trivially reversible.

Examples:

```text
- dropping database columns or tables
- replacing a data model
- deleting existing records
- changing IDs or ownership relationships
- rewriting migrations
- changing auth/session behavior
- changing infrastructure that affects availability
- removing user-visible workflows
```

Default rule:

```text
Destructive changes are not allowed unless explicitly authorized.
```

A LEAP Prompt should state:

```text
Destructive changes: allowed / not allowed / allowed only in these areas.
Rollback required: yes/no.
Data preservation required: yes/no.
Human approval required before migration: yes/no.
```

For obsolete repository artifacts, use the dependency, replacement-evidence, approval, and effective-status rules in [LEAP Repository Cleanup](repository-cleanup.md).

---

## Risk escalation rules

Escalate from Small Project Mode to Recon when:

```text
- source truth is unclear
- repo reality is unknown
- stale docs may affect the task
- multiple files or shared contracts are involved
- dependency contracts, provider APIs, or accepted versions may have drifted
- API/schema/auth/billing/AI behavior may change
- the work touches sensitive data
- validation is unclear
- a human decision is needed
```

Escalate from Recon to LEAP Charter when:

```text
- the target user is unclear
- the problem is unclear
- MVP boundary is missing
- non-goals are missing
- no-build alternatives have not been considered
- the feature changes product strategy
- the proposed work is a full product disguised as a feature
- docs need brownfield reconciliation before source truth is safe
```

---

## Risk decision output

A LEAP Recon or Prompt should summarize risk like this:

```text
## Risk Review

- Product risk: low / medium / high
- Source-truth risk: low / medium / high
- Architecture risk: low / medium / high
- Dependency contract risk: low / medium / high
- Data/security/privacy risk: low / medium / high
- AI behavior risk: low / medium / high
- UX risk: low / medium / high
- Operations risk: low / medium / high
- Public risk: low / medium / high
- Collaboration risk: low / medium / high
- Verification risk: low / medium / high

Required controls:
- <control 1>
- <control 2>

Human checkpoints:
- <checkpoint 1>
- <checkpoint 2>
```

Omit categories that do not apply. Do not pad with N/A.

---

## Practical rule

Risk does not automatically block work.

Unacknowledged risk blocks work.

LEAP can proceed when the risk is visible, accepted, bounded, and testable.
