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

## Recommendation setting

Proactive recommendations are **on by default**. Use `proactive-recommendations: on` or `proactive-recommendations: off` in any of the locations below. Omit the setting to inherit the next applicable value. Use the first explicit setting in this order.

| Precedence | Where to set it |
|---|---|
| 1. Project | The project repository's applicable agent instructions, such as `AGENTS.md`. |
| 2. Companion | The verified project companion's **Preferences for my work** section. Its file can live in a separate companion repository. |
| 3. Personal | Your agent's loaded personal global LEAP guidance, outside the managed Core text. A personal settings repository can maintain that guidance. |
| 4. Framework | Recommendations on when none of the sources above specifies a value. |

For example, a personal `off` and a companion `on` give you recommendations for that project. If the project sets `off`, its value applies. Verify the companion matches the active repository before applying its settings or looking up a tracker. Follow applicable Program Profile rules, project policies, and approvals. [Project companion onboarding](user/leap_project_setup.md#onboard-with-a-project-companion)

The `off` setting suppresses unsolicited recommendations and drafts. Continue reporting current-task blockers, validation findings, and required follow-ups. Either setting preserves the draft-only boundary.

## Triage the finding

| Finding | Disposition |
|---|---|
| Required to complete the current assignment and within authorized scope | Handle it in the current work item and report the evidence there. |
| Material blocker or risk to the active assignment | Surface it promptly and apply the relevant stop or decision rule. |
| Verified adjacent defect, maintenance need, or independent opportunity | Recommend a follow-up at handoff when the impact warrants attention. For an uncertain opportunity, draft a specific investigation only when resolving it would matter to a project goal. |
| Speculative or immaterial observation | Omit it from the advisory handoff. |

Use the project's designated work queue when it is configured and accessible. A project may use a project management tool, repository issues, or a planning document. Before drafting a new item, check relevant work records you are authorized to read, including applicable active branches, reviews, and handoffs. Link a matching work item and summarize the new evidence in the handoff. If the search is incomplete, state its limit and mark the draft as pending a duplicate check.

Propose relative priority when recent, relevant queue evidence is available. Identify comparable work and explain placement using project impact, urgency, and dependencies. Treat effort and readiness separately. With insufficient queue evidence, describe impact and urgency and leave relative placement open. The project's accepted priority, ownership, and status stay in its designated system of record.

## Draft in the existing handoff

Keep the draft proportional to the finding. Include a title, evidence and affected scope, desired outcome, acceptance criteria, validation approach, relevant links, and the priority rationale or open question. A draft for investigation should name the decision it would inform and the evidence needed.

The advisory pilot returns links or drafts through the existing handoff. It provides no authority to create or update a work item, assign it, change a queue or approved intake list, or begin the proposed work. Any such action follows a separate project authorization and the applicable workflow. [Orchestrator intake](agent-orchestration.md#intake)
