# LEAP Discovery and Pressure Test

Use Discovery to **understand and define** a domain or problem before deciding whether or how to build. Use Pressure Test to **challenge a candidate hypothesis or design**. Both reuse the existing Charter Ideation Loop and Materiality Gate; neither is another mandatory lifecycle phase.

## Invocation

- "Run LEAP Discovery on our integration model."
- "Help me explore who owns application findings in this project."
- "LEAP Pressure Test: would canonical vulnerability IDs lose vendor semantics?"

## LEAP Discovery (non-mutating by default)

1. Preserve the user's initial words and project scope. Inspect already accessible domain and repository evidence without guessing.
2. Explore the actors, goals, domain language, boundaries, entity relationships, workflows, exceptional cases, user experience and possible solution space.
3. Separate Known / Assumed / Unknown / Contested / Needs Decision. Use [Working through questions](../questions.md) for useful domain questions. Their answers may broaden understanding or change the brief and its next step.
4. Apply the [Materiality Gate](../materiality-gate.md) to every question before asking it: inspect approved sources, classify, then ask, assume and disclose, or stop, and re-evaluate after each answer. Ask only questions whose answers could change scope, risk, the recommendation or the next action; do not ask polishing questions. No Gate never overrides a stop.
5. Use the [question check](../questions.md#check-before-sending) before sending questions. Run the [pre-return QA pass](#pre-return-qa-pass) on the final brief.
6. End when the user has enough domain definition to choose a next step or when additional questions stop changing the brief.
7. Deliver a concise Domain / Concept Brief: original intent; problem; actors; terminology; entities and relationships; workflows and exceptions; options; non-goals; constraints; known/assumed/unknown; candidate success event; recommended route.

Do not automatically create a repository file, Charter, Recon, architecture, or Prompt. Discovery can end with "no build justified".

### Presenting choices

Use the shared [choice format](../questions.md#presenting-choices).

### Pre-return QA pass

Use the shared [question check](../questions.md#check-before-sending) for each question round. Before returning the final brief, fix anything that fails the checks below and state any check that could not be completed.

1. **Evidence:** every claim about current state cites its source or is marked assumed or unknown. Nothing claims a source was read that was not.
2. **Materiality:** disclose consequential assumptions and state hard stops.
3. **Separation:** Known, Assumed, Unknown, Contested and Needs Decision stay distinct.
4. **Boundaries:** confirm the read-only scope and verify any approval, owner, date or decision stated in the brief.
5. **Brief:** each element in step 7 is present or omitted because it does not apply.

This self-check does not replace an independent review where one is required. See [Agent execution roles](../agent-execution-roles.md).

## LEAP Pressure Test (non-mutating by default)

1. State the specific hypothesis/proposal and baseline assumptions.
2. Examine benefits, weak points, edge cases, competing alternatives, reversibility, cost and operational implications.
3. Define the strongest falsifier and what new evidence would change the conclusion.
4. When project implementation evidence is required, route to focused Recon instead of asserting speculation as repo fact.
5. Return a disposition: proceed, revise, investigate with Recon, defer, or reject, with relevant assumptions and confidence.

Pressure Test can occur inside Discovery or Charter without changing the workflow name or requiring another approval cycle.

See [Semantic Workflow Routing](../semantic-routing.md), [Charter](../leap-charter.md), and [Materiality Gate](../materiality-gate.md).
