---
name: leap
description: Route LEAP commands and help. In LEAP-adopted projects, use for exploring a new design, weighing the tradeoffs of a proposed approach even in principle, investigating actual implementation or dependencies, reconciling conflicting project documents, or understanding team decisions and friction. Skip generic explanations, greetings, and routine tiny edits.
---

# LEAP workflow navigator

Use this Skill as a small entry point, not a replacement for the LEAP Framework. A native Skill is optional: existing explicit LEAP commands and project AGENTS.md continue to work without it.

## When to use

- The user says LEAP help, names a LEAP workflow, or asks which LEAP procedure suits a project decision.
- A request in an adopted LEAP project matches a workflow below. The request can be phrased as a question and need not name LEAP.
- The user requests a nontrivial engineering workflow where choosing the right LEAP stage materially reduces risk.

Do not use for trivial routine edits, generic explanations, unrelated chat, or tasks clearly governed by another methodology.

## Router

1. Honor the explicit user workflow first, subject to permissions and hard blockers.
2. If the user asks for LEAP help, show the supported menu: Discovery, Pressure Test, Charter, Recon/Lite, Generate/Run Prompt, Generate/Run LHS, Orchestrator, Team Read, Governance, Cleanup, Validation and Handoff, Scrum Master, Dossier, Companion Repo and Personal Repo setup, Writing Style, and Dream. Explain Quick Brief and No Gate as optional variant/modifier.
3. Without explicit command, classify by intent:
   - Explore a domain, its actors and relationships, or a new design without a concrete proposal to assess -> Discovery. Start with a read-only assumption when the scope is safe and reversible.
   - Weigh a proposed approach's merits, tradeoffs, or failure conditions -> Pressure Test, even for a conceptual comparison.
   - Establish or reset mission, outcomes, or strategy -> Charter. Reconcile conflicting existing roadmaps or canonical documents -> Governance.
   - Check actual implementation, branches, stale references, dependencies, or compatibility -> Recon. Keep a focused inspection under Recon. Choose Recon Lite for a preliminary assumptions or scoping review.
   - Identify assets that may be safe to retire -> Cleanup. A request to locate references in the implementation is a Recon inspection.
   - Produce agent-ready instructions -> Generate Prompt, LHS when multi-stage.
   - Execute approved instructions -> Run Prompt/LHS, respecting actual approval and bounds.
   - Verify work -> Validation; report completion -> Handoff.
   - Understand who decides what on a team or investigate friction over an apparent team norm -> private Team Read. Stop employment use or sharing.
   - Groom tracker stories, clean up a backlog, or set missing priorities -> the [`leap-scrum-master`](../leap-scrum-master/SKILL.md) Skill. It proposes tracker changes and writes only after approval.
   - Run several ready work items in parallel through one point of contact -> Orchestrator, with the [`leap-orchestrator`](../leap-orchestrator/SKILL.md) Skill, run from a companion repository. It refuses where LEAP and the orchestrator are not installed.
   - Start or resume one ticket's record -> [Work item dossier](../../docs/work-item-dossier.md), named `<ISSUE-KEY>-<slug>` like its branch.
   - Set up a developer's companion or personal LEAP repository -> [Repository setup](../../prompts/leap-repo-setup-standard.md).
   - Learn or apply the user's own writing style -> the [`leap-writing-style`](../leap-writing-style/SKILL.md) Skill.
   - Consolidate recent sessions into project knowledge, or review waiting candidates -> the [`leap-dream`](../leap-dream/SKILL.md) Skill. A candidate is not a rule until the user approves it.
   - Tiny obvious task -> ordinary response without formal LEAP ceremony.
4. For Discovery, Pressure Test, Recon or Scrum Master, load the [`leap-discovery`](../leap-discovery/SKILL.md), [`leap-pressure-test`](../leap-pressure-test/SKILL.md), [`leap-recon`](../leap-recon/SKILL.md) or [`leap-scrum-master`](../leap-scrum-master/SKILL.md) Skill when installed. Recon runs Discovery and Pressure Test as embedded passes, and Scrum Master runs both when it grooms a story. Every workflow asks in [LEAP question rounds](../../docs/question-rounds.md).
5. Use the pinned [semantic router](../../docs/semantic-routing.md) and its matching Framework prompts from this checkout or plugin bundle. If those local references are unavailable in a standalone Skill installation, use the Framework revision recorded by the project or ask which revision governs the task. If the reference cannot be loaded, disclose the limitation and stay within the known, safe boundary.
6. Read project AGENTS.md first and inspect within the approved project and reference roots. When evidence is missing, record the gap and ask for an authorized source. A missing file or denied read does not justify searching parent directories or other projects.

## Hard boundaries

- Discovery, Pressure Test, Charter and Recon are normally non-mutating. Separate authorization is required for any modifications.
- Generate Prompt is not Run Prompt.
- Cleanup inventories and proposes decommission; no deletion without exact human approval. Scrum Master never deletes tickets and changes the tracker only after the user approves the exact batch.
- No Gate does not bypass hard STOP, destructive, contract, security or data-ownership checkpoints.
- Skills never expand Build Unit scope or LEAP Prompt permissions.
- LEAP semantic routing selects the workflow; execution routing separately selects the tools/environment.
- If the Skill source cannot be loaded, do not claim it was loaded or completed.

## Verification and output

State the selected workflow when that choice materially affects behavior. Return its required deliverable and gate/next step. For native-skill invocation, distinguish confirmed load from assumed availability; for mutations, use repository tests and explicit Validation/Handoff evidence.
