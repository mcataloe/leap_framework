# LEAP Discovery and Pressure Test

Use Discovery to **understand and define** a domain or problem before deciding whether or how to build. Use Pressure Test to **challenge a candidate hypothesis or design**. Both reuse the existing Charter Ideation Loop and Materiality Gate; neither is another mandatory lifecycle phase.

## Invocation

- "Run LEAP Discovery on our integration model."
- "Help me explore who owns application findings in this project."
- "LEAP Pressure Test: would canonical vulnerability IDs lose vendor semantics?"

## LEAP Discovery (non-mutating by default)

1. Preserve the user's initial words and project scope. Run an **evidence sweep** before forming any question: use everything already at your disposal and approved for the task. That includes the conversation so far and earlier answers, decisions and handoffs, project memory or the [project companion](leap_project_setup.md#onboard-with-a-project-companion), the repository and its docs, the tracker, connected tools, and current external sources when the facts can change and the project allows them. Record what each source settled. Do not guess about what you did not read.
2. Explore the actors, goals, domain language, boundaries, entity relationships, workflows, exceptional cases, user experience and possible solution space.
3. Separate Known / Assumed / Unknown / Contested / Needs Decision. Ask short, cohesive rounds of useful domain questions in the [LEAP question rounds](../question-rounds.md) format: at most five per round, with a round estimate that you revise after each answer. Fewer is fine, and there is no minimum. The questions may broaden understanding rather than unblock coding; do not force an artificial minimum number of rounds.
4. Apply the [Materiality Gate](../materiality-gate.md) to every question before asking it: inspect approved sources, classify, then ask, assume and disclose, or stop, and re-evaluate after each answer. Ask only questions whose answers could change scope, risk, the recommendation or the next action. Every question must be **non-duplicative**: never ask what the evidence sweep, an earlier answer or an earlier round already settled, and never ask two questions that resolve the same decision. Do not ask questions for their own sake: no polishing, confirmation, rapport or coverage questions. Zero questions is a valid round. No Gate never overrides a stop.
5. Run the [pre-return QA pass](#pre-return-qa-pass) on every question round and on the final brief before returning it.
6. End when the user has enough domain definition to choose a next step or when additional questions stop changing the brief.
7. Deliver a concise Domain / Concept Brief: original intent; problem; actors; terminology; entities and relationships; workflows and exceptions; options; non-goals; constraints; known/assumed/unknown; candidate success event; recommended route.

Do not automatically create a repository file, Charter, Recon, architecture, or Prompt. Discovery can end with "no build justified".

### Presenting choices

Present every question round as [LEAP question rounds](../question-rounds.md#question-format) defines: a round header with the round number, the estimate and what the evidence sweep checked; numbered questions, each with a `Changes:` line and neutral lettered options; then one `Recommended:` line and one `Would reverse it:` line after each question's options, never before or among them.

### Pre-return QA pass

Before returning a question round or the final brief, check it against this list and fix anything that fails. If a check cannot be completed, say so in the output instead of implying it passed.

1. **Evidence:** every claim about current state cites its source or is marked assumed or unknown. Nothing claims a source was read that was not.
2. **Materiality:** each question passed the Materiality Gate. Discoverable items were inspected rather than asked, consequential assumptions are disclosed, and hard stops are stated.
3. **Non-duplication:** no question repeats something the evidence sweep, an earlier answer or an earlier round settled, and no two questions decide the same thing.
4. **Choices:** the round follows [Presenting choices](#presenting-choices), including the round header and estimate, and holds no more than five questions.
5. **Separation:** Known, Assumed, Unknown, Contested and Needs Decision stay distinct.
6. **Boundaries:** nothing was changed, and no approval, owner, date or decision was invented.
7. **Brief (final round only):** each element in step 7 is present or omitted because it does not apply.

This self-check does not replace an independent review where one is required; see [Agent execution roles](../agent-execution-roles.md).

## LEAP Pressure Test (non-mutating by default)

1. State the specific hypothesis/proposal and baseline assumptions.
2. Examine benefits, weak points, edge cases, competing alternatives, reversibility, cost and operational implications.
3. Define the strongest falsifier and what new evidence would change the conclusion.
4. When project implementation evidence is required, route to focused Recon instead of asserting speculation as repo fact.
5. Return a disposition: proceed, revise, investigate with Recon, defer, or reject, with relevant assumptions and confidence.

Pressure Test can occur inside Discovery, Charter or Recon without changing the workflow name or requiring another approval cycle.

## Inside Recon

[LEAP Recon](../../skills/leap-recon/references/standard.md#embedded-discovery-and-pressure-test) runs both procedures as embedded passes: a Discovery pass, scoped to the Recon target, before it asks any clarification question, and a Pressure Test of its recommended approach before its gate decision. A standalone Discovery or Pressure Test before Recon stays optional.

## Native Skills

The [`leap-discovery`](../../skills/leap-discovery/SKILL.md) and [`leap-pressure-test`](../../skills/leap-pressure-test/SKILL.md) Skills package these procedures for Codex and Claude Code. This page stays the canonical definition.

See [Semantic Workflow Routing](../semantic-routing.md), [Charter](../leap-charter.md), and [Materiality Gate](../materiality-gate.md).
