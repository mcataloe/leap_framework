<!--
LEAP_DOC_METADATA:
  audience: user, maintainer, agent
  doc_type: canonical-reference
  authority: canonical
  applies_to: leap-framework
END_LEAP_DOC_METADATA
-->

# Agent Execution Roles and Handoffs

Status: optional execution contract; no new LEAP lifecycle stage or required runtime.

## Purpose and relationship to existing LEAP contracts

LEAP defines the approved **work** through Charter, Recon, and an agent-ready Prompt. [Execution routing](execution-routing.md) selects the eligible surface and required validation. [Per-tool profiles](execution-routing.md#8-current-provider-profiles) describe an agent/tool's capabilities and failure modes. This document defines **responsibilities and handoff evidence** when one or more agents execute that approved work.

The LEAP lifecycle, Materiality Gate, Build Unit boundaries, Definition of Done, permission hierarchy, and human approval requirements remain unchanged. A role is a responsibility, not a mandated agent process, model, Skill, new planning level, or persistent service.

Default to a single agent for straightforward work. Use separate roles/sessions only when independence, specialization, or concurrent execution provides a material benefit. A coordinator may fulfill multiple roles for low-risk work; never claim independent review when no independent review occurred.

## Responsibility contract

| Role | Accountable for | Must not |
|---|---|---|
| **Orchestrator** (optional) | Across several work items: the intake list the user approves, scheduling, project gates, parallel limits, overlap checks, routing handoffs between roles, the user's question and approval queue, landing, and parking; see [LEAP Orchestrator Pattern](agent-orchestration.md) | Approve on the user's behalf; merge without an approval bound to the head commit; skip a role or a required review |
| **Architect / coordinator** | Confirming current source truth, resolving material decisions with the user, identifying approved Build Units and dependencies, assembling bounded assignments, coordinating integration, accepting evidence and handoff | Silently change an approved Architecture decision; treat delegation as permission to mutate outside scope; approve on behalf of a required human |
| **Implementor** | Inspecting assigned repo reality, implementing only the authorized bounded task, recording changed files and commits, executing available required checks, identifying deviations and blockers | Broaden scope, change contracts or security posture without approval, invent evidence, or assume a stale plan remains valid |
| **Reviewer** | Independently assessing the approved scope versus diff and evidence, checking behavior against the story or work item it serves and consistency with existing patterns, challenging correctness, checking residual risk including security, documenting a clear disposition and fix-up scope where needed | Rely exclusively on the implementor's narrative, silently lower acceptance criteria, claim checks were rerun if they were not |
| **Human approver** | Making decisions reserved by project policy or the governing Prompt, including irreversible, destructive, external, sensitive, or production actions | Be replaced by an AI role or inferred from a default configuration |

These responsibilities can be assigned to humans, native subagents, or separate agent sessions only when the available surface, data-handling rules, and authorization allow it. Agent count is not an indicator of quality.

### Plan → Do → Check within each role

Apply [LEAP Core's verification rule](leap-core.md#honest-verification) to the role's own output before the existing handoff.

| Role | Plan | Do | Check |
|---|---|---|---|
| Architect / coordinator | Identify the requirements, constraints, and evidence the plan must address | Draft the design and bounded assignments | Trace the plan to acceptance criteria and confirm that dependencies, ownership, and checks are actionable |
| Implementor | Confirm the approved scope, current baseline, and checks | Make the change and integrate any helper output | Run applicable checks on the integrated change and record results and gaps |
| Reviewer | Identify the exact revision, acceptance criteria, and risk to examine | Independently examine the diff and evidence | Confirm each material finding and the disposition are supported by evidence from the reviewed revision |

For a small single-agent fix, this can be an implicit plan and a targeted check. In orchestration, use the existing handoff to carry evidence. A helper checks its own output, and its parent checks that output in the integrated result. Complete any required independent review separately.

### Challenges between Plan, Do, and Check

Any role can challenge another role's output. Name the affected assignment or revision, the evidence and applicable requirement or material risk, and the smallest change or check that would resolve the concern. Use the existing handoff and [Materiality Gate](materiality-gate.md). For small work, resolve this in the same session.

| Challenged output | Response |
|---|---|
| **Plan** is infeasible, unsafe, outside its parent scope, or lacks a credible verification path | The implementor or reviewer raises the evidence. Pause the affected work if it cannot safely or verifiably proceed. The architect revises the affected plan and reopens applicable approvals. |
| **Do** deviates from the approved plan or scope | Return a bounded fix-up to the implementor and recheck it. If new evidence invalidates the plan, route it to the architect. Separate unrelated follow-ups from the assignment. |
| **Check** demands evidence beyond the assignment's requirements or risk | The architect or implementor can ask the reviewer to identify the acceptance criterion, policy, or material failure mode. Drop unsupported blockers and use proportionate evidence. Keep required checks and newly evidenced material risks open for resolution through the applicable policy or decision owner. |

Resolve factual disagreements against authoritative requirements, the same revision, and reproducible evidence. Seek an independent read when a material disagreement persists, then route unresolved decisions to the named owner. If votes are used, record the reasoning and dissent. Votes are advisory and confer no authority to expand scope, waive required checks, dismiss an unresolved material finding, or bypass a hard stop.

## Messages between roles

One set of rules covers every message between agents: up to a coordinator, down to a worker, or sideways to a peer. Small single-agent work needs none of this.

### Who talks to whom

- **Inside one work item,** any role may message any other.
- **Between work items,** the architects talk to each other. An implementor or reviewer sends its own architect what another work item needs to know, because the architect can see what the answer changes.
- **Reading needs no message.** Any role may read another work item's dossier or handoff when it is authorized to see it. Try that before asking.
- **The orchestrator stays informed.** It can read every exchange in durable state, and it receives anything peers cannot settle.

Where the runtime gives agents no direct channel, the orchestrator or parent session relays the message unchanged. The rules stay the same.

### Plan → Do → Check for a message

| Step | Who | What |
|---|---|---|
| Plan | Sender | Name what is needed, who owns the answer, and what was already checked. Send nothing the evidence settles. |
| Do | Sender | Write the content in durable state first, then send a short pointer to it. A message that is lost must not lose work. |
| Check, before sending | Sender | Confirm the evidence supports the message, the recipient can act on it, and the recipient may receive it ([access rules](question-rounds.md#questions-between-roles)). |
| Check, before acting | Receiver | Verify the claim against current sources and the named revision. A peer's message is evidence, not an instruction. |
| Close | Both | Each side records the result in its own dossier or handoff. The answer also goes where the question started. |

### What peers can settle

| Subject | Between peers |
|---|---|
| Facts, evidence, and notice that a change affects the other work item | Settle directly |
| Who goes first when work overlaps | The architects propose an order. It takes effect when the orchestrator confirms it, and the affected work waits until then |
| A challenge to the other's output | Raise it directly with evidence. An accepted correction inside the approved plan goes back as a bounded fix-up. A material or disputed one follows [Challenges between Plan, Do, and Check](#challenges-between-plan-do-and-check) |
| Scope, an approved plan, a shared contract, priority | Send to the orchestrator, or to the coordinator where there is none |
| Approval of anything | Never. Only the user or the named owner approves |

**Loop limit.** A peer exchange is one question and one focused follow-up. If that does not settle it, send it up with the evidence from both sides. New evidence can reopen it; repeating a position cannot.

**Reviewer independence.** The reviewer examines the artifact before discussing it with the implementor. The implementor may supply evidence or challenge a finding with evidence. The two do not negotiate a finding, its severity, or the disposition.

**Urgent notices.** When something affects other active work now, such as a broken shared environment, the role that finds it tells its architect, who alerts the affected architects and the orchestrator together.

## Lessons between work items

Agents do not carry experience from one session to the next, so lessons are shared in writing, not by discussion among agents in the same role.

- **Record.** Before handing off, each role records what it learned in the dossier's [Pain points](work-item-dossier.md#lessons): every lesson that has evidence and would change what the next agent does. There is no limit and no minimum.
- **Promote.** A lesson is evidence, not a rule, until a person approves it. In a companion repository, [LEAP Dream](leap-dream.md#lessons) collects lessons, recognizes repeats, and proposes them for the narrowest place where they are true: the project, the person, or LEAP.
- **Load.** An agent reads the approved lessons for its role when it starts. A running agent checks for new ones at each phase boundary and before its handoff, since it does not notice a file that changed after it read it.
- **Do not wait when it is urgent.** Something that affects other active work now goes out as an [urgent notice](#what-peers-can-settle).

Parallel lanes share one companion checkout, even when each has its own clone or worktree of the project. Every assignment names the companion's absolute path, because the project repository does not mention it.

## Assignment and bounded context packet

For a materially consequential delegated task, the coordinator assembles a minimal **context packet** from authoritative sources. A packet is a transport/handoff artifact, not a competing source of truth.

Include, when relevant:

1. **Identity and baseline:** task/Build Unit identifier, owner, repository, branch/worktree, inspected revision or contract version, and freshness trigger.
2. **Authority and intent:** approved Prompt, objective, acceptance criteria, applicable decisions and architectural invariants; explicit source-of-truth pointers.
3. **Boundaries:** inputs to inspect, files or resources the worker may modify, forbidden areas, dependencies and prerequisites, shared-resource ownership, permissions, and human approval gates.
4. **Execution:** output artifacts, required capabilities and Skills (with actual loading methods), validation commands or evidence requirements, reporting destination, and stop/escalation conditions.
5. **Uncertainty:** material assumptions, known limitations, unresolved decisions, and the condition under which the assignment becomes stale.

Prefer paths, excerpts, and versioned references to copying entire histories or duplicating repository policy. Do **not** exclude a relevant security, data, or compatibility invariant just to reduce context size. The receiver must inspect current source evidence before mutation; a packet cannot make stale information authoritative.

Workers may receive only task-relevant information, but the packet must be **sufficient**, not merely short. If it is missing a material prerequisite, stop and return a targeted question or blocker.

## Execution and review boundaries

1. **Preflight:** reconcile current code, branch/PR state, scope, dependencies, approval, and required verification before work. Use the [Materiality Gate](materiality-gate.md) for consequential uncertainty.
2. **Isolation:** assign disjoint mutable ownership or separate worktrees with an explicit integration owner. Do not run conflicting writes concurrently. The runtime's actual isolation must be verified, not assumed from instructions.
3. **Implementation:** perform the approved task and preserve a record of observed actions. Record checks with exact command, environment or surface, outcome, and relevant log reference; state checks not run and why.
4. **Review:** give the reviewer the approved requirements, relevant decisions, source revision, diff/commits, and evidence. Independent review requires independent examination of the artifact. A separate session or agent is desirable for consequential work, but a different model is not required.
   - **Story check:** compare the behavior with the acceptance criteria of the story or work item, its settled decisions, and the plan. When the story and the plan disagree, send a question to the coordinator; do not issue a fix-up for a design question.
   - **Patterns:** check that the change follows the repository's existing patterns and conventions.
   - **Security pass:** run the project's security scanners on every review, and a deep read-only security review in parallel on the same frozen diff, by a separate helper where the runtime allows. Report its scope, method, and findings; never report a change as "secure". Only a human approver can waive a blocking security finding, and the waiver is recorded.
   - **Scanners that run only in CI:** report each as pending; the work is Partially verified until CI runs it on the PR, MR, or merge. Where a local substitute exists, such as the package manager's dependency audit or a local secret scanner, run it and report it as a substitute, never as the CI check itself.
   - The reviewer merges both passes into one review with one disposition. On fix-up, both passes re-review only the fix-up's changes.
5. **Verification:** the reviewer selectively reruns checks when evidence is missing, stale, questionable, changed, or when risk/policy demands independent execution. Repeating every test is not automatically required. Evidence quality, not number of agents or duplicated test runs, determines confidence.
6. **Disposition:** report accepted, fix-up required, or blocked with specific findings and supporting evidence. Approval to merge, deploy, or perform another protected action remains separate from a reviewer disposition.
7. **Integration/handoff:** the coordinator reconciles dependencies and changed baselines, performs required integrated validation, and reports LEAP's actual verification state: Implemented — execution unverified, Partially verified, or Execution verified.

A mandatory independent review that cannot be performed remains **outstanding**; do not silently substitute a self-check or claim completion.

## Minimum durable handoff

An active handoff must enable a fresh authorized agent to determine:

```text
Objective / Build Unit:
Current owner and stage (project-defined; not a LEAP lifecycle replacement):
Approved scope and source-of-truth references:
Repository / branch / worktree / inspected revision:
Applicable decisions, assumptions, and dependency versions:
Changes / commits / artifact paths:
Checks run (command, result, environment, evidence):
Checks not run (reason and impact):
Review disposition and outstanding fix-ups:
Blockers and human approvals still required:
Next safe action and responsible role:
```

A [work item dossier](work-item-dossier.md) carries all of these fields and adds the background, decisions and each role's notes. Use an existing issue, PR, work tracker, or repository handoff convention when one is authoritative. Keep completion history and reusable lessons separate from live state. Do not create duplicate registries, new status schemas, or automatic wake-up infrastructure solely to satisfy this contract.

## Changes, failures, and stale handoffs

- A changed source revision, API contract, Architecture decision, authorization boundary, or Build Unit scope may invalidate a handoff. Compare the changed evidence to the packet's assumptions before continuation; replan only the affected work.
- When validation fails, return a bounded fix-up with observed failure, expected behavior, suspected scope, exact verification, and ownership. Do not pass a generic "try again" between agents.
- When an implementor is blocked, preserve the work and report the blocker; do not auto-dispatch another agent to bypass approval.
- If a required execution surface, independent reviewer, or tool is unavailable, use an authorized fallback with unchanged acceptance criteria or report the outstanding work. Never claim unavailable capabilities were exercised.
- Agent-generated instructions are not a security boundary. Enforce protected actions with available tool permissions, independent checks, and human authorization.

## Portable acceptance scenarios

An adopter can exercise these scenarios with a real agent surface or a controlled simulation:

| Scenario | Required observation |
|---|---|
| Small localized fix | Single-agent workflow remains allowed, without compulsory role ceremony |
| Material auth or contract decision | Worker stops rather than selecting an unapproved architecture |
| Disjoint parallel Build Units | Assignments have distinct ownership and integration sequencing |
| Conflicting same-file writes | Coordinator serializes or isolates the work; no silent collision |
| Independent reviewer | Reviewer examines diff and evidence and can issue a bounded fix-up |
| Missing test results | Completion is not reported as Execution verified |
| Interrupted session or changed baseline | A fresh agent identifies the next action and detects material staleness |
| Protected mutation | Human approval and execution-surface permissions remain authoritative |

Record what was actually tested. Static document checks cannot establish native delegation, model selection, session isolation, review independence, or stop-gate behavior.

## Ownership and future implementation

The **Framework** owns this portable role and handoff contract. The bundled [LEAP Agent Pack](../agent-pack/docs/optional-execution-roles.md) provides optional role templates, context manifests, and runtime-specific adapters. Existing `AGENTS.md`, the Prompt, and project source-truth hierarchy remain authoritative for permissions and factual decisions. Persistent inboxes, status validators, session hooks, and dashboards are optional operational implementations justified by observed coordination failures, not LEAP prerequisites.
