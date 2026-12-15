---
name: leap-recon
description: Run LEAP Recon or Recon Lite. Use when the user runs LEAP Recon, or the LEAP navigator routes a request to it, to check repo reality, source truth, drift, dependencies, risk and Build Unit boundaries before any Prompt is generated. Runs embedded Discovery and Pressure Test passes and ends with a gate decision. Skip tiny obvious tasks.
---

# LEAP Recon

This is a workflow Skill: it is the canonical home of LEAP Recon. The full standard is [references/standard.md](references/standard.md). The request templates are [references/request-template.md](references/request-template.md) and [references/lite-template.md](references/lite-template.md). Load a reference when the step below needs its detail.

The rules in this folder are enough to run a Recon. Links that leave this folder point to optional Framework detail. If one cannot be loaded, say so and follow the rules here.

## Use when

- The user runs `LEAP Recon` or `LEAP Recon Lite`, or the `leap` navigator routes to Recon.
- Repo reality, source truth, risk or design is unclear before work is planned or a Prompt is generated.

Choose Recon Lite for a focused target. Use the full Recon for broad, high-risk, dependency-heavy, multi-repository or Brownfield work. Do not use for tiny obvious tasks, for open-ended exploration with no target (use `leap-discovery`), or for a purely conceptual comparison (use `leap-pressure-test`).

## Boundaries

- Non-mutating. Recon never authorizes changes. It may recommend baseline metadata but does not create it.
- Repo reality outranks docs when they conflict, unless a human decides otherwise. Call conflicts out.
- A hard stop stays a stop, including under `No Gate`. Sensitive areas (money, identity, privacy, data durability, legal exposure, user trust) stop and ask.
- A Skill selected during Recon never widens Build Unit scope, permissions or source-truth ownership.
- Do not generate the implementation Prompt unless explicitly requested and the gate decision allows it.

## Procedure

1. **Baseline Freshness Check.** Read AGENTS.md, baseline records, the source-truth entry point and the planning records the project uses. Rate the baseline: Fresh enough, Minor drift, Material drift or Unsafe source-truth conflict.
2. **Source-of-truth manifest.** Require or construct it. Treat Brownfield Charter outputs as valid inputs.
3. **Discovery pass, before any question.** Sweep every approved source at your disposal: the conversation and earlier answers, decisions and handoffs, project memory or companion, the repository and docs, the tracker, connected tools, and current external sources the project allows. Record what it settled. Split the rest into Known / Assumed / Unknown / Contested / Needs Decision. Use the `leap-discovery` Skill when the runtime has it.
4. **Materiality Gate.** For each remaining item: hard blocker, stop. Discoverable, inspect. Non-material, assume or defer. Material but safely assumable, assume and disclose. Material and needed now, ask. Under `No Gate`, ask becomes assume and disclose where safe.
5. **Inspect repo reality.** Cover branches, worktrees and PRs, the current implementation and tests, contracts and schemas, existing functionality, stale assumptions, and dependencies (Dependency & Contract Recon when relevant). Stop investigating when the next safe decision is clear.
6. **Plan the boundaries.** State how the target maps to LEAP. Generate Build Units only when they can be implemented, tested and reviewed independently. Then run the Capability / Skill Review, the risk review, human checkpoints and the execution routing review.
7. **Pressure Test pass, before the gate.** Challenge the recommended approach, Build Unit boundaries and build sequence. Name the strongest falsifier and the evidence that would reverse it. Return a disposition: proceed, revise, investigate further, defer or reject. Revise the recommendation when the pass finds a material flaw. Use the `leap-pressure-test` Skill when the runtime has it.
8. **Gate decision.** Pick one: Generate LEAP Prompt, Continue LEAP Charter, Pressure Test Further, Narrow Scope First, Needs Human Decision, Reconcile Docs First, Resolve Branch Drift First, Do Not Build Yet.

In Recon Lite, the Discovery and Pressure Test passes can be a few lines each, but neither is skipped.

## Asking questions

Ask only questions that passed steps 3 and 4. Never ask what the sweep or an earlier answer settled, two questions that decide the same thing, or a question for its own sake. Zero questions is a valid round.

Use one round format:

- Open with `Round <n> of about <m>. Checked: <sources read>.` Revise `m` after each answer and say why it changed.
- Ask at most five numbered questions per round. Give each one neutral lettered options and a `Changes:` line saying what its answer changes. After the options, add a `Recommended:` line and then a `Would reverse it:` line.
- Stop when more answers would not change the result. If the user declines, state your assumptions and continue.

## Output

Use the 24-section report in [references/standard.md](references/standard.md#required-output). Leave out sections with nothing material, and keep the numbering of the rest. Section 4 holds what the sweep settled and the five-way split. Section 23 holds only the questions that passed the gate, as a round. Section 24 opens with the Pressure Test disposition and the strongest consideration that would reverse it.

When the work item has a dossier, record both passes, the question rounds and the gate decision in it, and link the full Recon output.

## Verification

State which sources the sweep actually read and which approved sources it could not reach. Mark assumptions as assumptions. Distinguish a confirmed Skill or reference load from an assumed one.
