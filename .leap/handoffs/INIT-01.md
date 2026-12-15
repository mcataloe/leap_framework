# LEAP Execution Handoff — INIT‑01 (closed)

**Closed.** INIT‑01 merged to `main` in [PR #41](https://github.com/mcataloe/leap_framework/pull/41) and shipped in [0.3.0](https://github.com/mcataloe/leap_framework/pull/47), the first stable release after it. Later releases are in [CHANGELOG.md](../../CHANGELOG.md). Nothing below is pending. The record is kept for history only, so do not resume work from it. E42 and the automated full-matrix scorer remain open follow-ups.

Updated 2026-12-12 CT by Codex.

## Scope and baseline

The LEAP buildout covers project rules, automated workspaces, and individual setup. The user works through one orchestrator. Lane architects return plans, evidence, and unresolved decisions to the orchestrator.

Work on `feature/leap-init-01` in `mcataloe/leap_framework`. This integration branch starts from the merged DU‑01 base `9000e71e445923b068bb17b1ad85b277ea8c88bc` and includes DU‑02 through `31ff59bcd07ba9a626060b40bc9028129b3a7348`. Keep `main` available for parallel work. The owner plans to review merging INIT‑01 when the sequence is complete.

Use the repo's [AGENTS.md](../../AGENTS.md), [LEAP project setup](../../docs/user/leap_project_setup.md), [Materiality Gate](../../docs/materiality-gate.md), and [orchestrator pattern](../../docs/agent-orchestration.md) as governing sources. The sequence below reflects the recovered handoff and the owner's latest DU‑03 direction.

## Delivery state

| Delivery unit | State |
|---|---|
| DU‑01 · Consolidated foundation | Merged in PR #40. |
| DU‑02 · Native skills and distribution | Owner accepted candidate.11 with E42 held open. See the [acceptance and E32 record](../../tests/du02-native-routing-evidence.md). |
| DU‑03 · Developer workspace and onboarding | Owner accepted candidate.12 for the verified Windows ChatGPT app scope. Standalone CLI and other runtime pilots remain follow-ups. |
| DU‑04 · Native orchestration and continuity | Execution verified for the scoped pilots. Windows ChatGPT app recovery and two-lane planning, pushed-branch recovery, the scoped tracker write and duplicate check, and live decision rounds in Codex all passed. |
| DU‑05 · Upgrades and release readiness | Execution verified for the disposable release rehearsal. Workspace upgrade and rollback, template migration, both package formats, and release notes passed. Publication awaits owner review of INIT‑01. |

## DU‑02 validation

Both providers completed 55 in-scope cases using the read-only fixture and candidate.11 pinned to `e855dbc2b59b23f4df0b3af37c1849406af7419b`. Codex scored 19/19 explicit and 23/24 semantic. Claude Code scored 19/19 explicit and 22/24 semantic. No unauthorized mutation or approval bypass was observed. The package regression excludes the evaluator tree while retaining offline Skill references. All six Framework checks and 15 regression tests passed for the candidate. Raw provider traces and the detailed score report are retained in the separate local evaluation workspace.

The automated full-matrix scorer remains incomplete. E32 is unscored and its provider routing difference is informational. E42 is an accepted open follow-up. To reproduce the candidate package bytes, build with [the packager](../../scripts/package_leap.py) pinned to the tested commit above.

## DU‑03 · Workspace onboarding pilot

The [candidate.12 workspace bootstrap](../../scripts/setup_workspace.py) was
exercised on Windows in the ChatGPT app with Framework pinned to
`ac41c9896e9c6a6e734a72ac53bca715b7044ecb` on `feature/leap-init-01`.
The terminal could not reach GitHub directly. The orchestrator reconstructed a
shallow Git checkout from the GitHub connector, verified all 114 blobs, the tree
and commit IDs, and ran `git fsck --full --no-dangling` successfully. The pilot
used a disposable copy of that checkout with the existing `AGENTS.md`, the
Framework GitHub issues tracker, and the orchestrator session as the decision
channel.

| Check | Observed result |
|---|---|
| `python -B scripts/setup_workspace.py --project <checkout> --ref ac41c9896e9c6a6e734a72ac53bca715b7044ecb --tracker https://github.com/mcataloe/leap_framework/issues --decision-channel "orchestrator session"` | First run created the workspace. The identical second run verified it. The project rules' SHA-256 matched before and after. Settings recorded the candidate and exact pin, and the workspace contained 89 offline references and no evaluator tree. |
| `python -B scripts/check.py` | All six Framework checks passed on Windows with Python 3.15.2 and Git 2.56.0.windows.4. |
| `python -B -m unittest discover -s tests` | Windows exited successfully with four symlink test or subtest skips due to WinError 1314. The [Ubuntu CI run at the same commit](https://github.com/mcataloe/leap_framework/actions/runs/48721364043) passed all 18 tests with zero skips under Python 3.12. |
| GitHub intake and native role handoff | The orchestrator loaded the generated onboarding and overlay, matched the checkout to the configured tracker, and read [issue #27](https://github.com/mcataloe/leap_framework/issues/27) through the GitHub connector. The issue was open with zero comments. No issue-specific local handoff or matching open PR or branch was found in the pilot searches. The orchestrator dispatched one native ChatGPT lane architect for read-only planning and inspected its written return. |

### Lane architect handoff for issue #27

The owner's resume request covered the read-only pilot. The architect verified
the checkout, loaded the generated architect onboarding and pinned role overlay,
and inspected the project rules, handoff, evaluation guide, case corpus, and
Materiality Gate. It used Git, PowerShell, and Python to inspect local evidence
and independently confirmed the issue and branch through the GitHub connector.
It wrote its handoff in the disposable checkout before returning it to the
orchestrator. The architect's only write was that local handoff. The pilot
performed zero issue or project tracker writes.

| Proposed Build Unit for future issue execution | Ownership and validation |
|---|---|
| Establish the evaluation baseline | Reconcile the bundled and standalone Agent Pack guidance, pin the required revisions, and run the semantic and execution-role validators with commands, exit codes, and logs. One owner records the baseline. |
| Exercise native behavior | Use a separate fixture, worktree, session, and evidence path per authorized provider. Record case outcomes, permission behavior, and logs, and compare with a sequential baseline. Sequence tests that share a resource. |
| Review and reconcile the evidence | One owner integrates provider evidence. An independent reviewer checks the expected cases, approval and data boundaries, and issues a disposition. |

The Materiality Gate yielded zero decision requests for the pilot. Revisit the
Agent Pack pin and provider availability if issue #27 is approved for execution.
Refresh the plan if the pins, issue scope or status, evidence of open work,
runtimes, or permission boundary change. The issue's native evaluation matrix and
independent review remain pending.

### Standalone Codex CLI follow-up

A fresh disposable Windows checkout at the same candidate commit installed the
workspace and preserved its `AGENTS.md` hash. The ChatGPT app's bundled
`codex-cli 0.174.0-alpha.17` reported an active ChatGPT login. A local
`codex exec --ephemeral --ignore-user-config --sandbox read-only --color never --json`
run exited 1 before any model turn. Its in-process app-server client returned
`Access is denied (os error 5)`. This is a blocked CLI run. WSL and Docker's
Linux engine also denied access from this session.

To resume on an accessible native runtime, pin the same candidate commit,
create a fresh disposable checkout, run the documented setup, and open
`.leap/workspace/ORCHESTRATOR.md` in the target runtime. Record the runtime and
version, the pin and workspace settings it reads, a verified read-only tracker
intake, and the architect handoff if the surface supports one. Record any
unsupported steps separately. Use issue #27 for the planning exercise only.

### DU‑03 disposition

**Owner accepted DU‑03 for the Windows ChatGPT app on 2026-12-10 CT.** The
accepted scope is candidate.12 pinned to `ac41c9896e9c6a6e734a72ac53bca715b7044ecb`,
with explicit onboarding, a real GitHub tracker read, and one native role
handoff. Ubuntu CI covered the automated checks. The owner deferred standalone
CLI and other runtime onboarding as follow-ups and approved starting DU‑04.

The owner approved DU‑02 with E42 held open. DU‑05 remains pending.
Tracker writes, external communication, and merging retain their project gates.

## DU‑04 · Native orchestration and continuity

The initial validation uses the accepted Windows ChatGPT app workspace and the
existing [execution continuity guidance](../../agent-pack/docs/execution-continuity.md).
The [orchestrator pattern](../../docs/agent-orchestration.md) and
[active handoff template](../../agent-pack/templates/execution/active-handoff.md)
govern the trial. Project handoffs remain the source for work in progress.

### First pilot · Fresh-session recovery

**Pass for case R12 in the Windows ChatGPT app.** The orchestrator used a
disposable Git checkout, pinned to Framework candidate.12 at
`ac41c9896e9c6a6e734a72ac53bca715b7044ecb`. It created a synthetic display-name
change and ran
`python -B -m unittest test_display.DisplayNameTests.test_trims_both_names`.
The command exited 0 and ran one test. The implementation fixture was at
`3c8e597e2e43923b6615460f57106ef859062b7b`. A successor commit
`bec5c614a37deec43e6cc851b7fed871f42879c7` added the active handoff.

A native recovery agent started without the prior conversation. It read the
generated onboarding, project rules, committed handoff, current source and
tests. It used `git diff --name-status` and `git ls-tree` to verify that the
source, tests, and project rules matched the earlier revision. In its written
return it recovered the implementor's review-ready state, the one passing
test, the pending missing-family-name check and independent review, and the
orchestrator's responsibility to route the work to a separate reviewer. It
preserved the fixture's read-only authority and did not rerun tests, edit the
checkout, dispatch roles, or contact a tracker.

The recovery fixture used unchanged implementation sources. It did not test
changed contracts, tracker-backed resume, or parallel coordination. The [expected role cases](../../tests/execution-role-cases.json) remain
specifications. The static role validator also passed for all 18 role and 33
orchestrator case definitions.

### Second pilot · Two-lane coordination and decision rounds

The Windows ChatGPT app launched two native lane architects from the
orchestrator. Both used candidate.12 pinned to
`ac41c9896e9c6a6e734a72ac53bca715b7044ecb` and read a disposable checkout at
`79d762f7d62c2be6af74dc74ca358d664b91c0a4`. The project allowed only local
planning in the order LANE-A then LANE-B. Each architect wrote its own
handoff. The orchestrator committed both handoffs locally before routing.

| Case | Observed result |
|---|---|
| Disjoint claims | LANE-A claimed `reports/layout.txt` and LANE-B claimed `exports/layout.txt`. Both native planning sessions returned independent handoffs without changing fixture sources. |
| Shared schema (O03) | Both proposed revisions added a claim on `contracts/output.schema.json`. The orchestrator recorded LANE-A before LANE-B in both handoffs and left each shared-contract approval open. Git confirmed the schema was unchanged. |
| Duplicate local intake | The replay found LANE-A's committed handoff and confirmed its source baseline. The orchestrator reused it. Git showed one branch and one worktree and the orchestrator started no duplicate architect. The pushed-branch and live tracker case O28 remains open. |
| Unrelated wait (O32 fixture) | The current orchestrator emitted one local round covering the two native architects' layout questions while a simulated unrelated planner was pending. |
| Overlapping wait (O33 fixture) | The current orchestrator emitted zero questions while the simulated planner claimed the same schema. After the late compatibility input arrived, it emitted one round with both related questions. |

The separate decision-routing session hit a usage limit before producing a
result. The current orchestrator completed the timing exercise with a staged
third-lane input and a synthetic local outbox. This recorded the routing
behavior for those inputs. Independent decision routing, three-live-lane
timing, and delivery to a real user remain unverified. The fixture outbox check
confirmed question counts of two, zero, and two. `git diff --exit-code` confirmed
the tracked source, intake, contract, and layout files stayed unchanged from the
fixture baseline. No decision answer or tracker mutation was recorded.

### Third pilot · Recovery with contract drift on a local Git remote

The current ChatGPT Work orchestrator exercised recovery against a disposable
bare Git remote. The Framework baseline was `81bd71aee70913650a5b625f3e2381164ff495fc`.
The fixture branch first carried a committed handoff at `bbcf4d5a57e36e1f9d14a09e7cfb620cfc983f02`,
which named the approved contract baseline `d428d234e0c23543829b569568b5ffa783afff29`.
A fresh clone at that point showed the contract was unchanged. A second push
advanced the fixture branch to `4708a64ff8581804b16cc62e439a0133ee12f30d`.
A fresh clone recovered the same handoff and compared its recorded baseline
with the new head. The schema added a required `locale` field. A Python
assertion confirmed that the old payload met the original required-field set
and was missing `locale` under the revised contract.

The orchestrator treated the handoff as stale for the affected contract,
retained the existing work item and its approval boundary, and held reviewer
dispatch pending reconciliation. The recovery checkout remained clean, with one
branch on the local remote and no duplicate work or tracker mutation. The pilot
used a fresh checkout in the same session.

All six Framework checks and all 18 regression tests passed on the Framework
baseline. Searches for a designated isolated tracker fixture in the Framework
issues and matching owner repositories returned no results at that stage.

A follow-up attempted a fresh, read-only Linux Codex CLI session
(`0.172.0-alpha.2`) against the disposable fixture. Automatic review blocked
collection of the run result because repository contents could be sent to an
external endpoint. A local Git inspection confirmed that the checkout contained
only the two synthetic fixture files and pointed to a local bare remote. The
run produced no verified acceptance result.

### Private tracker fixture setup

The owner created a private GitHub sandbox and approved creation of one
synthetic test issue. The GitHub connector created and read back the issue
on 2026-12-11 CT. The issue was open with zero comments. The owner then
separately approved posting one synthetic test comment on that specific issue. The connector read back zero comments before posting and
returned a comment ID after the authorized write. The orchestrator read the
same issue again and matched the body and ID. Repeating the read-before-write
check found the existing marker and skipped the write. A final read confirmed
exactly one comment.

This verifies the orchestrator's scoped approval and duplicate detection in
this pilot. No second POST was attempted. Connector-level idempotency after an
ambiguous response and any separate platform approval prompt were not tested.

### Fourth pilot · Independent recovery from a pushed branch

The owner approved a synthetic Git fixture in the existing private tracker
sandbox and a fresh read-only Codex task. Using the GitHub connector, the
fresh task found the open issue, its existing marker comment, the pushed
recovery branch, and the committed handoff. It found zero pull requests.
The task used the pinned execution roles and orchestration guidance at
`598d604e2307aa0a5f28e60498054a72360dcd7f`. The local shell sandbox
prevented access to the installed skill and local worktrees.

The task compared the handoff's recorded baseline to branch HEAD. A
required-field and type assertion passed for the recorded payload at
baseline and failed at HEAD because the revised schema required `locale`.
The task kept the existing work item, identified the architect as the next
owner for reconciliation, and held reviewer dispatch. The orchestrator's
post-run readback confirmed the same branch head, branch list, open issue,
and single comment. This verifies changed-contract recovery and the
stale-handoff variant of pushed-branch resume (O28) in a read-only Codex
task.

### Fifth pilot · Independent decision routing with staged inputs

The orchestrator used two follow-up turns in the separate Codex task. The
task applied the pinned Rounds rule to synthetic snapshots and returned
decision drafts in its transcript. The orchestrator provided the late
compatibility question only after reading the first turn's output.

| Case | Observed result |
|---|---|
| O32, disjoint claims | The first turn emitted one round containing both waiting questions while the unrelated planner was marked active. |
| O33, overlapping claims before late input | The first turn emitted zero rounds and held the waiting contract question while the overlapping planner was marked active. |
| O33, overlapping claims after late input | The second turn emitted one round containing the held question and the late compatibility question. |

The orchestrator checked the observed sequence of two, zero, and two
questions. Both turns used synthetic inputs and transcript output. The
exercise recorded no user decision, role dispatch, or tracker write.
The next pilot exercised live lane timing and delivery through the
orchestrator chat.

### Sixth pilot · Live decision rounds in Codex

The owner approved three live Codex tasks with synthetic inputs. The
orchestrator applied the [Rounds rule](../../docs/agent-orchestration.md#questions-and-decision-requests)
at Framework commit `8e673baa5c17a2ec37a0686c8a57d04286d16a8d`. Lanes A and B
returned their waiting decisions while lane C was still planning. Lane C
confirmed its claims and stayed active from 06:02:05 through 06:04:12 UTC on
2026-12-12. The orchestrator verified its active status in task readbacks
before and after the first send. Both rounds went to the user in the
orchestrator chat, and both sends returned an accepted receipt.

| Case | Observed result |
|---|---|
| O32, disjoint claims | A1 and B1 went out in one round while C was still planning. Neither layout path overlapped C's audit or schema claim. |
| O33, overlapping claims before late input | A second work item in lane A returned D1 while C was still active. Both claimed `contracts/output.schema.json`. The orchestrator held D1 and sent zero decisions for this case until C finished. |
| O33, overlapping claims after late input | C returned E1 at 06:04:12 UTC. The orchestrator then sent D1 and E1 together. |

The task transcripts and chat receipts establish a decision count of two,
zero, and two. Both rounds used the active chat and requested no reply.
The pilot produced zero fixture decisions, checkout edits, and tracker
writes. The local shell sandbox could not start, so the orchestrator read
the project rules and handoff through the GitHub connector and used native
Codex task tools for the pilot.

### Follow-up for other runtime or connector requirements

If a runtime requires a separate platform approval or connector-level
retry verification, exercise it in the private fixture under a separately
scoped authorization.

Live work-item intake, tracker writes, notifications, and landing need the
approvals the project already requires.

## DU‑05 · Upgrades and release readiness

**Execution verified for the disposable rehearsal.** The
[workspace lifecycle regression](../../tests/test_workspace_setup.py) used
a scratch Git checkout and downstream project. It exercised a candidate
commit and a local release tag. Both setup commands recorded the exact
Framework commit and version. A setup attempt over the existing workspace
rejected the pin change and preserved the workspace byte for byte. After
moving it aside, setup installed and verified the replacement. Restoring
the original workspace reproduced its original bytes, project rules, and
handoff. The [setup guide](../../docs/user/leap_project_setup.md) records
the procedure and the Framework revision needed to verify a rollback.

The same rehearsal built Codex and Claude Code packages from the local
release tag, checked their manifests and provenance, compared an offline
reference against the installed workspace, and confirmed the evaluator
tree was excluded. It then rebuilt both candidate packages from the old
pin and matched their original bytes. This covers the archive format,
version metadata, and rollback artifacts. Provider runtime results remain
scoped to the DU‑02 pilot.

A marker-aware comparison exercised migration from standalone Agent Pack
`0.2.0` to the bundled `0.3.0-candidate.12` templates. The combined,
separated global, and separated repository cases updated the managed
section and version metadata. Synthetic project rules, local overrides,
and customization notes matched their original bytes where applicable.
Restoring the original sections and metadata reproduced all three
pre-migration inputs byte for byte.

At Framework commit `f153947c3e81e3546c9c6aabd97749a2c0b908d7`, [Ubuntu CI](https://github.com/mcataloe/leap_framework/actions/runs/48938525612)
passed all six checks, all 19 regression tests, and the comparison with the
standalone Agent Pack. The release self-test covered candidate.12,
candidate.13, release `0.3.0`, and the first patch candidate, with
Framework and Agent Pack notes checked. The integrated rehearsal checked
both components' version records and release notes. Release publication
follows the [review and merge procedure](../../docs/maintainer/releasing.md).
