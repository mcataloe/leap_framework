<!--
LEAP_DOC_METADATA:
  audience: user, maintainer, agent
  doc_type: documentation-map
  authority: canonical-docs-map
  applies_to: leap-framework-repo
END_LEAP_DOC_METADATA
-->

# LEAP Documentation Map

New to LEAP? Read [`00_start_here.md`](00_start_here.md) first.

## Load tiers

| Tier | Load when | Documents |
|---|---|---|
| 0 | Always (via `AGENTS.md`) | [`leap-core.md`](leap-core.md); a program's constants when it has a [`program profile`](program-profile.md) |
| 1 | Most non-trivial tasks | [`user/quick-leap-brief.md`](user/quick-leap-brief.md), [`../skills/leap-recon/references/lite-template.md`](../skills/leap-recon/references/lite-template.md), [`../prompts/leap-validation-standard.md`](../prompts/leap-validation-standard.md), [`../templates/leap-pull-request-template.md`](../templates/leap-pull-request-template.md) |
| 2 | When the work calls for it | Everything below |

## Canonical references

| Document | Purpose |
|---|---|
| [`leap-core.md`](leap-core.md) | The always-loaded rule set |
| [`leap-core-rationale.md`](leap-core-rationale.md) | Why each LEAP Core rule is there, the pruning review for every Core change, and the word count and ceiling |
| [`program-profile.md`](program-profile.md) | Optional tier above repositories: program constants (never relaxed) and defaults (overridable with a record) |
| [`leap.md`](leap.md) | Framework reference: lifecycle, source truth, risk, Prompt behavior |
| [`leap-charter.md`](leap-charter.md) | Greenfield and Brownfield Charter |
| [`leap-lhs.md`](leap-lhs.md) | LHS stage format for staged implementation |
| [`semantic-routing.md`](semantic-routing.md) | `LEAP help`, command catalog, and choosing the workflow |
| [`execution-routing.md`](execution-routing.md) | Choosing the tool or surface; verification states; per-tool profiles |
| [`agent-execution-roles.md`](agent-execution-roles.md) | Optional architect, implementor, reviewer, and human-approver roles; experimental ephemeral roles; context packets and handoffs |
| [`agent-orchestration.md`](agent-orchestration.md) | Optional orchestrator pattern: one point of contact running several work items in parallel, with parking and landing |
| [`user-action-parking.md`](user-action-parking.md) | Optional: parking work on a step only the user can take, with or without the orchestrator, and resuming it |
| [`proactive-work-discovery.md`](proactive-work-discovery.md) | Draft-only recommendations during active work and how to opt out |
| [`team-delivery-estimation.md`](team-delivery-estimation.md) | Advisory effort and delivery estimates; the work tracker stays the source of record |
| [`team-read.md`](team-read.md) | Private, cited read of a team's decision rights, gray areas and working preferences |
| [`project-documentation-model.md`](project-documentation-model.md) | Optional planning model (Mission to Build Unit; Roadmap, Domain, Architecture) |
| [`leap-skills.md`](leap-skills.md) | Reusable execution capabilities and the Skill Contract |
| [`glossary.md`](glossary.md) | Terminology |
| [`materiality-gate.md`](materiality-gate.md) | Ask, assume, or stop; No Gate |
| [`work-item-dossier.md`](work-item-dossier.md) | One document per ticket: background, Discovery, decisions, each role's notes and where to resume; named `<ISSUE-KEY>-<slug>` like its branch |
| [`leap-dream.md`](leap-dream.md) | Turning recent sessions into approved knowledge: stages, limits, models and scheduling |
| [`question-rounds.md`](question-rounds.md) | The one question format: five per round, what each answer changes, the option test every listed answer must pass, a round estimate |
| [`version-policy.md`](version-policy.md) | Version recommendations, application authority, and downstream adoption |
| [`dependency-contract-recon.md`](dependency-contract-recon.md) | Dependency and contract Recon |
| [`repository-cleanup.md`](repository-cleanup.md) | Governed artifact decommissioning |
| [`risk-taxonomy.md`](risk-taxonomy.md) | Risk categories, the plan check before building, and destructive-change controls |

Operational Prompts are indexed in [`../prompts/README.md`](../prompts/README.md).

## User guides

| Document | Purpose |
|---|---|
| [`user/leap_project_setup.md`](user/leap_project_setup.md) | Project and Agent Pack setup |
| [`user/which-leap-workflow.md`](user/which-leap-workflow.md) | Workflow chooser |
| [`user/quick-leap-brief.md`](user/quick-leap-brief.md) | Small bounded handoff |
| [`user/leap-discovery.md`](user/leap-discovery.md) | Discovery and Pressure Test |

## Maintainer references

| Document | Purpose |
|---|---|
| [`maintainer/framework-doc-governance.md`](maintainer/framework-doc-governance.md) | Framework documentation governance |
| [`maintainer/project-documentation-migration.md`](maintainer/project-documentation-migration.md) | Classifying and migrating legacy `Layer` docs |
| [`maintainer/release-history.md`](maintainer/release-history.md) | Release-notes policy |
| [`maintainer/releasing.md`](maintainer/releasing.md) | Versions, candidate bumps, and the release workflow |

Examples in [`examples/`](examples/) and [`../examples/`](../examples/) are illustrative, not source truth.

## Agent reading rules

- Load only what the current workflow needs. LEAP Core is already loaded.
- Treat canonical references as doctrine, user guides as adoption guidance, maintainer docs as framework-repository guidance, and examples as illustrative.
- Distributable `AGENTS.md` templates live in the bundled [LEAP Agent Pack](../agent-pack/README.md).
