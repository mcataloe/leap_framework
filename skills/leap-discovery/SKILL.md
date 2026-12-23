---
name: leap-discovery
description: Run LEAP Discovery. Use to understand a domain, problem, actors, workflows or possible solutions before deciding whether or how to build, and as the embedded Discovery pass inside LEAP Recon before any clarification question. Sweeps all approved evidence first, then asks only material, non-duplicative questions. Skip tiny obvious tasks.
---

# LEAP Discovery

Canonical procedure: [LEAP Discovery](../../docs/user/leap-discovery.md#leap-discovery-non-mutating-by-default). Clarification rules: [Materiality Gate](../../docs/materiality-gate.md). This Skill packages that procedure. Where they differ, the canonical documents win. If they cannot be loaded, say so and follow the rules below.

## Use when

- The user asks for LEAP Discovery, or to explore or define a domain, problem or design before a concrete proposal exists.
- LEAP Recon or Charter needs its Discovery pass before asking the user anything. Inside Recon, scope the pass to the Recon target.

Do not use for tiny obvious tasks, for weighing a concrete proposal (use `leap-pressure-test`), or as permission to build.

## Boundaries

- Non-mutating. Do not create files, Charters, Recon, architecture or Prompts unless separately authorized.
- Never invent a product rule, owner, date, approval or decision. Mark it Unknown or Needs Decision.
- A hard stop stays a stop, including under `No Gate`.

## Procedure

1. **Preserve intent.** Keep the user's words and the project scope.
2. **Evidence sweep first.** Before forming any question, use everything already at your disposal and approved for the task: the conversation and earlier answers, decisions and handoffs, project memory or companion, the repository and its docs, the tracker, connected tools, and current external sources when the facts can change and the project allows them. Record what each source settled. Never claim a source was read when it was not.
3. **Explore.** Cover actors, goals, domain language, boundaries, entities and relationships, workflows, exceptions, user experience and the solution space.
4. **Separate.** Known / Assumed / Unknown / Contested / Needs Decision.
5. **Gate every question.** For each remaining item, check for a hard stop first. Inspect what is discoverable. Then ask, assume and disclose, or defer. Ask only when a plausible answer could change scope, risk, the recommendation or the next action.
6. **No duplicate or performative questions.** Never ask what the sweep, an earlier answer or an earlier round settled. Never ask two questions that decide the same thing. No polishing, confirmation, rapport or coverage questions. Zero questions is a valid round.
7. **Present a question round.** Follow [references/question-format.md](references/question-format.md) for the header, five-question limit, format and option test. List only options an informed owner could really pick. If one course is left, assume and disclose it, or request approval when it needs it. Use the open-ended format when the evidence offers no grounded options for a ready decision. Revise the round estimate after each answer. [LEAP question rounds](../../docs/question-rounds.md) has the full rules.
8. **QA before returning.** Run the [pre-return QA pass](../../docs/user/leap-discovery.md#pre-return-qa-pass) on every round and on the final brief: evidence, materiality, non-duplication, choices, separation, boundaries, completeness. Report any check you could not complete.
9. **Re-evaluate** after each answer, only for what remains or is newly exposed. Stop when more answers would not change the brief.

## Output

- Standalone: a Domain / Concept Brief with original intent, problem, actors, terminology, entities and relationships, workflows and exceptions, options, non-goals, constraints, Known / Assumed / Unknown, candidate success event and recommended route. "No build justified" is a valid ending.
- Inside Recon: what the sweep settled, the Known / Assumed / Unknown / Contested / Needs Decision split, and only the questions that passed steps 5 to 8. These go in Recon sections 4 and 23.

## Verification

State which sources the sweep actually read, and which approved sources it could not reach. Distinguish a confirmed Skill load from an assumed one.
