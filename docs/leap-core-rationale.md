<!--
LEAP_DOC_METADATA:
  audience: maintainer, agent
  doc_type: reference
  authority: canonical
  applies_to: leap-framework
END_LEAP_DOC_METADATA
-->

# LEAP Core rationale register

[LEAP Core](leap-core.md) is loaded into every request in every project that adopts LEAP, so each of its rules has to earn its place. This register records, for every rule, the failure it prevents and the evidence for it. It replaces a fixed word cap as the main control: the checker enforces the register, a review judges whether each rule still earns its place, and the word ceiling is only a backstop.

For rules already in Core before this register (0.22.1), *Prevents* is read from the rule's wording and the CHANGELOG, and *Evidence* is `not recorded` unless the CHANGELOG records the failure or the rule's origin. *Wording since* is the first commit with the rule's current opening words.

## Size

- Core words: 816
- Ceiling: 1000 words, set by the repository owner on 2027-01-01

The Core word count is the count `tests/check_framework.py` reports, and it must match: words and numbers, not Markdown markup or comments, so `wc` gives a higher figure. Changing the count is a normal part of any Core change, so growth shows in the diff next to the entries that justify it. Going over the ceiling needs the owner's approval, given on the change itself; the ceiling line then names who set it and the date. `agent-pack/scripts/check_pack.py` carries the same ceiling, because the pack's check runs without the framework, and the framework check fails when they differ.

## Reviewing a Core change

Every change to the text between the LEAP Core markers includes, in the same change:

1. **The register, updated.** An entry for each new rule, each changed rule's entry re-read, entries for removed rules deleted, and the Core word count set to the new count. The framework check fails when a rule has no entry, an entry's rule no longer exists, or the count is wrong.
2. **An independent pruning review.** A reviewer, a person or an agent in a fresh session, gets only the new Core text, this register, the diff, and the load-tier table in [LEAP Core](leap-core.md) so a move can name its target, not the author's reasoning. For every rule, not only the changed ones, it returns one verdict: keep, cut, merge (with which rule), move (to which on-demand document), or shorten (with the shorter wording). It also names rules whose evidence is `not recorded` and rules that overlap. The pull request records the verdicts, or the commit message or handoff where a change lands without one, and the author accepts or answers each one.
3. **The owner's approval** when the change goes over the ceiling.

## Evidence that a rule fires

A rule that never fires costs every session and prevents nothing. [LEAP Dream](leap-dream.md) notes sessions where a Core rule was applied, broken, or got in the way, as LEAP proposals whose statement starts with `LEAP Core:` and names the rule's section. When the maintainer accepts one, they update that rule's *Seen* line, which keeps a separate count for each of the three and the latest date: `applied n, broken n, in the way n (date)`. Broken and in the way point in opposite directions, so they are never added together. A pruning review proposes cutting a rule with no recorded evidence and no sightings; the owner decides. Two exceptions: a hard stop, which can work by the action never being attempted, and any rule still at *not yet measured*, since that means LEAP Dream hasn't run where the rule is used.

## Register

Each entry names a rule by the opening words of its bullet, paragraph, numbered list or table, in the form `- Rule: "<opening words>"`. An entry can name several rules that share one reason. Every rule in Core matches exactly one entry.

### Purpose

- Rule: "Ground work in evidence"
- Prevents: Work that isn't grounded in evidence, drifts out of scope, or carries more process than its risk needs.
- Evidence: The goal recorded when Core was introduced: keep teams on track with sufficient guardrails and without ceremony (CHANGELOG 0.2.0).
- Wording since: 2026-12-12 (f970d14)
- Seen: not yet measured

### Instruction order

- Rule: "System, developer, and tool instructions."
- Prevents: Conflicts between instruction sources resolved differently from one session to the next.
- Evidence: not recorded
- Wording since: 2026-11-19 (5151191)
- Seen: not yet measured

### No lower layer relaxes a hard stop

- Rule: "Lower layers may add or tighten rules."
- Prevents: A closer-scoped file weakening a hard stop or a program-wide requirement by being more specific.
- Evidence: CHANGELOG 0.2.0: the earlier "prefer the more specific" tie-break allowed exactly this.
- Wording since: 2026-12-06 (37c1f79)
- Seen: not yet measured

### Inspect before asking

- Rule: "Inspect discoverable evidence"
- Prevents: Asking the user what the code, tests, docs or history already answer.
- Evidence: not recorded
- Wording since: 2026-11-19 (5151191)
- Seen: not yet measured

### Four outcomes for an open question

- Rule: "For each open question:"
- Prevents: Treating every open question as something to ask.
- Evidence: not recorded
- Wording since: 2026-11-19 (5151191)
- Seen: not yet measured

