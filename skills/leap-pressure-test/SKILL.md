---
name: leap-pressure-test
description: Run LEAP Pressure Test. Use to challenge a concrete proposal, hypothesis or design and compare alternatives, including conceptual comparisons, and as the embedded Pressure Test pass inside LEAP Recon before its gate decision. Returns a disposition and the strongest consideration that would reverse it. Skip open-ended exploration and tiny tasks.
---

# LEAP Pressure Test

Canonical procedure: [LEAP Pressure Test](../../docs/user/leap-discovery.md#leap-pressure-test-non-mutating-by-default). This Skill packages that procedure. Where they differ, the canonical document wins. If it cannot be loaded, say so and follow the rules below.

## Use when

- The user asks for a LEAP Pressure Test, or to weigh a proposed approach's merits, tradeoffs or failure conditions, even in principle.
- LEAP Recon is about to recommend an approach, Build Unit boundaries or a build sequence. Run this pass before the gate decision.
- Discovery or Charter reaches a candidate decision worth challenging.

Do not use for open-ended exploration with no proposal (use `leap-discovery`), tiny obvious tasks, or as permission to build.

## Boundaries

- Non-mutating unless separately authorized.
- Do not present speculation as repository fact. When the challenge needs implementation evidence, use evidence Recon gathered or route to a focused Recon.
- Ask the user only material, non-duplicative questions, after inspecting approved sources. Use [references/question-format.md](references/question-format.md), including its option test. [LEAP question rounds](../../docs/question-rounds.md) has the full rules.
- A hard stop stays a stop, including under `No Gate`.

## Procedure

1. **State the proposal** and the baseline assumptions it rests on, citing their sources.
2. **Challenge it.** Examine benefits, weak points, edge cases, competing alternatives, reversibility, cost and operational impact.
3. **Find the falsifier.** Name the strongest consideration that would make the proposal fail, and the new evidence that would change the conclusion.
4. **Decide.** Return one disposition: proceed, revise, investigate with Recon, defer or reject, with the assumptions and your confidence.
5. **Inside Recon.** Revise the recommendation before the gate when you find a material flaw. Use the `Pressure Test Further` gate when the challenge needs work beyond the Recon's scope.

## Output

Proposal and assumptions; strongest challenges; alternatives considered; strongest falsifier; disposition, confidence and what would reverse it. Inside Recon, this opens section 24.

## Verification

Each material challenge cites evidence or is marked as an assumption. Distinguish a confirmed Skill load from an assumed one.
