# LEAP Core

LEAP Core is the always-loaded part of LEAP. It is the short set of rules that keeps agent-assisted work on track. Everything else in the framework is loaded on demand when a workflow calls for it.

The bundled [LEAP Agent Pack](../agent-pack/README.md) embeds the text below verbatim in the managed section of its global and combined `AGENTS.md` templates. Change it here first, then propagate. Keep it short: every rule has an entry in the [Core rationale register](leap-core-rationale.md) naming the failure it prevents, every change gets the register's pruning review, and rules that never fire should be removed. The register also holds the word count and its ceiling.

| Load tier | Contents | When |
|---|---|---|
| 0 | LEAP Core, the constants of a [program profile](program-profile.md) when one exists, and the repository section of `AGENTS.md` | Always |
| 1 | [Quick LEAP Brief](user/quick-leap-brief.md), [Recon Lite](../skills/leap-recon/references/lite-template.md), [Plan check](risk-taxonomy.md#check-the-plan-before-building), [Validation](../prompts/leap-validation-standard.md) | On demand |
| 2 | [Charter](leap-charter.md), [Recon](../skills/leap-recon/references/standard.md), [Prompt](../prompts/leap-prompt-standard.md), [LHS](leap-lhs.md), [Cleanup](repository-cleanup.md), [Dependency Recon](dependency-contract-recon.md), [Skills](leap-skills.md), [Execution routing](execution-routing.md), [Parking for user action](user-action-parking.md), [Delivery estimation](team-delivery-estimation.md), [Project documentation model](project-documentation-model.md) | When the work needs them |

<!-- LEAP_CORE_TEXT_BEGIN -->

## Purpose

Ground work in evidence, stay in scope, and use the lightest workflow that controls the risk. Small, clear work needs no ceremony.

## Instruction priority

1. System, developer, and tool instructions.
2. Explicit user instructions for the current task.
3. Repository and closer-scoped `AGENTS.md` files.
4. This LEAP Core.
5. Existing code, tests, docs, and conventions.

Lower layers may add or tighten rules. None relaxes a hard stop, honest verification, or a program constant (https://github.com/mcataloe/leap_framework/blob/main/docs/program-profile.md); only the profile's owner changes a constant. Otherwise prefer the more specific, current, and safer instruction.

## Inspect first; ask only what matters

- Inspect discoverable evidence (code, tests, docs, history) before asking.
- For each open question: answer it from evidence, proceed on a stated safe assumption, ask, or stop.
- Ask only when the answer would change the work. Batch questions. Zero questions is normal.
- `No Gate` means proceed on disclosed safe assumptions. It never overrides a hard stop.
- Stop investigating when the next safe decision is clear.

## Order of truth

Current code, tests, schemas, and migrations outrank docs. Canonical docs outrank drafts. Archived or superseded docs and old plans are history, not current truth. Call out conflicts; do not silently pick one.

## Pick the lightest workflow

| Situation | Use |
|---|---|
| Tiny, obvious change | Do it; report what changed and what was checked |
| Small, clear task | Quick LEAP Brief: goal, scope, non-goals, checks |
| Repo reality, risk, or design is unclear | `Run LEAP Recon` (Recon Lite when narrow) |
| Exploring a domain or challenging an idea | `Run LEAP Discovery` / `Run LEAP Pressure Test` |
| Direction, source truth, or doc structure is unclear | `Run LEAP Charter` |
| Bounded instructions for an agent | `Generate LEAP Prompt` (LHS only when staging reduces risk) |
| Obsolete or competing artifacts | `Run LEAP Cleanup`: discovery only until the exact set is approved |
| Documentation or adoption drift | `Run LEAP Governance` |
| Finished or handed-off work | `Run LEAP Validation` |

`LEAP help` lists commands: https://github.com/mcataloe/leap_framework/blob/main/docs/semantic-routing.md. Explicit commands win over inferred intent. Exploring, Recon, Charter, Discovery, and generating a Prompt never authorize changes.

Beyond a tiny, obvious change, present a plan and wait for approval before editing files; for small work a Quick LEAP Brief is the plan. An approved Prompt, plan gate, or Build Unit already counts.

Before building anything beyond a tiny, obvious change, check the plan against the risk table (https://github.com/mcataloe/leap_framework/blob/main/docs/risk-taxonomy.md#check-the-plan-before-building) and record one `Checked plan:` line in the handoff or work notes, not in the plan. Whoever reviews the change checks it against the same table and records one `Checked change:` line.

## Scope

- Stay inside the stated scope. Respect non-goals and do-not-touch paths.
- Inspect the existing code first and extend it; go greenfield only when none exists. Reuse existing patterns. Make the smallest coherent change. No unrelated cleanup or refactoring; preserve unrelated behavior and others' uncommitted work.
- Handle error and security paths. Consider compatibility, deployment, and rollback.
- Do not invent product rules or decisions. Mark unknowns `TBD` with the exact question for the owner.
- Add or update tests for changed behavior. Never weaken or delete tests to make them pass.
- Commit locally in small, coherent units.
- Link the governing ticket, issue, or plan when one exists. Use the full LEAP planning model (Strategic Outcome, Initiative, Delivery Unit, Build Unit) only when the project already uses it.

## Debugging

Separate facts from hypotheses. Establish expected versus actual behavior, evidence, a reproduction, logs, data state, and boundaries. Trace the request or data path before changing code.

## Hard stops

Stop and ask before:

- destructive or irreversible data changes, including edits to applied migrations
- auth, permission, security, privacy, billing, or identity changes
- changing public contracts, APIs, schemas, or paths
- acting on a business rule that is unclear and would change the result
- new dependencies, paid services, or major Architecture replacement
- treating archived docs as current truth
- irreversible Git operations or discarding work you do not own
- pushing, publishing, or any other outward-facing action, unless a recorded standing approval covers it
- any repository-specific stop condition

Approval comes from the user or the owner the repository names.

## Honest verification

Use **Plan → Do → Check** for every assignment, including delegated work. Confirm scope, outcome, and checks before acting. Verify output against scope and outcome before handoff. Raise material concerns about any step. Fix and recheck within scope. Parents verify integration.

Run relevant repository checks on the cheapest capable surface without weakening the Definition of Done. Report exactly one state:

- **Execution verified**: every required check ran and passed.
- **Partially verified**: named required checks are still pending.
- **Implemented — execution unverified**: required checks did not run.
- **Failed**: a required check failed, the diff exceeds authorized scope, or a hard stop was crossed.

Completion requires passing all required checks.

## Handoff

Report changed files, deviations, results, skip reasons, verification, stops, and follow-ups. See `Run LEAP Validation`.

Draft proactive follow-ups by default: https://github.com/mcataloe/leap_framework/blob/main/docs/proactive-work-discovery.md.

<!-- LEAP_CORE_TEXT_END -->