### Ask only what changes the work

- Rule: "Ask only when the answer would change the work."
- Prevents: Floods of questions, and questions sent one at a time.
- Evidence: not recorded
- Wording since: 2026-11-19 (5151191)
- Seen: not yet measured

### No Gate

- Rule: "`No Gate` means proceed"
- Prevents: "No Gate" read as permission to cross a hard stop.
- Evidence: not recorded
- Wording since: 2026-11-19 (5151191)
- Seen: not yet measured

### Stop investigating

- Rule: "Stop investigating when"
- Prevents: Open-ended investigation after the next safe decision is already clear.
- Evidence: not recorded
- Wording since: 2026-11-19 (5151191)
- Seen: not yet measured

### Order of truth

- Rule: "Current code, tests, schemas, and migrations outrank docs."
- Prevents: Acting on stale docs or old plans, or silently picking one side of a conflict.
- Evidence: not recorded
- Wording since: 2026-11-19 (5151191)
- Seen: not yet measured

### Workflow chooser

- Rule: "| Situation | Use |"
- Prevents: Heavy workflows on small work, and no Recon or Charter where the risk or direction is unclear.
- Evidence: not recorded
- Wording since: 2026-11-19 (5151191)
- Seen: not yet measured

### Explicit commands

- Rule: "`LEAP help` lists commands:"
- Prevents: Inferred intent overriding an explicit command, and exploration taken as permission to change things.
- Evidence: not recorded
- Wording since: 2026-11-19 (5151191)
- Seen: not yet measured

### Plan first

- Rule: "Beyond a tiny, obvious change"
- Prevents: Edits the owner never agreed to, and the rework they cause.
- Evidence: The owner's standing rule in personal operating instructions, moved into Core on 2026-12-31 (0.23.0); incidents not recorded.
- Wording since: 2026-12-31 (0.23.0)
- Seen: not yet measured

### Check the plan

- Rule: "Before building anything beyond a tiny"
- Prevents: Plans built with a gap nobody looked for, and no record of whether anyone looked.
- Evidence: Dedicated reviewers on two models found 81% and 77% of planted gaps with the risk table, 75% and 72% when asked only who the work affects, and 67% and 58% without either ([trials](../tests/plan-check-trials.md)). The gaps were chosen with the table in view. An implementor about to build, one agent checking its own plan, and a reviewer using the table on a finished change were not tested. It is in Core because no document Core linked to in 0.24.0 mentions the check.
- Wording since: 2027-01-02 (0.25.0)
- Seen: not yet measured

### Stay in scope

- Rule: "Stay inside the stated scope."
- Prevents: Changes outside the agreed scope or in do-not-touch paths.
- Evidence: not recorded
- Wording since: 2026-11-19 (5151191)
- Seen: not yet measured

### Extend, smallest change, preserve others' work

- Rule: "Inspect the existing code first"
- Prevents: A brownfield task treated as greenfield, changes larger than needed, unrelated cleanup or refactoring, and lost uncommitted work in a shared tree.
- Evidence: Extending and no unrelated cleanup: restored from the earlier global AGENTS.md (CHANGELOG 0.2.0). Inspecting first, the smallest change and preserving others' work: The owner's standing rule in personal operating instructions, moved into Core on 2026-12-31 (0.23.0); incidents not recorded.
- Wording since: 2026-12-31 (0.23.0)
- Seen: not yet measured

### Error paths, compatibility, rollback

- Rule: "Handle error and security paths."
- Prevents: Changes that only work on the happy path, and releases that can't be backed out.
- Evidence: The owner's standing rule in personal operating instructions, moved into Core on 2026-12-31 (0.23.0); incidents not recorded.
- Wording since: 2026-12-31 (0.23.0)
- Seen: not yet measured

### Don't invent product rules

- Rule: "Do not invent product rules"
- Prevents: Product rules or decisions made up by an agent.
- Evidence: not recorded
- Wording since: 2026-11-19 (5151191)
- Seen: not yet measured

### Tests

- Rule: "Add or update tests for changed behavior."
- Prevents: Behavior changes without tests, and tests weakened to make them pass.
- Evidence: Restored from the earlier global AGENTS.md (CHANGELOG 0.2.0); the failure behind it is not recorded.
- Wording since: 2026-11-20 (0e7cb7b)
- Seen: not yet measured

### Small local commits

- Rule: "Commit locally in small, coherent units."
- Prevents: Large commits that can't be reviewed or reverted on their own.
- Evidence: The owner's standing rule in personal operating instructions, moved into Core on 2026-12-31 (0.23.0); incidents not recorded.
- Wording since: 2026-12-31 (0.23.0)
- Seen: not yet measured

