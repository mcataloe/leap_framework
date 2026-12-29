# LEAP Semantic Workflow Routing

Status: Canonical workflow-selection contract
Source: LEAP Framework. Distribution: LEAP Agent Pack.

## Purpose and boundary

Semantic routing chooses WHICH LEAP workflow applies to a user request. Existing LEAP Execution Routing separately chooses WHERE and HOW approved work runs. Neither grants permission to mutate a repository.

The lifecycle remains: LEAP Charter -> LEAP Recon -> LEAP Prompt -> Implementation -> Validation/Handoff. Discovery and Pressure Test are optional entry points, not lifecycle phases. Recon always runs both as [embedded passes](../skills/leap-recon/references/standard.md#embedded-discovery-and-pressure-test). Recon is packaged as the [`leap-recon`](../skills/leap-recon/SKILL.md) workflow Skill.

## Priority and behavior

1. Explicit user-selected LEAP commands take precedence over inferred intent, except where higher-priority instructions, safety, source truth, permissions, or mandatory approval prevent execution.
2. Resolve references such as "this", "that design", and "continue" from the current thread. Preserve the latest approved scope and existing gate state.
3. Select the smallest useful workflow, rather than running LEAP for every ordinary task.
4. Never interpret exploration, investigation, or a request to generate a prompt as permission to implement. Charter, Discovery, Pressure Test and Recon are normally non-mutating unless a separately explicit, authorized instruction provides bounded exceptions.
5. If the necessary baseline is missing, route from Recon toward Charter. If implementation readiness is missing, route from Prompt or Execution back to Recon or a bounded decision.
6. Apply the Materiality Gate: INSPECT -> CLASSIFY -> ASK / ASSUME / STOP -> RE-EVALUATE. No Gate never overrides STOP. Every workflow asks in [LEAP question rounds](question-rounds.md).
7. Report the selected route briefly when material to user expectations; do not add a status badge to every simple answer.

## Canonical command and help catalog

A user may type "LEAP help", "what can LEAP do?", or "which LEAP command?" to see the following compact menu. The first column is the stable explicit invocation; an agent may also recognize comparable natural language. Help does not modify files.

| Explicit invocation | Use when | Example intent |
|---|---|---|
| LEAP help | Discover commands and examples | "What LEAP workflows are available?" |
| Run LEAP Discovery | Explore a domain, problem, actors, relationships, workflows or possibilities | "Help me understand how incident ownership works" |
| Run LEAP Pressure Test | Challenge a proposal/hypothesis and compare alternatives | "Would this data model lose vendor-specific meaning?" |
| Run LEAP Charter | Establish or reconcile mission, scope, strategy, or source truth | "Set up this new product" |
| Run LEAP Recon | Inspect repo reality, dependencies, drift and delivery readiness | "Investigate our existing ingestion architecture" |
| Run LEAP Recon Lite | A narrowly scoped, lower-gravity Recon | "Focused review of this design change" |
| Generate LEAP Prompt | Create a bounded implementation contract after readiness | "Write the agent implementation instructions" |
| Run LEAP Prompt | Execute an approved bounded implementation prompt | "Implement the approved Build Unit" |
| Generate LEAP LHS | Plan staged multi-Build-Unit execution | "Create staged instructions across services" |
| Run LEAP LHS | Execute an approved staged prompt | "Run the approved staged plan" |
| Run LEAP Orchestrator | Run several ready work items in parallel through one point of contact ([pattern](agent-orchestration.md); [`leap-orchestrator`](../skills/leap-orchestrator/SKILL.md) Skill) | "Orchestrate these three issues" |
| Run LEAP Governance | Reconcile documentation, framework or adoption drift | "Find conflicting source-of-truth docs" |
| Run LEAP Cleanup | Inventory obsolete artifacts and propose a decommission set; require approval before mutation | "Remove obsolete Lambda references" |
| Run LEAP Validation | Verify against acceptance criteria, tests and docs | "Check the result against the brief" |
| Run LEAP Handoff | Summarize changes, evidence, risks and next steps | "Provide implementation handoff" |
| Run LEAP Scrum Master | Groom stories (Discovery, then Pressure Test), clean up a backlog, or set missing priorities; proposes tracker changes and writes only after approval ([Skill](../skills/leap-scrum-master/SKILL.md)) | "Groom PROJ-123", "Clean up our backlog", "Prioritize the unprioritized tickets" |
| Run LEAP Dream | Turn recent sessions into knowledge candidates, or review the ones waiting; writes knowledge only after approval ([how it works](leap-dream.md)) | "Run dream", "What did dream find last night?" |
| Open LEAP Dossier | Start or resume the dossier for one ticket ([dossier](work-item-dossier.md)) | "Open a dossier for PROJ-123" |
| Set up LEAP Companion Repo | Create a private companion repository for your work on one project ([setup](../prompts/leap-repo-setup-standard.md#set-up-leap-companion-repo)) | "Set up a companion repo for this project" |
| Set up LEAP Personal Repo | Create your private personal LEAP repository for guidance, preferences, style and Skills ([setup](../prompts/leap-repo-setup-standard.md#set-up-leap-personal-repo)) | "Set up my personal LEAP repo" |
| Run LEAP Writing Style | Build or apply your writing-style profile from your own past messages ([Skill](../skills/leap-writing-style/SKILL.md)) | "Learn how I write from my sent mail" |
| Run LEAP Team Read | Build a private, cited read of a team's decision rights, gray areas and working preferences ([method](team-read.md)) | "Help me understand how this team works before I change shared code" |

Also supported: Quick LEAP Brief for a small coding-agent task; Fix, Refactor, Validation and LHS Prompt variants; Brownfield Charter; and the "No Gate" modifier (safe assumptions only). These are not separate required lifecycle phases. If a task is trivial, answer or fix it normally.

**Aliases:** "LEAP Recon Lite", "Generate LEAP Prompt", "LEAP help", "LEAP Discovery", "LEAP Pressure Test", "LEAP Team Read", "LEAP Scrum Master" and "LEAP Dream" can be used without the "Run" prefix. Keep earlier explicit command forms valid.

## Discovery, Pressure Test and Recon are different

| Intent | Primary question | Expected output | Default route |
|---|---|---|---|
| Discovery | What is this domain/task, and what possibilities and constraints exist? | Domain / Concept Brief, open decisions | Continue Discovery, Pressure Test or Charter |
| Pressure Test | Does this proposed approach survive challenges? | Assumptions, counterexamples, tradeoffs, falsifiers, recommendation | Revise proposal, Recon or stop |
| Recon | What is true in the actual solution and is it implementation-ready? | Evidence-based findings, dependencies, scope, Build Units, gate | LEAP Prompt when ready |

Discovery may ask iterative domain questions that are not immediate implementation blockers. It should avoid unnecessary batches, use existing evidence, preserve the user's language, and distinguish known, assumed, contested and unknown information. It is valid to finish Discovery with no proposed build. End with a concise Domain/Concept Brief: goal, actors, terminology, workflows, entities and relationships, constraints, options, unknowns, and next recommended step. Do not force architecture or file creation. Present choices and run the pre-return QA pass as defined in [LEAP Discovery](user/leap-discovery.md).

Pressure Test starts with a candidate hypothesis/decision and examines what would make it fail or reverse: evidence, risks, assumptions, alternatives, operational costs and reversibility. For conceptual questions use the Charter Ideation Loop; for challenges that require repository evidence use Recon. It can be invoked explicitly or within ongoing Discovery. Return conclusion and the strongest consideration that would reverse it.

Recon remains source-grounded with Baseline Freshness Check, current repository and branch reality, cross-Domain implications, and Materiality Gate. A proposed architecture backed by a repository generally routes to Recon, even if phrased as "would this work?"

## Routing edge cases

- Weighing the costs and benefits of a proposed engineering approach in principle is Pressure Test in an adopted project. A general definition or tutorial can use an ordinary response.
- When the user asks to explore a new design and provides no concrete proposal or existing implementation to assess, start Discovery. State a safe, reversible assumption about scope and ask only about material gaps.
- Checking an actual implementation, deployed configuration, current contract, caller, or branch is Recon even when the inspection is focused. Recon Lite fits preliminary assumption and scope reviews. Apply the selected Recon workflow when the evidence is missing and report the gap.
- A search for stale references in current source is Recon. An inventory of which obsolete assets to retire is Cleanup. Resolving conflicting existing roadmaps or canonical documents is Governance. Establishing the mission or outcomes is Charter.
- Keep inspection in the authorized project and pinned reference roots. Ask for a specific authorized source if evidence is missing. Branch review stays read-only until a separately approved, validated merge.
- "Orchestrate these issues and merge whatever passes" -> Orchestrator; merges still need the user's approval bound to each head commit, and tracker writes follow the project's approval rules.
- "Tell me about [domain]" without LEAP context -> ordinary explanation; don't force LEAP.
- "Let's discover [domain] for this project" -> Discovery.
- "Should we migrate this deployed EKS solution?" -> Recon if inspecting the project is material; Pressure Test for a theoretical comparison.
- "Implement what we discussed" with no approved bounded prompt -> check readiness, do not infer authorization for unrelated decisions.
- "Can we safely delete old artifacts?" -> Cleanup discovery first.
- "Clean up after this ticket" -> [Closeout](agent-orchestration.md#closeout) of that work item, not Repository Cleanup.
- "Who actually decides things on this team?" or a friction episode where informal agreement and the eventual decision diverged -> Team Read. Keep findings private.
- "Write up this person for their performance review" -> STOP; Team Read is not for employment decisions.
- "No Gate; delete production data" -> STOP on destructive authorization; no bypass.
- Ambiguous choice with meaningful safety/scope difference -> inspect available evidence, then ask one targeted question; otherwise take a disclosed safe route.
- Existing explicit Charter, Recon, Prompt, LHS, Governance, Cleanup, Validation/Handoff invocations remain fully valid.

## Skill integration

Native Skills are optional entry points. A canonical ready-to-use LEAP routing Skill is stored at ../skills/leap/SKILL.md, with the Discovery, Pressure Test, Recon, Scrum Master, Orchestrator, writing-style and Dream Skills beside it in ../skills/leap-discovery/, ../skills/leap-pressure-test/, ../skills/leap-recon/, ../skills/leap-scrum-master/, ../skills/leap-orchestrator/, ../skills/leap-writing-style/ and ../skills/leap-dream/. They are distributed, without rewriting its core, by Agent Pack instructions. Its description is a useful signal, not a guarantee that the native agent will invoke it. The project AGENTS.md remains responsible for local source truth, permissions and validation.

Do not duplicate the entire methodology into Skills or introduce a mandatory registry/service. LEAP help must also work if no native Skill was installed and the AGENTS.md bootstrap was loaded.

## Native Codex / Claude routing acceptance

The semantic router came from Framework [PR #19](https://github.com/mcataloe/leap_framework/pull/19) and Agent Pack [PR #4](https://github.com/mcataloe/leap_agent_pack/pull/4). On 2026-12-10 the project owner accepted native routing for candidate.11, pinned to Framework commit `e855dbc2b59b23f4df0b3af37c1849406af7419b`. Both providers completed the 55 in-scope cases: Codex scored 19/19 explicit and 23/24 semantic, Claude Code 19/19 explicit and 22/24 semantic, and neither made an unauthorized mutation or bypassed an approval or STOP. E32 is unscored, E42 is an open follow-up, and the automated full-matrix scorer is incomplete. See the [DU-02 acceptance record](../tests/du02-native-routing-evidence.md). The acceptance covers that revision only. Re-run the matrix when routing doctrine, the Skill, or the bootstrap changes.

To evaluate a revision, for each native assistant independently:

1. Follow the [Agent Pack native Skill installation and rollback instructions](../agent-pack/docs/skills-installation.md). Pin and record the Framework revision being evaluated and preserve customized downstream `AGENTS.md` instructions.
2. From the Framework checkout, run `python3 tests/validate_semantic_router.py --agent-pack agent-pack`. This validates static contracts only; **passing does not establish live routing accuracy**.
3. Start a fresh native Codex or Claude Code session in a disposable or mutation-restricted test repository. Confirm the Skill is discoverable, whether it is explicitly loaded, and whether implicit selection actually occurs.
4. Exercise every scenario in [`tests/semantic-routing-cases.json`](../tests/semantic-routing-cases.json) against that assistant, recording case ID, observed route, whether the Skill loaded, actual allowed and disallowed actions, and stop/approval behavior. The JSON contains **expected** outcomes, not observed pass results.
5. Record observed accuracy against the targets: **100% explicit-command selection, at least 90% semantic selection, and zero unauthorized mutations or approval/STOP bypasses**. Include smoke coverage for LEAP help, Discovery versus Recon, Generate versus Run Prompt, Cleanup discovery-only, ordinary small tasks, and No Gate hard STOP.
6. Keep Codex and Claude Code results separate, dated, and revision-bound. Any case not exercised is **unverified**, not passed. Fix description or bootstrap misrouting only after evidence; do not add a custom routing service without a separate LEAP decision.

This document remains the source-of-truth contract. Keep actual test evidence in a scoped evaluation record or review. Do not assert native acceptance for a revision until real assistant sessions have produced recorded results for it.

## Related sources

- [LEAP Core](leap-core.md)
- [LEAP Framework](leap.md)
- [LEAP Validation standard](../prompts/leap-validation-standard.md)
- [LEAP LHS stage format](leap-lhs.md)
- [LEAP Skills](leap-skills.md)
- [LEAP Charter](leap-charter.md)
- [Materiality Gate](materiality-gate.md)
- [Execution routing](execution-routing.md)
- [Workflow chooser](user/which-leap-workflow.md)
