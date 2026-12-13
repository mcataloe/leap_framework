<!--
LEAP_DOC_METADATA:
  audience: user, maintainer, agent
  doc_type: reference
  authority: canonical
  applies_to: leap
END_LEAP_DOC_METADATA
-->

# Proactive Work Discovery

During an assigned LEAP task, use evidence encountered within the authorized scope to recommend work that matters to the project. Use the existing handoff for recommendations and drafts. This pilot runs during active work without a separate scan, scheduled process, or required project management integration.

## Project setting

Proactive recommendations are on by default. A project can set `proactive-recommendations: off` in its repository `AGENTS.md` to suppress unsolicited follow-up recommendations and drafts. Continue reporting current-task blockers, validation findings, and follow-ups required by the governing workflow. Use the project's designated work queue when configured and accessible. A project may use a project management tool, repository issues, or a planning document.

## Triage the finding

| Finding | Disposition |
|---|---|
| Required to complete the current assignment and within authorized scope | Handle it in the current work item and report the evidence there. |
| Material blocker or risk to the active assignment | Surface it promptly and apply the relevant stop or decision rule. |
| Verified adjacent defect, maintenance need, or independent opportunity | Recommend a follow-up at handoff when the impact warrants attention. For an uncertain opportunity, draft a specific investigation only when resolving it would matter to a project goal. |
| Speculative or immaterial observation | Omit it from the advisory handoff. |

Before drafting a new item, check relevant work records you are authorized to read, including applicable active branches, reviews, and handoffs. Link a matching work item and summarize the new evidence in the handoff. If the search is incomplete, state its limit and mark the draft as pending a duplicate check.

Propose relative priority when recent, relevant queue evidence is available. Identify comparable work and explain placement using project impact, urgency, and dependencies. Treat effort and readiness separately. With insufficient queue evidence, describe impact and urgency and leave relative placement open. The project's accepted priority, ownership, and status stay in its designated system of record.

## Draft in the existing handoff

Keep the draft proportional to the finding. Include a title, evidence and affected scope, desired outcome, acceptance criteria, validation approach, relevant links, and the priority rationale or open question. A draft for investigation should name the decision it would inform and the evidence needed.

The advisory pilot returns links or drafts through the existing handoff. It provides no authority to create or update a work item, assign it, change a queue or approved intake list, or begin the proposed work. Any such action follows a separate project authorization and the applicable workflow. [Orchestrator intake](agent-orchestration.md#intake)
