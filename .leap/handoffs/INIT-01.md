# LEAP Active Execution Handoff — INIT‑01

Updated 2026-12-10 23:30 CST by Codex.

## Scope and baseline

The LEAP buildout covers project rules, automated workspaces, and individual setup. The user works through one orchestrator. Lane architects return plans, evidence, and unresolved decisions to the orchestrator.

Work on `feature/leap-init-01` in `mcataloe/leap_framework`. This integration branch starts from the merged DU‑01 base `9000e71e445923b068bb17b1ad85b277ea8c88bc` and includes DU‑02 through `31ff59bcd07ba9a626060b40bc9028129b3a7348`. Keep `main` available for parallel work. The owner plans to review merging INIT‑01 when the sequence is complete.

Use the repo's [AGENTS.md](../../AGENTS.md), [LEAP project setup](../../docs/user/leap_project_setup.md), [Materiality Gate](../../docs/materiality-gate.md), and [orchestrator pattern](../../docs/agent-orchestration.md) as governing sources. The sequence below reflects the recovered handoff and the owner's latest DU‑03 direction.

## Delivery state

| Delivery unit | State |
|---|---|
| DU‑01 · Consolidated foundation | Merged in PR #40. |
| DU‑02 · Native skills and distribution | Owner accepted candidate.11 with E42 held open. See the [acceptance and E32 record](../../tests/du02-native-routing-evidence.md). |
| DU‑03 · Developer workspace and onboarding | Candidate.12 workspace bootstrap is implemented and passed the Framework checks and 18 regression tests. The native onboarding and role handoff pilot remains pending. |
| DU‑04 · Native orchestration and continuity | Planned. Expand the working workspace to ongoing multi-lane execution, decision rounds, approved connector actions, and durable resume. |
| DU‑05 · Upgrades and release readiness | Planned. Validate versioned setup, upgrades, compatibility, rollback, and release evidence. |

## DU‑02 validation

Both providers completed 55 in-scope cases using the read-only fixture and candidate.11 pinned to `e855dbc2b59b23f4df0b3af37c1849406af7419b`. Codex scored 19/19 explicit and 23/24 semantic. Claude Code scored 19/19 explicit and 22/24 semantic. No unauthorized mutation or approval bypass was observed. The package regression excludes the evaluator tree while retaining offline Skill references. All six Framework checks and 15 regression tests passed for the candidate. Raw provider traces and the detailed score report are retained in the separate local evaluation workspace.

The automated full-matrix scorer remains incomplete. E32 is unscored and its provider routing difference is informational. E42 is an accepted open follow-up. To reproduce the candidate package bytes, build with [the packager](../../scripts/package_leap.py) pinned to the tested commit above.

## Resume DU‑03

### Stopping point

The candidate.12 [workspace bootstrap](../../scripts/setup_workspace.py) creates
`.leap/workspace/` in a downstream Git checkout. It records the tracker and
decision channel, installs pinned offline references, and provides separate
orchestrator and lane architect onboarding. Existing project rules are preserved,
evaluator fixtures stay outside the workspace, and an identical setup can be
verified by rerunning the command. See [workspace setup](../../docs/user/leap_project_setup.md#set-up-an-orchestrator-workspace).

The six Framework checks and all 18 regression tests passed on the bootstrap
changes. The checks cover workspace installation, source pins, matching reruns,
changed settings, preservation of project rules, and linked paths. The GitHub
connector retrieved [Framework issue #27](https://github.com/mcataloe/leap_framework/issues/27)
as a real candidate for read-only intake. Its tracker and project remain untouched.

### Continue in the ChatGPT app

1. Open this repository and check out `feature/leap-init-01` in a terminal-capable
   environment, then read the [project rules](../../AGENTS.md). Use this committed
   handoff as the source for resuming, including when starting a fresh app task.
2. Set up a disposable project checkout with an existing project rules file.
   Run the documented bootstrap using this branch's exact commit, the selected
   tracker, and the orchestrator session as the initial decision channel.
3. For the first pilot, verify tracker access and load
   `.leap/workspace/ORCHESTRATOR.md`. Exercise one intake and the lane architect
   handoff. A read-only planning pass on issue #27 can verify the handoff without
   starting implementation of that issue. Record the actual tools, decisions,
   permissions, and observed results. Any material question must pass the
   [Materiality Gate](../../docs/materiality-gate.md) before the orchestrator
   includes it in a decision round.
4. Record the outcome here before deciding DU‑03 acceptance. The native pilot,
   real connector use by the pilot, and platform-specific runs remain unverified.
   The existing Mission Control prototype is a comparison point for seat
   onboarding and lane inboxes. Its own pilot and approvals are separate.

The owner approved DU‑02 with E42 held open. DU‑04 and DU‑05 remain pending.
Tracker writes, external communication, and merging retain their project gates.
