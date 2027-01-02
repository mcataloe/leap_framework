<!--
LEAP_DOC_METADATA:
  audience: user, maintainer, agent
  doc_type: canonical-reference
  authority: canonical
  applies_to: leap-framework
END_LEAP_DOC_METADATA
-->

# LEAP Work Item Dossier

A dossier is one document per unit of work, such as a Jira ticket or a GitHub issue. It tells the next engineer or AI assistant what the background is, what was figured out, what was decided and why, what was done, where the work stopped and what is left, so they can pick it up without asking. It is plain Markdown, so any assistant can read it: Claude, ChatGPT, Claude Code or Codex.

Use the [dossier template](../templates/leap-work-item-dossier-template.md). A tiny, obvious change needs no dossier.

## Name

Name the dossier and the work item's Git branch the same way:

```text
<ISSUE-KEY>-<two-or-three-word-slug>
```

- `ISSUE-KEY` is the tracker's key, exactly as the tracker writes it, for example `PROJ-123` or `GH-41`.
- The slug is two or three lowercase words for the functionality, joined by hyphens, for example `session-expiry-rules`.
- The dossier file is `<ISSUE-KEY>-<slug>.md`. The branch is `<ISSUE-KEY>-<slug>`. When the repository's branch rules require a prefix, add it in front (`feature/PROJ-123-session-expiry-rules`) and keep the rest unchanged.
- Keep the name once it is used. If the scope changes, record the change in the dossier instead of renaming it.

## Where it lives

The dossier is kept locally and remotely: commit it and push it. A dossier only on one machine is not durable.

1. In the developer's [companion repository](../templates/leap-companion-repo-template.md), at `dossiers/<ISSUE-KEY>-<slug>.md`. The [orchestrator pattern](agent-orchestration.md#companion-storage) requires this.
2. Otherwise, for work without an orchestrator, wherever the project keeps work item notes outside its repositories, such as the tracker or a wiki.

Never put it in the project's repositories while the work is in progress. After the work is closed out, the project may keep a [closeout record](agent-orchestration.md#closeout-record) of it there.

Link the dossier from the tracker item and the PR description where their readers can open it. Where they cannot, because the companion is private, put a short summary there instead.

## What it holds

| Section | Holds | Written by |
|---|---|---|
| Resume here | Status, where the work stopped, the next safe action and who takes it, open blockers and approvals | Whoever touched it last, every time |
| Background | Why the work exists, the request in its owner's words, links to the tracker and sources | Architect, at the start |
| Discovery | What the evidence sweep settled, Known / Assumed / Unknown / Contested / Needs Decision, and each question round with its answers. This is where every answer is recorded | Architect, or whoever runs Discovery or Recon; the orchestrator records answers |
| Pressure Test | The proposal tested, the strongest challenges, the falsifier and the disposition | Whoever runs the Pressure Test |
| Decisions | Date, decision, who decided, link to the authoritative record, and what would reverse it | Anyone, when a decision is made |
| Role notes | Architect, implementor and each reviewer, each in their own subsection, with Plan, Do and Check notes, and the implementor's and reviewer's [`Checked` line](risk-taxonomy.md#record-the-check) | Each role, in its own subsection only |
| Work done | Commits, PRs and changed areas | Implementor |
| Checks | Checks run with command, the commit they ran on and result; checks not run, with why and the risk | Implementor and reviewers |
| Resources | What this work item created outside the repository's history, and what became of it ([Resources](#resources)) | Whoever creates or removes it |
| Pain points | What was slow, confusing or broken, and every [lesson](#lessons) learned from it | Anyone |
| Handoff log | Date, from, to, assistant or tool, and the revision handed over | Whoever hands over |

The dossier contains the [minimum durable handoff](agent-execution-roles.md#minimum-durable-handoff) fields, so it is the work item's handoff. A project that keeps handoffs elsewhere links that handoff from the dossier instead of copying it.

## Rules

- **Link, do not copy.** Tracker items, PRs, decision records, contracts and Recon outputs stay authoritative where they live. The dossier links them and summarizes only what the next person needs.
- **Append, do not rewrite.** Add dated entries. Correct a wrong entry by adding a correction that names it. "Resume here" is the one section you replace.
- **Each role writes its own notes.** A reviewer never edits the implementor's notes; it adds its own.
- **Every role reads it.** A role starting work reads the earlier roles' notes, "Resume here", the Decisions and its approved lessons, and builds on them. The reviewer reads the implementor's notes only after its first pass on the diff and the criteria ([Reviewer independence](agent-execution-roles.md#what-peers-can-settle)).
- **Update before stopping.** Before any session ends or work passes to another role or assistant, update "Resume here" and add a handoff log entry.
- **Check before resuming.** A new reader runs the [stale-handoff check](agent-execution-roles.md#changes-failures-and-stale-handoffs): compare the recorded revision and decisions with the current branch, tracker and base branch before acting.
- **No secrets and no private detail.** No credentials, tokens, customer data or personal information. Follow the project's data-handling rules.
- **Not approval.** Nothing in a dossier grants permission. Approvals come from the user or the owner the repository names.
- **No contradictions.** In a companion repository, `python3 .leap/framework/scripts/setup_repos.py check` warns when a dossier contradicts itself, for example done with a failed verification. Read the source and correct the wrong statement; do not edit a field only to silence the warning.

## Resources

List each branch, worktree or clone, local instance, container, database, server, browser session and temporary folder when you create it, not at the end. Give its exact name or path, and how to remove it. Do not list shared resources that were there before.

After the work lands, [Closeout](agent-orchestration.md#closeout) goes through this list and records each entry as removed, or kept with the reason and who acts next.

## Lessons

Write each lesson as one list item under "Pain points":

```text
- <date> [<role>] <what happened> — lesson: <what to do instead> — evidence: <command, commit or link>
```

Record every lesson that has evidence and would change what the next agent does. Zero is a valid number, and there is no upper limit. Before adding one, check whether this dossier already has it; if so, add the new evidence to that item. A lesson is not a rule until a person approves it. How lessons are shared: [Lessons between work items](agent-execution-roles.md#lessons-between-work-items).

## With other LEAP workflows

- [Recon](../skills/leap-recon/references/standard.md) records its embedded Discovery and Pressure Test passes and its gate decision in the dossier, and links its full output.
- In the [orchestrator pattern](agent-orchestration.md), the dossier is the work item's durable state. The orchestrator opens it from the template at intake, and each role updates it before returning its handoff.
- [Validation](../prompts/leap-validation-standard.md) records the verification state and follow-ups in "Resume here" and "Checks".