### Link the governing item

- Rule: "Link the governing ticket"
- Prevents: Work that can't be traced to its ticket or plan, and the full planning model forced on projects that don't use it.
- Evidence: not recorded
- Wording since: 2026-11-19 (5151191)
- Seen: not yet measured

### Debugging

- Rule: "Separate facts from hypotheses."
- Prevents: Guessed fixes that treat a symptom.
- Evidence: The owner's standing rule in personal operating instructions, moved into Core on 2026-12-31 (0.23.0); incidents not recorded.
- Wording since: 2026-12-31 (0.23.0)
- Seen: not yet measured

### Who approves a hard stop

- Rule: "Stop and ask before:"
- Rule: "Approval comes from the user"
- Prevents: Asking the wrong person, or no one, before a hard stop.
- Evidence: not recorded
- Wording since: 2026-11-19 (5151191)
- Seen: not yet measured

### Data changes

- Rule: "destructive or irreversible data changes"
- Prevents: Data loss, and edits to migrations that have already run.
- Evidence: not recorded
- Wording since: 2026-11-19 (5151191)
- Seen: not yet measured

### Security and identity

- Rule: "auth, permission, security, privacy"
- Prevents: Unreviewed changes to access control, security, privacy, billing or identity.
- Evidence: not recorded
- Wording since: 2026-11-19 (5151191)
- Seen: not yet measured

### Public contracts

- Rule: "changing public contracts"
- Prevents: Consumers broken by a change that wasn't meant to break them.
- Evidence: Restored from the earlier global AGENTS.md and widened from breaking to changing (CHANGELOG 0.2.0).
- Wording since: 2026-11-20 (0e7cb7b)
- Seen: not yet measured

### Unclear business rules

- Rule: "acting on a business rule that is unclear"
- Prevents: Results built on a guessed business rule.
- Evidence: Restored from the earlier global AGENTS.md (CHANGELOG 0.2.0); the failure behind it is not recorded.
- Wording since: 2026-11-20 (0e7cb7b)
- Seen: not yet measured

### Dependencies and architecture

- Rule: "new dependencies, paid services"
- Prevents: Cost, licence and supply-chain exposure, and architecture replaced without a decision.
- Evidence: not recorded
- Wording since: 2026-11-19 (5151191)
- Seen: not yet measured

### Archived docs

- Rule: "treating archived docs as current truth"
- Prevents: Acting on superseded guidance.
- Evidence: not recorded
- Wording since: 2026-11-19 (5151191)
- Seen: not yet measured

### Git history and others' work

- Rule: "irreversible Git operations"
- Prevents: Lost history, and lost work that belongs to someone else.
- Evidence: not recorded
- Wording since: 2026-11-19 (5151191)
- Seen: not yet measured

### Outward-facing actions

- Rule: "pushing, publishing, or any other outward-facing action"
- Prevents: Publication nobody asked for. A recorded standing approval, such as a project's grant to push after a local landing, is an approval, not a lower layer relaxing the stop.
- Evidence: The owner's standing rule in personal operating instructions, moved into Core on 2026-12-31 (0.23.0); incidents not recorded.
- Wording since: 2026-12-31 (0.23.0)
- Seen: not yet measured

### Repository stop conditions

- Rule: "any repository-specific stop condition"
- Prevents: A project's own stop conditions skipped because Core doesn't list them.
- Evidence: not recorded
- Wording since: 2026-11-19 (5151191)
- Seen: not yet measured

### Plan, Do, Check

- Rule: "Use **Plan → Do → Check**"
- Prevents: Delegated or unchecked work handed on as done.
- Evidence: not recorded
- Wording since: 2026-12-12 (f970d14)
- Seen: not yet measured

### Checks and verification states

- Rule: "Run relevant repository checks"
- Rule: "**Execution verified**"
- Rule: "**Partially verified**"
- Rule: "**Implemented — execution unverified**"
- Rule: "**Failed**: a required check"
- Rule: "Completion requires passing"
- Prevents: Work reported as done or verified when required checks did not run or failed.
- Evidence: not recorded
- Wording since: 2026-12-12 (f970d14)
- Seen: not yet measured

### Handoff report

- Rule: "Report changed files, deviations"
- Prevents: Handoffs that hide deviations, skipped checks or stops.
- Evidence: not recorded
- Wording since: 2026-12-12 (f970d14)
- Seen: not yet measured

### Proactive follow-ups

- Rule: "Draft proactive follow-ups by default:"
- Prevents: Follow-up work noticed during a task and then lost.
- Evidence: not recorded
- Wording since: 2026-12-13 (7d2c4c9)
- Seen: not yet measured
