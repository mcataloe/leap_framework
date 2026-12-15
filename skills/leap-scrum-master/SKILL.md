---
name: leap-scrum-master
description: Run LEAP Scrum Master on a tracker backlog (Jira, GitHub Issues, Linear, Azure Boards or similar). Use when the user asks to groom or refine stories, clean up a backlog by retiring or cancelling stale, duplicate or done tickets, or set priorities on tickets that have none. Grooming runs Discovery, then Pressure Test. Changes the tracker only after approval. Skip single tiny edits to one ticket.
---

# LEAP Scrum Master

This is a workflow Skill and the canonical home of LEAP Scrum Master, with three modes. Detail lives in [references/grooming.md](references/grooming.md), [references/backlog-cleanup.md](references/backlog-cleanup.md), [references/prioritization.md](references/prioritization.md) and [references/trackers.md](references/trackers.md). Load a reference when its mode runs.

The rules in this folder are enough to run every mode. Links leaving it are optional detail; if one cannot be loaded, say so and follow the rules here.

## Use when

- **Groom**: groom, refine or make ready a story, an epic's stories, or the top of the backlog.
- **Clean up**: clean up or prune a backlog, or find stale, duplicate, done or obsolete tickets.
- **Prioritize**: set or suggest priorities, or a run finds open tickets with no priority.

For a bare "groom the backlog", run Clean up, then Prioritize, then Groom the top unready items, so no effort goes into tickets that will be retired. Do not use for exploring a domain with no tickets (use `leap-discovery`), for checking the code behind a ticket (use `leap-recon`), or for running a sprint's delivery (use the orchestrator).

## Boundaries

- **Read first, write on approval.** Every mode is read-only until the user approves the exact set of changes. A request that says to apply the changes approves only the changes shown to the user in that run.
- **Never delete a ticket.** Retire or cancel it with a resolution, a link and a comment, so it can be reopened.
- **Never override the developer.** Do not change a priority, estimate, assignee, sprint or fix version a person set, or any status outside an approved cleanup row. When the evidence argues against their value, say so and leave it.
- **Protected tickets are never batched**: active sprint, recent activity, an open PR, a sensitive label, and the rest of the list in the cleanup reference. Flag them for a person.
- Never invent acceptance criteria, owners, dates, estimates or product rules. Mark them Needs Decision.
- A hard stop stays a stop. Under `No Gate` this Skill still proposes before it writes.

## Groom

1. **Discovery pass.** Read the story, its comments, history, links, parent and children, its dossier, and the code or PRs it names. Sweep every other approved source before forming a question: the conversation, project memory or companion, the repository and docs, and connected tools. Split what is left into Known / Assumed / Unknown / Contested / Needs Decision. Use the `leap-discovery` Skill when the runtime has it.
2. **Ask only what matters.** Ask a question only when a plausible answer would change scope, acceptance criteria, size, priority or readiness. Use the round format below.
3. **Draft the groomed story** from [references/grooming.md](references/grooming.md): problem and user, testable acceptance criteria, scope and non-goals, dependencies, risks and a split when it is too big.
4. **Pressure Test pass.** Challenge the draft: testable criteria, independent splits, the assumption that would make it wrong. Revise it on a material flaw. Return Ready, Revise, Split, Needs Decision, Needs Recon or Not worth doing (a cleanup candidate). Use the `leap-pressure-test` Skill when the runtime has it.
5. **Propose, then write.** Show the changes as a diff against the ticket. Keep the author's text. On approval, update the ticket and record the passes in the dossier.

## Clean up

Inventory the scope, classify every open ticket, and propose one batch. Retire a ticket whose need is already met or held elsewhere: done, duplicate, superseded. Cancel a ticket whose need is no longer wanted: obsolete, out of scope, won't do. Stale alone goes in the batch's Needs your call list, not the cancel list. After approval, re-read each ticket, skip any that changed, then link, comment and transition. Criteria and the batch format are in [references/backlog-cleanup.md](references/backlog-cleanup.md).

## Prioritize

Set a priority only where no person set one. A value equal to the tracker's default counts as unset only with evidence the tracker filled it in; otherwise treat it as set. Score impact, urgency and what each ticket blocks, map it to the project's own scale, and give a one-line reason. Comment on each priority you set that LEAP Scrum Master set it, so the developer can override it. Rubric in [references/prioritization.md](references/prioritization.md).

## Asking questions

- Open with `Round <n> of about <m>. Checked: <sources read>.` Revise `m` after each answer and say why it changed.
- At most five numbered questions per round. Give each neutral lettered options and a `Changes:` line. After the options, a `Recommended:` line, then a `Would reverse it:` line.
- Never ask what the sweep or an earlier answer settled. Zero questions is a valid round. If the user declines, state your assumptions and continue.
- Batch questions across tickets. Never ask the same question once per ticket.

Full format: [LEAP question rounds](../../docs/question-rounds.md).

## Output

One report per run: scope read, then per mode the proposed changes as a table, the questions that passed the gate, and what needs a person. After applying: what changed, what was skipped and why, and how to reverse it. Groomed stories record their Discovery, Pressure Test and decisions in the work item's [dossier](../../docs/work-item-dossier.md) when it has one, or when the story is groomed Ready and the project uses dossiers.

## Verification

State which queries, tickets and sources were read and which could not be reached. Re-read each changed ticket after writing and report any mismatch. Distinguish a confirmed Skill load from an assumed one.
