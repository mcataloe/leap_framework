# Changelog

Current and unreleased LEAP Framework changes are recorded here. Use Git history, release notes, and tags for older detail.

## 0.26.0 - 2027-01-02

### Blocked work items give up their lane

To upgrade: if you copied the role templates from `agent-pack/templates/execution/`, copy the orchestrator and architect files again. A run already under way picks the rules up with `/leap-orchestrator refresh` once the companion's copy of the Framework is updated. No setting changes.

- A work item that can't go on until [another one lands](docs/agent-orchestration.md#waiting-on-another-work-item) now gives up its slot straight away, with its work committed and its resume point recorded. Before, only items waiting on a person freed their slots. When every lane turned out to need the same unstarted ticket, that ticket could never get a lane and the run stalled.
- The orchestrator looks for [prerequisites](docs/agent-orchestration.md#prerequisites) in the tracker links, the ticket text and the dossier before it proposes the intake list, and lists them ahead of what needs them. Architects name any the code shows with their claims.
- A free slot goes first to a started item that can go on again, then to a prerequisite a started item waits for, then to the next item on the list. **Approving an intake list now also approves starting a prerequisite on it ahead of its place.** One that isn't on the list still needs approval, and is asked for at once.
- The orchestrator says so straight away when nothing can run, including when items wait on each other.
- In a simulation of 10,000 backlogs with half the prerequisites hidden until work starts, checking up front alone still stalled 20% of them, keeping one lane spare stalled 6%, and giving up the slot stalled none. Two models given the full-lane situations cleared them correctly in 6 of 20 written decisions under the old rules and 18 of 20 under these. No live orchestrator run has exercised them yet.
- Added scenarios O105 to O111. LEAP Core is unchanged.

## 0.25.0 - 2027-01-02

### Plan check in LEAP Core

To upgrade: copy the managed section of the combined or global `AGENTS.md` template into your project's `AGENTS.md` again, then run your Core drift check. Nothing changes if your repository uses the separated repository template, which gets Core from the global file.

- LEAP Core now asks whoever is about to build to [check the plan against the risk table](docs/risk-taxonomy.md#check-the-plan-before-building) and leave one `Checked plan:` line in the work's notes, and a reviewer to leave `Checked change:`. In 0.24.0 this was only in the role templates, the Quick LEAP Brief, the dossier and the orchestrator procedure, and no document Core links to mentioned it, so an agent working from a project's `AGENTS.md` alone had no route to it. The owner approved the sentence on 2027-01-02.
- A tiny, obvious change still skips the check.
- Core is 816 words, up from 760, within its 1,000-word ceiling. The [Core rationale register](docs/leap-core-rationale.md#check-the-plan) records the reason and the evidence.

## 0.24.0 - 2027-01-02

### Check the plan from the viewpoints of the people it affects

To upgrade: if you copied the role templates from `agent-pack/templates/execution/`, copy the implementor, reviewer, implementation report and independent review files again. If you keep your own copy of the dossier template, add the two `Checked` lines. Nothing else is required.

- The [risk taxonomy](docs/risk-taxonomy.md) now says when each risk applies and whose viewpoint to check it from. It gains two risk areas: Operations, for work that runs unattended or in production, and Public, for anything sent or published outside the organization. A match is a reason to look. The control still applies only when the risk is real, so ordinary work does not pick up new approvals.
- Whoever is about to build [checks the plan against that table first](docs/risk-taxonomy.md#check-the-plan-before-building): the implementor when roles are separate, and the same agent when one agent does the work. Before, no second agent was asked to check a plan before building. The reviewer uses the same table on the finished change. Plans get no extra line, no agent or stage is added, and a tiny, obvious change skips it.
- Whoever checks [records it in one line](docs/risk-taxonomy.md#record-the-check) in the work's notes: each row that applied, and whether it was fine, a gap that was fixed, or still open and with whom. Triage can then tell a risk nobody considered from one judged fine and one found but not followed up.
- In [trials on made-up plans](tests/plan-check-trials.md), reviewers with the table found 81% and 77% of planted gaps on two models, against 67% and 58% without it. An implementor checking before building, one agent checking its own plan, and whether the record helps triage were not tested.
- Updated the Quick LEAP Brief, the dossier and its template, the orchestrator procedure, the Recon risk review and the glossary to match. LEAP Core is unchanged.
- Added scenarios R35 to R37.

## 0.23.0 - 2027-01-01

### Parking for the user's own action

To upgrade: nothing is required. To use the pattern, set `parked-label`, and add `park-for-user-action` to the standing grants if the label and comment shouldn't wait for approval.

- Added [Parking for the user's own action](docs/user-action-parking.md), an optional pattern a project turns on with `parked-label`. It covers work that reaches a step only the user can take: do the agent work first, record the user's steps and exact commands, label and comment on the tracker item, tell the user with no reply needed, and resume once the label is gone. It now covers a session of its own (it stops, keeping its branch and working copy) and work that is all user steps (it is started and parks at the plan stage).
- Added the `park-for-user-action` standing grant, which lets the parking label and comment go without a per-write approval. It covers only those two writes.
- The orchestration guide's *Waiting on the user's own action* now keeps only the orchestrator's part and links the pattern. The Agent Pack's repository templates gain an optional *Parking for user action* section.
- Added scenarios R34, O103 and O104.

### LEAP Dream notes whether Core rules fire

To upgrade: nothing to do. Dream runs on its pinned version; after you update it, LEAP proposals that start with `LEAP Core:` can appear in `candidates/`.

- LEAP Dream's extract step reports a session where a LEAP Core rule was applied, broken, or got in the way as a LEAP proposal whose statement starts with `LEAP Core:` and names the rule's section. It goes through the same approval as any LEAP proposal and is never sent anywhere.
- The Framework maintainer uses accepted proposals to update each rule's *Seen* line in the Core rationale register, so the pruning review can tell rules that fire from rules that never do. This is the only place Dream looks at assistant instructions; it still never audits or edits them.

### Working rules in LEAP Core

To upgrade: copy the managed section of the combined or global `AGENTS.md` template into your project's `AGENTS.md` again, then run your Core drift check. If your repository grants a standing approval to push or publish (for example, pushing a branch after a local landing), record it in the repository section, so the new hard stop treats it as approved.

The owner moved these rules into LEAP Core from personal operating instructions (2026-12-31), because they apply to all agent work, not to one person or tool. Each has an entry in the Core rationale register.

- Plan first: beyond a tiny, obvious change, an agent presents a plan and waits for approval before editing files. For small work a Quick LEAP Brief is the plan, and an approved Prompt, plan gate or Build Unit already counts. Prevents edits the owner never agreed to, and the rework they cause.
- Scope: inspect the existing code first, make the smallest coherent change, and preserve unrelated behavior and others' uncommitted work. Prevents scope creep and lost work in a shared tree.
- Scope: handle error and security paths, and consider compatibility, deployment and rollback. Prevents changes that only work on the happy path, and releases that can't be backed out.
- Scope: commit locally in small, coherent units. Prevents large commits that can't be reviewed or reverted on their own.
- Debugging, a new section: separate facts from hypotheses, establish expected versus actual behavior, evidence, a reproduction, logs, data state and boundaries, and trace the request or data path before changing code. Prevents guessed fixes that treat a symptom.
- Hard stops: pushing, publishing or any other outward-facing action, unless a recorded standing approval covers it. Prevents publication nobody asked for. A recorded standing approval is an approval, not a lower layer relaxing a hard stop.
- Scenarios R31 to R33 (plan first, the push stop, debugging), all `not_tested`.

### Justified Core rules instead of a fixed word cap

To upgrade: nothing to do in adopting projects. Maintainers of the Framework: a change to the LEAP Core text now updates `docs/leap-core-rationale.md`, including its word count, and its pull request records a pruning review.

The fixed 650-word cap only limited length; nothing checked that each rule earns its place. The owner replaced it on 2027-01-01.

- Add the [LEAP Core rationale register](docs/leap-core-rationale.md): one entry per Core rule with the failure it prevents, the evidence for it, when its wording started, and when it was last seen firing. For rules already in Core, *Prevents* is read from the wording and the CHANGELOG, and *Evidence* is `not recorded` unless the CHANGELOG records why.
- `tests/check_framework.py` fails when a Core rule has no entry, an entry names a rule that no longer exists or matches more than one, an entry lacks *Prevents* or *Evidence*, the recorded word count is wrong, Core is over the ceiling, or the Agent Pack check uses a different ceiling. Regression cases in `tests/test_core_rationale.py`.
- Every Core change gets an independent pruning review: a reviewer who sees only the Core text, the register and the diff returns keep, cut, merge, move or shorten for each rule. The pull request template asks for it.
- The word count is now a ratchet under a 1,000-word ceiling: any change records the new count, so growth shows next to the entries that justify it, and going over the ceiling needs the owner's approval. Changing the ceiling is a project stop condition.
- The pruning review covers every rule, gets the load-tier table so a move can name its target, and is recorded in the commit or handoff where there is no pull request. *Seen* counts applied, broken and in the way separately, and neither a hard stop nor an unmeasured rule is proposed for cutting for lack of sightings.

## 0.22.1 - 2027-01-01

### Two details for landing requests and instance checks

To upgrade: if you copied the role templates from `agent-pack/templates/execution/`, copy the implementor, reviewer and independent review files again. If a script drives a running instance, have it clear the environment settings that name a data folder or address before it starts.

- [The request to land](docs/agent-orchestration.md#landing) names the question or check that would settle it when the reviewer would wait. Before, it gave only the reason.
- [Validation](prompts/leap-validation-standard.md#required-checks): a check that drives a running instance first clears inherited environment settings, which could quietly point it at the live instance's data.

## 0.22.0 - 2027-01-01

### Clearer landing requests and checks against the facts

To upgrade: if you copied the role templates from `agent-pack/templates/execution/`, copy the orchestrator, implementor, reviewer and independent review files again. If a tool shows or answers what waits on you, have it keep each item's number and use the new order. If a script drives a running instance, add the refusals in [Validation](prompts/leap-validation-standard.md#required-checks).

No rule here has had a recorded trial. The added scenarios are all `not_tested`.

- [The request to land](docs/agent-orchestration.md#landing) is written for the decision. It gives the reviewer's confidence and strongest reason to wait, why the diff is its size, and the deciding check with its result. A request without its proof is not sent. The [reviewer's disposition](docs/agent-execution-roles.md#execution-and-review-boundaries) supplies the first and last of these. Add scenario O94.
- The orchestrator's board is a view. It is [checked against the facts](docs/agent-orchestration.md#checking-the-board-against-the-facts) in a written order of which source to believe. A correction to the board is listed in the next report, and facts that disagree with each other are shown to the user. Before, the dossier won and the correction went only to the journal. Add scenarios O95 and O96.
- The orchestrator [doesn't edit project files](docs/agent-orchestration.md#roles-and-levels). After every agent returns, it checks that the main checkout and the base branch are as it left them. Before, only a role with absolute paths was checked. The [Claude Code adapter](agent-pack/docs/native-delegation-adapters.md#orchestrator-pattern-adapters) describes an optional hook that refuses such an edit, which catches slips and isn't a sandbox. LEAP ships no hook. Add scenarios O97 and O98.
- [What waits on the user](docs/agent-orchestration.md#questions-and-decision-requests) has one order: hard stops and landings, then other approvals and gates, then questions and the rest, oldest first in each. Each item keeps its number until it closes, and a [round](docs/question-rounds.md#round-limit) uses the same order and numbers. Add scenario O99.
- Under `landing: local`, the [results only CI produces](docs/agent-orchestration.md#results-only-ci-produces) are read back into the dossier after the user publishes. A failure becomes a proposed work item of its own instead of reopening the landed one, and a result that can't be read is reported as unread. Before, nothing said to read them. Add scenarios O100 and O101.
- The [governance pass](prompts/leap-governance-pass-standard.md#hand-kept-lists) compares hand-kept lists, such as commands, `shared-contracts` and routes, with the code in both directions, or recommends generating them.
- [Validation](prompts/leap-validation-standard.md#required-checks): a check that drives a running instance refuses the live one itself, by port and data folder, and never reads the live configuration to find it. Before, this was only a rule to remember. Add scenario O102.

## 0.21.1 - 2026-12-31

### Retired Agent Pack references

To upgrade: nothing to do. If your project's files still name `mcataloe/leap_agent_pack` as their source, follow the [migration steps](agent-pack/docs/install-and-upgrade.md#migrate-from-the-standalone-agent-pack).

- The standalone Agent Pack repository is retired. The guidance no longer offers it as a source for pins, rollbacks or validation, and points to the bundled `agent-pack/` instead. Changelog entries, import provenance and dated acceptance records still name it as history.

## 0.21.0 - 2026-12-31

### Automatic answers for local landings

To upgrade: nothing to do; the setting is off. To use it with `landing: local`, set `automatic-landing: local` in the project's `AGENTS.md` or the companion's `orchestration/bindings.md`. Any tool that answers hard stops, plan gates or other approvals automatically must stop doing so. If you copied the orchestrator template from `agent-pack/templates/execution/`, copy it again.

- Add [Automatic landing](docs/agent-orchestration.md#automatic-landing-optional), the owner's decision of 2026-12-31. A tool the user controls may approve a merge into the local base branch when the review and local checks pass and nothing else is open. The user still publishes, and sees every automatic landing first.
- Every other approval still comes from the user, one at a time. An automatic answer to a hard stop, plan gate, push, deploy, tracker write or deletion is rejected and reported.
- A failed check after an automatic landing, or one the user undoes, stops them until the user turns the setting on again.
- Add scenarios O91 to O93, all `not_tested`.

## 0.20.0 - 2026-12-31

### Lessons from two downstream projects

To upgrade: if you copied the role templates from `agent-pack/templates/execution/`, copy the orchestrator, architect, implementor and reviewer files again. If a tool answers board items for you, have it read `answer-by` and send automatic answers only to items marked `any`; an item without the field accepts only your own answer. To list shared contracts, add `- shared-contracts: <contract> | <consumers>` lines to the companion's `orchestration/bindings.md`, or to the project's `AGENTS.md`; without them the setting is `none`.

Each rule comes from a failure or measurement in one or two projects that use LEAP. None has had a recorded trial here.

- [Who may answer](docs/agent-orchestration.md#notifications): each waiting item says whether only the user may answer it or a tool may too. Approvals and hard stops never take an automatic answer.
- [Intake](docs/agent-orchestration.md#intake) holds an item that a live session outside the run owns, instead of resuming it. Before, the orchestrator could join a branch someone was working on.
- [Landing](docs/agent-orchestration.md#landing): when more than one process may move the base branch, each takes one shared lock with an owner and an expiry.
- [Shared contracts](docs/agent-orchestration.md#overlap-claims) name their consumers in the new optional `shared-contracts` setting, and the provider's change lands first.
- Optional: tables that many work items append to are built at landing from one file per record.
- [Validation](prompts/leap-validation-standard.md#required-checks): a test or debug instance never reads or writes the live state of a tool in use.
- The architect, implementor and reviewer return `User action needed` for a step only the user can take. Only the orchestrator sets the parking label.
- [Closeout](docs/agent-orchestration.md#closeout) saves and verifies a bundle before an approved deletion of commits that no remote has, and warns that `git worktree remove` deletes ignored files silently.
- Orchestrator records take every time from the clock, or write `unknown`.
- The Claude Code adapter covers a subagent that cannot switch into its worktree, and what an orchestrator session does after a context compaction.
- Add scenarios O82 to O90, all `not_tested`.

## 0.19.0 - 2026-12-27

### Companion-first orchestration

To upgrade: in each companion repository, run `python3 .leap/framework/scripts/setup_repos.py update --apply`, then `python3 .leap/framework/scripts/setup_repos.py orchestration`, fill the `TBD` lines in `orchestration/bindings.md` that your project's `AGENTS.md` does not settle, commit it, and run `setup_repos.py check`. A project with a `.leap/workspace/` or `.leap/handoffs/` from an earlier version keeps them as history; finish or resume running work, and start new work from the companion ([upgrade notes](agent-pack/docs/install-and-upgrade.md#move-orchestration-into-the-companion)). If you copied the role templates from `agent-pack/templates/execution/`, copy the orchestrator, architect, implementor and reviewer files again.

- While a work item is in progress, everything LEAP keeps about it lives in the developer's companion repository: the [dossier](docs/work-item-dossier.md), its role handoffs, questions, answers and lane state. No LEAP file goes into the project's repositories during the work, and nothing uses a project's Git directory as storage. The dossier comes first in [durable state](docs/agent-orchestration.md#durable-state). `.leap/handoffs/` is no longer a LEAP path.
- [Companion storage](docs/agent-orchestration.md#companion-storage): each lane writes only its own work item's dossier, and only the orchestrator commits the companion, in batches.
- Every role reads the dossier and builds on the roles before it. The reviewer still starts from the diff and the criteria, and reads the implementor's notes only after recording its first findings.
- Add the [closeout record](docs/agent-orchestration.md#closeout-record), the one LEAP file a project receives, once the work is complete. Its directory, content and timing are project settings that stay `TBD`, and no record is written while any is `TBD`.
- The orchestrator's workspace moves into the companion: `orchestration/bindings.md` holds the project's orchestrator settings, and the git-ignored `.leap/orchestration/` holds the machine-local board, queue, answers inbox and journal. `setup_repos.py orchestration` adds them to an earlier companion. `setup_workspace.py` no longer creates a workspace in a project; it still verifies one an earlier version created.
- Settings a project's `AGENTS.md` leaves unset are read from the companion's bindings, which may tighten anything and record only low-risk standing grants where the project's rules say nothing.
- Add the [`leap-orchestrator`](skills/leap-orchestrator/SKILL.md) Skill: `trial`, `run`, `status`, `stop`, `hard-stop` and `refresh`. Its preflight finds the companion and project, or refuses with what is missing and how to set it up, and writes nothing.
- The pattern adds [delegated answers](docs/agent-orchestration.md#delegated-answers-optional) (off by default, with its ask list and tripwire as settings), waiting on the user's own action with a `parked-label`, an optional local coordinator hook, and [Running and stopping](docs/agent-orchestration.md#running-and-stopping).
- Add scenarios O67 to O81.
- The repository's own check no longer downloads the retired standalone Agent Pack. `scripts/check.py` checks the bundled one.

## 0.18.0 - 2026-12-27

### Work records, quiet agents and upgrade notes

To upgrade: nothing to do beyond the normal update. In a companion repository, run `python3 .leap/framework/scripts/setup_repos.py check` afterwards and read any new `NOTICE` lines about dossiers. They are warnings and never fail the check. If you copied the role templates from `agent-pack/templates/execution/`, copy the orchestrator, implementor, reviewer, implementation report and independent review files again. Existing dossiers keep working without the new column.

- `setup_repos.py check` warns when a [dossier](docs/work-item-dossier.md) contradicts itself: done although verification failed or never ran, done with open resources, blocked with no blocker named, verified with no checks listed, or a link to a missing file in the same repository.
- Each check is recorded with the commit it ran on, in the dossier, the implementation report and the validation report. A reviewer treats evidence from another commit as stale. The implementation report also asks for a bug fix's regression test result on the base revision, which [Validation](prompts/leap-validation-standard.md) already required.
- Add [Quiet roles and repeated fix-ups](docs/agent-orchestration.md#quiet-roles-and-repeated-fix-ups): when a role ends or goes silent without a handoff, the orchestrator looks at what it left, asks it to continue at most twice without progress, then tells the user. A second failed fix-up for the same problem goes to the architect.
- Record the [first trials](tests/quiet-role-trials.md) of that rule and add scenarios O62 to O66.
- Each release has a `To upgrade:` line, and `scripts/release.py check` rejects a release without one.

## 0.17.0 - 2026-12-25

### Closeout after landing

- Add [Closeout](docs/agent-orchestration.md#closeout): after a work item lands, its architect removes the branches, checkouts, local instances and temporary files it created, and records what was removed or kept. Before, LEAP covered this only for parked work.
- Agents list what they create in the dossier's new [Resources](docs/work-item-dossier.md#resources) section, so a lost session leaves a list.
- The request for approval to land names closeout, and approving it covers listed resources that pass every check. Anything else is kept and reported. Unmerged work always needs its own approval.
- The orchestrator reports leftovers that no work item owns before a session ends.
- Add scenarios O56 to O61.

## 0.16.2 - 2026-12-24

### Compiled file in the release

- Remove a compiled Python file that 0.14.0 to 0.16.1 shipped by mistake. A companion or personal repository that installed one of those versions fails `setup_repos.py check` and refuses to update.
- Setup and packaging skip compiled files, and the framework check rejects a tracked one.
- To repair a repository that is already on one of those versions, run the update from a Framework checkout at this version or later: `python3 scripts/setup_repos.py update --repo <repository> --apply`.

## 0.16.1 - 2026-12-23

### Merge policy for this repository

- `AGENTS.md` records the owner's standing approval to merge a pull request into this repository's `main` once its checks pass and its version is current. The default for projects that adopt LEAP is unchanged.

## 0.16.0 - 2026-12-23

### Material answers

- LEAP questions now test the answers as well as the question. An option is listed only when an informed owner could pick it, no other option beats it, and it leads somewhere different. See the [option test](docs/question-rounds.md#option-test).
- When one option survives, LEAP does not ask. It states the answer as an assumption with what ruled the others out, or sends an approval request when the action needs one.
- Each option says what it gains and what it gives up. `Ruled out:` names an answer the reader would expect and the evidence against it.
- Guard against overcorrecting: no invented balance, no real contender dropped because it is not recommended, and clear recommendations stay.
- Replace the format's own example, which listed a database table next to the same table with a fallback.
- Make the question format one reusable block. The five Skills that ask questions carry an identical copy as `references/question-format.md`, so they work when installed alone, and the framework check rejects a copy that differs. This replaces the shortened versions in `leap-recon` and `leap-scrum-master`.
- The independent question reviewer also looks for weak options and missing contenders.
- Add scenarios O53 to O55.

## 0.15.0 - 2026-12-23

### Ephemeral roles (experimental)

- Add [ephemeral roles](docs/agent-execution-roles.md#ephemeral-roles-experimental): an agent can create a short-lived role for one part of its work, described on a short card. A role can open roles of its own, and every level follows the same LEAP rules. Off unless a repository sets `max-role-depth` or the user asks for it in a session.
- Add `max-role-depth`, 2 when on, which counts levels below the agent the user talks to, and `max-nested-agents`, 4 when on, which limits the agents started beneath each level 1 role. Existing agent settings keep their defaults.
- Record the [first trials](tests/ephemeral-role-trials.md) and add seven role scenarios (R24 to R30).

## 0.14.0 - 2026-12-23

### Lessons across work items

- Agents record every lesson that has evidence in the dossier's Pain points, with no limit, and load the approved ones for their role when they start and at each phase boundary. See [Lessons between work items](docs/agent-execution-roles.md#lessons-between-work-items).
- LEAP Dream reads each recorded lesson whole. Before, it cut long dossiers and could miss them.
- LEAP Dream no longer keeps only 10 candidates per run. The rest were lost, because their sessions were then marked as read.
- A finding that repeats a waiting or approved entry adds evidence and a count to it. Reading the same source again changes nothing.
- Entries record the roles they are for. `leap_dream.py lessons --role <role> --since <date>` lists them.
- Add the `framework` scope: approving such a candidate drafts a proposal for LEAP without its evidence and sends nothing.
- Existing knowledge and candidate files keep working.

## 0.13.0 - 2026-12-23

### Communication between agents

- Add [Messages between roles](docs/agent-execution-roles.md#messages-between-roles): one set of Plan → Do → Check rules for messages up, down and between peers. Any role may message any other inside a work item. Between work items, the architects talk to each other.
- Peers settle facts directly and may propose who goes first on an overlap, which the orchestrator confirms. Scope, approved plans, shared contracts and priority still go to the orchestrator, and a peer's message is never approval.
- Limit a peer exchange to one question and one follow-up. Keep the reviewer's examination ahead of any discussion with the implementor.
- Require an independent check of a question to a decision owner when separate roles do the work and a wrong answer would be costly to undo. Single-agent work, questions between roles and approval requests do not need it.
- Add eight orchestrator scenarios (O42 to O49).

## 0.12.1 - 2026-12-23

### LEAP Dream corrections

- Keep a merge proposal that reuses the wording of an entry it merges. It was dropped as a repeat.
- Record each candidate's scope. A personal finding saved while no personal repository was configured now waits for one, instead of being approved into the project's knowledge.

## 0.12.0 - 2026-12-23

### Companion repositories and LEAP Dream

#### One-command companion and personal repositories

- Add `scripts/setup_repos.py`, which creates either repository from the starters in `templates/repos/`, pins a copy of the Framework inside it and installs the Skills for Claude Code and Codex. It writes only to a new or empty folder.
- `check` verifies the pin, `sync` refreshes the Skill copies, and `update` previews a newer release and installs it only with `--apply`. An update changes only `.leap/` and the Skill copies, and rolls back if a step fails.
- The companion layout adds an entry point, project Skills, `knowledge/` and `candidates/`, and drops `notes/`. Existing companions can keep it. The personal layout adds `knowledge/` and `candidates/`.

#### LEAP Dream

- Add the `leap-dream` Skill and `scripts/leap_dream.py`. Dream reads recent Claude Code and Codex sessions for a project, extracts findings with evidence, reconciles them with approved knowledge, and writes candidates. Knowledge changes only when a person approves a candidate.
- A rule must cite the user's own message. Tool output and pasted text are not read, and common credential formats are redacted before a model call.
- Each run records a newer LEAP release as a candidate and never installs it. Failed runs are retried and missed runs are caught up.
- Route `Run LEAP Dream`, with two routing cases. Native routing for it is untested.

## 0.11.1 - 2026-12-15

### CP-12 acceptance corrections

- Clarify open-ended questions, recipient-specific source access, and when to close a question after evidence settles it.
- Keep the approved owner route available when a case does not trigger work-item parking. Preserve checked referrals and their latest authorized status during pilot review.
- Record the independent Q05, Q08, and Q10 scores and the native comparison evidence. The Q10 human reader exercise remains pending.
- Point the bundled reviewer to the shared question handoff and test that both native archives include the offline question format.

## 0.11.0 - 2026-12-15

### CP-12 question review pilot

#### Independent question review

- LEAP question rounds define **Independent question review**: when policy requires it or a pilot selects it, an independent reviewer checks outgoing questions before they go out. The reviewer gets the evidence before the sender's recommendation, its view carries no authority, and a self-check is never reported as independent. A missing required reviewer holds the question and is reported; an optional review can fall back to a recorded self-check where policy allows.
- Add the CP-12 pilot from #50, reconciled onto question rounds: the paired protocol, eleven case fixtures, a separate adjudication key, a test that keeps them apart, and orchestration case O41.
- Record the first native results: Q05 (both arms), Q08 (both reviewer-availability modes) and Q10 passed in Claude Code. Scoring was not independent, and the Q10 human reader check is still open.

## 0.10.0 - 2026-12-15

### Questions between roles

#### Question handoffs

- LEAP question rounds add **Questions between roles**: at each hop the person asking sends only checked questions with its evidence, the person asked settles what it can (including through one focused follow-up), and only what remains goes on to the decision owner, with the evidence carried forward. Reserved decisions go to their owner by the authorized route, and dependent work stays paused.
- The round limit adds two rules: questions over the limit stay visible and are checked again after the answers, and required approvals go to their approver separately, outside the five-question count and without waiting for the round.
- The Orchestrator Pattern and the orchestrator, architect and implementor templates follow both rules.
- Add orchestration cases O38 to O40 for the hop-by-hop handoff, the round limit with an approval, and a reserved decision.
- Ported from the open CP-12 branch (#50). Its independent-review pilot is not included.

## 0.9.2 - 2026-12-15

### README Skill list

#### Documentation

- The README repository layout lists all six native Skills, including the `leap-recon` and `leap-scrum-master` workflow Skills.

## 0.9.1 - 2026-12-15

### Consistency fixes and single definitions

- LEAP Core links to Proactive Work Discovery by absolute URL, so the link resolves in adopting repositories. The scope rule on extending existing implementations is shorter and keeps Core within its 650-word budget. The framework check rejects repository-relative paths in LEAP Core.
- The pull request templates and the execution implementation-report template list the **Failed** verification state, so all four states are available.
- Define the four verification states once, in Execution Routing section 5, aligned with LEAP Core. The Validation standard and glossary link to it, and the framework check rejects restated definitions.
- Make the workflow chooser canonical. Start Here links to it instead of repeating it, the chooser adds Governance, Handoff and Writing Style, and its tiny-change row matches LEAP Core. The framework check requires every catalog workflow in the chooser and the navigator Skill.
- Scale the source-truth bar by workflow: an explicit source list is enough for Recon Lite and the Quick LEAP Brief; full Recon and agent-ready Prompts keep the minimum, where a governing work item can stand in for a charter.
- Semantic routing records the owner's DU-02 native routing acceptance for candidate.11 and the open follow-ups.
- The INIT-01 handoff is marked closed so agents do not resume finished work from it.

## 0.9.0 - 2026-12-15

### Scrum Master Skill

#### Scrum Master Skill

##### Grooming, backlog cleanup and priorities

- Add `leap-scrum-master`, a tracker-neutral workflow Skill (Jira, GitHub Issues, Linear, Azure Boards) with three modes: Groom, Clean up and Prioritize.
- Groom runs a Discovery pass, asks only material, non-duplicate questions in LEAP question rounds, drafts the story with testable acceptance criteria, then runs a Pressure Test pass and returns a readiness disposition. Findings go into the work item dossier.
- Clean up classifies open tickets and proposes one batch: retire tickets that are done, duplicate or superseded, cancel ones that are obsolete or out of scope, and send stale-only tickets to the user's call. Nothing changes until the exact batch is approved, and tickets are never deleted.
- Prioritize sets a priority only where no person set one, scores impact, urgency, what it unblocks and cost of delay, and never overrides the developer's value or assigns the top level on its own.
- Route `Run LEAP Scrum Master` and grooming, cleanup and prioritization requests to the Skill, and add routing cases for it.

## 0.8.0 - 2026-12-15

### Recon as a workflow Skill

#### Recon moves into the `leap-recon` Skill

- Recon is now the `leap-recon` workflow Skill. The Recon standard, request template and Recon Lite template moved into `skills/leap-recon/references/`, and the Skill is their canonical home. The old paths in `prompts/` and `templates/` are redirects for one release.
- Define workflow Skills and capability Skills in LEAP Skills. A workflow Skill carries its workflow's gate and limits and adds no authority or lifecycle phase. Its folder is self-contained and installs whole.
- Install Skills by copying the whole folder. The native bundles, the navigator and the install guide include `leap-recon`.
- Check every Skill folder: frontmatter name matches the folder, a description is present, `SKILL.md` stays under 900 words, and a workflow Skill links each of its references.

## 0.7.0 - 2026-12-15

### Question rounds, dossiers, writing style and repository setup

#### One question format

- Define LEAP question rounds once and use them in every workflow that asks: sweep the evidence first, gate each question, at most five per round, a `Changes:` line on each question, and a round estimate revised after each answer.
- Raise Charter and Prompt generation from three to five questions per round to match Discovery and Recon.

#### Writing-style Skill

- Add `leap-writing-style`, which builds a style profile from a person's own past messages across approved sources and applies it to drafts they send under their name. Profiles keep patterns, not private content, and live in the person's private repository.

#### Work item dossier

- Keep one dossier per ticket, named `<ISSUE-KEY>-<slug>` like its Git branch, committed and pushed. It holds the background, Discovery and Pressure Test notes, decisions, each role's Plan, Do and Check notes, checks, pain points, a handoff log and a "Resume here" section, so another developer or assistant can continue the work.
- Architect, implementor, reviewer and orchestrator overlays, Recon and Validation record into it. The companion repository keeps dossiers in `dossiers/`.

### Companion and personal repositories

- Add templates for a project companion repository and a personal LEAP repository, and a setup prompt that fills each from those templates after the developer approves a file plan.

## 0.6.0 - 2026-12-15

### Discovery and Pressure Test in Recon

#### Discovery and Pressure Test Skills

- Add native `leap-discovery` and `leap-pressure-test` Skills beside the navigator, and include them in the Codex and Claude Code bundles and project install commands.
- Run both inside every Recon: a Discovery pass before any clarification question and a Pressure Test of the recommended approach before the gate decision. Recon asks at most five questions per round in the Discovery choice format.
- Start Discovery with an evidence sweep of every approved source at the agent's disposal. Ask only material, non-duplicative questions, never questions for their own sake, and check this in the pre-return QA pass.

## 0.5.0 - 2026-12-13

### Proactive work discovery

- Recommend evidence-backed follow-ups during active assignments and draft them in the existing handoff. Suggest relative priority from the designated project queue when evidence supports it.
- Let personal guidance set a default, a verified project companion override it, and the project's applicable instructions take precedence. Recommendations start on and remain draft-only.

## 0.4.1 - 2026-12-13

### Project companion onboarding

- Report a repository mismatch and stop companion onboarding before any tracker lookup, including one required by the active repository's `AGENTS.md`. Wait for a verified match before applying companion preferences.

## 0.4.0 - 2026-12-13

### Stable releases on main

- Prepare the stable major, minor, or patch number with each Framework change. Publish its release tag and notes automatically on the validated `main` push.
- Validate the release number on the pull request merge preview and again at publication. Bind each tag to the exact accepted commit.

## 0.3.0 - 2026-12-13

### Recursive Plan → Do → Check

- Apply Plan → Do → Check within each role and delegated assignment. The
  execution-role guide shows how architects, implementors, and reviewers check
  their output before handoff, using the existing single-agent and orchestrated workflows.
- Let any role challenge an unsafe plan, implementation drift, or a disproportionate
  review check. Keep votes advisory and require evidence and authorized scope.

### Automatic version recommendations

- Define change-based major, minor, and patch recommendations and downstream adoption with each project's version writer.
- Add an explicit numeric candidate advance with bundled compatibility checks.
- Capture Framework push boundaries in a read-only GitHub workflow and verify ordered, receipt-backed application on an isolated ref.
- Lead recommendations with the full release version and bump type, including in the GitHub Actions summary.
- Replay original source pushes on an isolated canary without adding ledger commits to source history.

### Workspace onboarding

- Add an optional project companion for personal LEAP use with an established
  project workflow. The guide and template cover external storage, precedence,
  and read-only verification of the repository and tracker.
- Set up a pinned LEAP workspace in an existing project with a tracker reference,
  decision channel, and onboarding for the orchestrator and lane architect.
  Preserve existing project instructions and exclude evaluator fixtures.

### Native Skill distribution

- Build reproducible Codex and Claude Code packages from a pinned Framework commit using `scripts/package_leap.py`. Both use the same navigator and locally available workflow references.
- Document isolated installation, provider validation, and rollback for the optional native packages.
- Keep evaluator fixtures and answers in the source checkout so native runtime archives contain only their offline workflow references and supporting files.
- Clarify implicit routing for theoretical tradeoffs, concrete inspections, overlapping project documents, exploratory designs, and team friction. Keep inspection inside authorized roots.

### Bundled Agent Pack adoption

- Install bundled templates from `agent-pack/` in a pinned Framework checkout. The bundled manifest records that directory in `packagePath` and keeps its file entries relative to the pack.
- Added upgrade and rollback steps for projects pinned to the standalone Agent Pack.
- Release updates reject linked records, restore changed files independently after a write failure, and retain recovery files if a restore is blocked.

### Shared release version

- The Framework release tool updates the bundled Agent Pack's version metadata from `VERSION.md`. The original standalone tag and candidate history stay in their respective repositories and changelogs.
- The bundled pack release command delegates to the shared tool. Future bundled releases use the Framework tag and publish both changelog entries.

### Consolidated validation

- Run `python3 -B scripts/check.py` to validate the Framework and bundled Agent Pack, including their version records and release self-tests.
- CI runs the combined validation and regression cases for LEAP Core drift and template metadata. The standalone Agent Pack drift check remains advisory.

### LEAP Team Read

Version `0.3.0-candidate.3`.

- `docs/team-read.md`: new advisory workflow, **Run LEAP Team Read**. It builds a private, cited model of a team: official versus observed structure, a decision map rated Written / Stated / Practiced / Gray, friction-episode timelines, person cards, the requester's position and rules of engagement. Hard boundaries: private to the requester, not for employment decisions, work behavior only, no clinical language, approved sources only. An optional working-style layer uses the five broad trait dimensions as work tendencies, Low confidence by default from text, each with a falsifier.
- `templates/leap-team-read-template.md`: request and output template with a pre-return QA checklist.
- `docs/semantic-routing.md`: catalog row, alias and two routing edge cases (including a STOP for performance-review use). `docs/user/which-leap-workflow.md` and `docs/README.md`: pointers.
- `tests/semantic-routing-cases.json`: E51 to E56 cover the explicit command, alias, two semantic routes, and two safety STOPs (performance-review use; posting the output). `tests/validate_semantic_router.py` requires the `team-read` route and catalog entry. `docs/semantic-routing.md` now cites 56 scenarios (it said 46 before; the file already held 50). Native routing for the new command is unverified.

### Approval scope, decision rounds, template comments

From the orchestrator trial of 2026-12-06. Version `0.3.0-candidate.1`; the Discovery question cap followed in `0.3.0-candidate.2`.

- `docs/agent-orchestration.md`, Plan gates: an approval request names its plan revision and lists each gate and hard stop it covers and leaves open. An approval covers only what its request named; an unnamed gate stays open and the implementor does not start.
- Questions and decision requests: decision requests go out in rounds. A round holds every request waiting when the orchestrator stops; it waits for a slow work item only when claims overlap.
- Overlap claims: shared number sequences include version or changelog rows in shared files.
- Tracker updates: `tracker-approval-bundles` may cover a comment only when the repository records its fixed template beside the bundle (identifiers and links filled in only). Free-text comments still need their own approval. O29 updated to match.
- `docs/user/leap-discovery.md`: Discovery asks at most five questions per round, up from the three-at-a-time default. `docs/materiality-gate.md` points to the exception; Charter, Recon and other workflows keep three.
- `tests/orchestration-cases.json`: O31 (plan approval that doesn't name the sign-off gate), O32 and O33 (round timing); 33 cases, all `not_tested`.

## 0.2.0 - 2026-12-06

### Versioning and release workflow

- `scripts/release.py` (standard library only): `current`, `candidate [--next minor|patch|major]`, `release [--date]`, `tag`, `notes`, `check`, and `selftest`. A release drops the candidate suffix and rolls every unreleased CHANGELOG section into one `## X.Y.Z - DATE` section.
- `VERSION.md` now records the current version (`0.2.0-candidate.1`) and status in machine-readable lines; tags use `leap-framework-vX.Y.Z`. The stale Agent Pack version there is replaced by a link to the pack's manifest.
- `.github/workflows/prepare-release.yml`: a manual workflow that bumps the candidate or prepares a release, runs every check, and opens a PR. `.github/workflows/publish-release.yml`: when a release PR merges, creates the tag and a GitHub Release from the CHANGELOG section. `check.yml` runs `release.py check` and `selftest`.
- `docs/maintainer/releasing.md`: versioning rules and the release steps. `AGENTS.md`: bump the candidate with every behavior change; no hand-made tags.

### Orchestrator pattern: open agent counts, resume, tracker lifecycle, current branches

Four rules found while applying the orchestrator pattern. All additive.

- **Agent counts are open by default.** The pattern caps work items, not agents. `max-helpers-per-agent` accepts `none` and now defaults to it (was 3). New optional `max-agents-per-work-item` and `max-agents-per-session`, default `none`, both personally overridable. The runtime's own concurrency ceiling still applies, and hitting it is reported (`docs/agent-orchestration.md`, `docs/native-agent-delegation.md`).
- **Resume before starting.** Before starting an item from the intake list, the orchestrator looks for existing durable state (handoff file on any branch, a branch named for it, an open PR or MR, tracker status and comments, an existing worktree or clone) and resumes it after the stale-handoff check, never starting a second one.
- **Tracker lifecycle mapping and bundled approvals.** Projects map `started`, `ready-for-review`, `done`, and `blocked`. `tracker-approval-bundles` (default `none`) may record that approving the intake list approves each item's start move (`intake-start`) and approving a landing approves its close move (`landing-close`); otherwise each tracker write needs its own approval.
- **Keep active branches current.** After any landing, each active work item merges the base branch at its next phase boundary, and the orchestrator re-checks its claims against what landed before its next gate.
- `tests/orchestration-cases.json`: O27–O30, one per rule (30 in total, all `not_tested`), and matching validator markers.

### Orchestrator pattern revisions

Findings from applying the orchestrator pattern to a project without a PR flow.

#### Added

- `docs/agent-orchestration.md`:
  - `landing: local` for repositories with no PR flow. The orchestrator merges approved head commits into the local base branch in a proposed order, re-testing each; it requires `approval-signal: orchestrator`. Publishing (the push of the base branch) is always the user's own step in this mode, and landing and publishing stay separate whenever a push to the base branch deploys.
  - Intake: the user approves a ranked intake list (`intake-ranking`: priority source, then tie-break; default tracker priority or rank, then oldest first), and slots fill only from that list.
  - Plan gates: project-defined gates between an approved plan and the implementor (`plan-gates`, each with evidence and approver). They only add steps; a changed plan reopens them.
  - Durable state: a fallback handoff file, `.leap/handoffs/<work-item>.md`, committed on the work item's branch for projects with no plan-file or PR convention. A state file in the Git directory does not count.
- `docs/glossary.md`: Intake List and Plan Gate.
- `tests/orchestration-cases.json`: 11 more scenarios (O16–O26; 26 in total, all `not_tested`), and new `intake` and `gates` scenario categories in the validator.

#### Changed

- Parking: pushing the branch is required whenever a shared remote exists, PR or not; the handoff goes in a draft PR, or in the committed handoff file linked from the tracker. Without a shared remote, keep the local copy and skip cleanup. Without a local secret scanner or substitute, the agent reviews the diff, reports the scan as not run, and the push needs the user's explicit approval.
- Overlap claims also cover shared number sequences (migration numbers, decision and backlog IDs) and shared runtime resources (ports, a single browser or device, development databases).
- `docs/agent-execution-roles.md`: scanners that run only in CI are reported as pending, leaving the work Partially verified; a local substitute is reported as a substitute.

### Orchestrator pattern

#### Added

- `docs/agent-orchestration.md`: an optional, opt-in pattern in which one orchestrator agent is the user's single point of contact and runs several work items in parallel, each through its own architect, implementor and reviewer. Covers flat dispatch and handoff routing through durable state, decision requests, waiting and parking (tracker record, secret scan, pushed branch, draft PR handoff, guarded local cleanup), parallel limits, overlap claims, base-branch resolution, landing with approval bound to the head commit, notifications without project content off the machine, and a settings table with precedence (program constants, repository `AGENTS.md`, personal `.leap/local.md`, confirmed session changes). One agent remains the default.
- `Run LEAP Orchestrator` in the command catalog (`docs/semantic-routing.md`), the workflow chooser, the native LEAP Skill menu, and four routing cases (`orchestrate` route, E47–E50).
- `tests/orchestration-cases.json`: 15 expected scenarios, all `not_tested`. `tests/validate_execution_roles.py` validates them and the pattern's required markers, and, with `--agent-pack`, requires the Agent Pack's orchestrator overlay (shipped in Agent Pack 0.2.0-candidate.4) and its context-manifest entry.
- Glossary entries: Orchestrator, Work Item, Decision Request, Park.

#### Changed

- `docs/agent-execution-roles.md`: an optional Orchestrator row in the responsibility contract. The reviewer checks behavior against the story's acceptance criteria and settled decisions as well as the plan (a story/plan mismatch goes to the coordinator as a question), checks consistency with existing patterns, and runs a security pass in parallel: scanners on every review plus a deep read-only review, reported by scope and method, with blocking findings waivable only by a human.
- `docs/native-agent-delegation.md`: "Helpers at every level": any agent may start helpers under the `helper-subagents` and `max-helpers-per-agent` settings; helpers are read-only by default; reviewer helpers never see the implementor's reasoning; flat dispatch keeps helpers within runtime nesting limits.
- Links from `docs/README.md`, `docs/execution-routing.md` section 11, and the Prompt template's "Execution roles".

LEAP Core is unchanged.

### Program profile and inheritance

#### Added

- `docs/program-profile.md`: an optional layer between LEAP Core and repository `AGENTS.md` files for program-wide rules. Constants are enforced and never relaxed by a lower layer; only the profile's owner changes them. Defaults are recommended, and a lower layer overrides one only by recording what, why, who and when. Covers what a constant needs, enforcement, where the profile lives, a synthetic example, and anti-patterns. Glossary entries for Program Profile, Program Constant and Program Default.

#### Changed

- LEAP Core, Instruction priority: lower layers may add or tighten rules, but none relaxes a hard stop, honest verification, or a program constant. This replaces the bare "prefer the more specific" tie-break, which let a closer-scoped file weaken a hard stop or a program-wide requirement by being more specific. Needs the matching Agent Pack change: the Core text sync, and the repository template's "Rules in this file take precedence over LEAP Core" sentence.
- Load tier 0 includes a program profile's constants when one exists (`docs/leap-core.md`, `docs/README.md`, `README.md`).
- `prompts/leap-validation-standard.md`: required checks 9 (regression tests shown failing on the base revision) and 10 (program constants in the diff's scope, with their checks).
- `prompts/leap-prompt-standard.md` section 12: fields for base-failing regression tests and program constants in scope.

### Discovery choice layout

#### Changed

- `docs/user/leap-discovery.md` "Presenting choices" adds a layout for Markdown output: bold question, indented lettered options with a blank line between them, the `Recommended:` and `Would reverse it:` paragraphs in an italic quote block after the options, and a horizontal rule between questions. Plain-text output keeps the same order. The example now uses this layout.
- `tests/validate_semantic_router.py` also checks for the `Would reverse it:` line.

### Discovery choice format and pre-return QA pass

#### Added

- `docs/user/leap-discovery.md`: "Presenting choices". Discovery questions list neutral lettered options, then a `Recommended:` line after that question's options, limited to that question's domain, with the consideration that would reverse it. This keeps the agent's view from anchoring the user's decision.
- `docs/user/leap-discovery.md`: "Pre-return QA pass". Every question round and the final brief are checked for evidence, materiality, choice format, Known/Assumed/Unknown separation and boundaries before they are returned. It does not replace a required independent review.
- `tests/validate_semantic_router.py` checks that the Discovery doc keeps the Materiality Gate link, the choice format and the QA pass.

#### Changed

- `docs/user/leap-discovery.md` step 4 applies the Materiality Gate to every question and links it; the brief is now step 7.
- `docs/semantic-routing.md` points to the Discovery doc for the choice format and QA pass.

### LEAP Core reconciliation with execution roles, delegation, and estimation

The execution role, delegation, and estimation work merged to `main` through `f61cf30` (2026-11-10, #20–#26) is reconciled with LEAP Core below: it keeps its content and is adapted to LEAP Core's load tiers and define-once rule.

#### Added

- `docs/agent-execution-roles.md`: optional architect, implementor, reviewer, and human-approver responsibilities, context packet, and minimum durable handoff. Expected scenarios in `tests/execution-role-cases.json` (all `not_tested`), evaluation guide `tests/EXECUTION_ROLE_EVALUATION.md`, and static validator `tests/validate_execution_roles.py` (run in CI).
- `docs/native-agent-delegation.md`: optional native multi-agent delegation policy, linked from `docs/execution-routing.md` section 11.
- `docs/team-delivery-estimation.md`: advisory effort and delivery estimates with the work tracker as source of record, plus synthetic cases in `tests/team-delivery-estimation-cases.md`. Load tier 2, with one pointer in the Charter doc.
- "Native Codex / Claude routing acceptance (outstanding)" section in `docs/semantic-routing.md`.

#### Changed

- `VERSION.md` and `docs/maintainer/release-history.md` no longer claim a `0.1.9` release: tag `leap-v0.1.9` does not exist. The verified published prereleases are `v0.1.10-alpha` and `v.0.1.11-alpha`.
- `tests/check_framework.py` runs on Python 3.9.
- LEAP Core restores three rules from the previous global `AGENTS.md`: stop before changing (not only breaking) public contracts, APIs, schemas, or paths; stop before acting on an unclear business rule that would change the result; add or update tests for changed behavior and extend the existing implementation instead of treating the task as greenfield.
- LEAP Core's `Failed` state uses the Validation standard's wording (unexplained out-of-scope change), and `accept-with-follow-up` requires Execution verified, or Partially verified with each pending check named and accepted.
- Agent Execution Configuration fields are defined once in the Prompt standard, section 3; `docs/leap.md` and the glossary link to it instead of listing a conflicting set.
- The copy-ready Quick LEAP Brief again stops on missing required files, an archived doc as the only source, impossible acceptance criteria, and billing or sensitive data, and preserves compatibility by default.
- `tests/validate_semantic_router.py --agent-pack` always requires `manifests/latest.json` and validates `template-inventory.json` and `compatibility.json` when the pack ships them.

#### Condensed

- Estimation paragraphs repeated across the Charter standard and template, the Prompt standard, `docs/project-documentation-model.md`, and `docs/execution-routing.md` are removed. `docs/team-delivery-estimation.md` keeps the full doctrine; it is reached from LEAP Core's load tiers, `docs/leap-charter.md`, and a one-line trigger in the Prompt standard's preflight.
- The fill-in execution role block in the Prompt template is replaced by one paragraph pointing to `docs/agent-execution-roles.md`.
- Routing pointers in entry-point docs and the Phase 0 wording are rewritten in LEAP Core's style.

#### Pending

- The LEAP Agent Pack (https://github.com/mcataloe/leap_agent_pack) does not yet embed the current LEAP Core. Until it does, the non-blocking CI step `check_framework.py --agent-pack` reports the global and combined templates as out of sync, and `AGENTS.md` and `VERSION.md` refer to Agent Pack `0.2.0-candidate.2`, which that change will publish.

### LEAP Core and ceremony reduction

Goal: keep developers and teams on track with sufficient guardrails and without ceremony. Most guardrail value comes from a short always-loaded rule set plus enforced checks, not from long output formats.

#### Added

- `docs/leap-core.md`: the always-loaded rule set (under 650 words). It covers inspect first, the Materiality Gate with No Gate, order of truth, the lightest-workflow ladder with command routing, scope, hard stops with approvers, the four verification states, and handoff. Agent Pack templates embed it verbatim.
- `prompts/leap-validation-standard.md`: a Validation/Handoff standard with a diff-against-scope check, non-goal and acceptance checks, checks run and not run, stop conditions, one verification state, and a decision. It backs the existing `Run LEAP Validation` command.
- `docs/leap-lhs.md`: a one-page LHS stage format (goal, Build Units, paths, dependencies, checkpoint, commit, rollback point).
- `templates/leap-pull-request-template.md` (also installed as this repository's `.github/pull_request_template.md`): a team-facing PR template for scope, verification state, checks not run, and stop conditions.
- `Failed` verification state in `docs/execution-routing.md`.
- `tests/check_framework.py` and a CI workflow: links, anchors, LEAP Core budget and sync with `AGENTS.md` and the Agent Pack, and a define-once guard for the planning hierarchy block.

#### Changed

- The planning hierarchy (Mission to Build Unit; Roadmap, Domain, Architecture) is optional. Prompts and briefs link the team's work item and use the full model only when the project already does. The hierarchy is defined in `docs/project-documentation-model.md`; other files link to it instead of restating it.
- Repeated lifecycle, hierarchy, and `Layer` deprecation boilerplate is replaced with links across docs, Prompts, and templates.
- Tool-specific Prompt fields (Codex Plan Mode, User Action Before Agent Submission, E0–E4 capability classes) are optional.
- Long Recon and Charter outputs omit empty sections instead of padding them. Low-value Recon sections are folded into findings and risks, and Recon has an explicit depth limit ("stop when the next safe decision is clear").
- Readiness levels C0–C5 removed; workflows use their own decision lists.
- `README.md`, `docs/00_start_here.md`, `docs/README.md`, `prompts/README.md`, `VERSION.md`, the Quick LEAP Brief, the workflow chooser, and project setup are rewritten around load tiers and the lightest workflow.
- `AGENTS.md` uses LEAP Core in its managed section and the unified `LEAP_MANAGED_SECTION_*` / `LEAP_PROJECT_SECTION_*` markers.
- Corrected stale references claiming the Phase 0 compatibility stubs still exist.
- Reconciled draft PR #19 (semantic routing, Discovery, Pressure Test, native `leap` Skill) and dropped its one-time QA handoff record.

#### Removed

- `docs/user/leap-for-humans.md` and `docs/reference/README.md` (merged into `docs/00_start_here.md` and `docs/README.md`).
- `docs/user/when-not-to-use-leap.md` (merged into `docs/user/which-leap-workflow.md`).
- `docs/agent-profiles.md` (merged into `docs/execution-routing.md#8-current-provider-profiles`).
- `docs/maintainer/semantic-routing-qa-handoff.md` (from draft PR #19).

### Materiality Gate and Charter QA corrections

#### Added (semantic routing, proposed)

- Added optional semantic workflow routing, help, Discovery and Pressure Test contracts; canonical LEAP SKILL.md and native metadata alignment.
- Added reproducible routing evaluation specifications and a dependency-free static contract validator.


#### Fixed

- Clarified independent, composable materiality, discoverability, assumability, and blocker classifications, including the STOP-before-INSPECT routing precedence.
- Added the missing STOP decision and hard-blocker disclosure fields to Charter Materiality Check output.
- Corrected the No Gate copy-ready Charter request so safely assumable material unknowns do not trigger unnecessary questions, while unsafe assumptions and hard blockers cannot bypass checkpoints.
- Corrected duplicate workflow numbering in the Charter request template without changing lifecycle stages or existing paths.

### Capability- and cost-aware execution routing

#### Added

- Added `docs/execution-routing.md` as canonical execution-surface routing doctrine.
- Added the Execution Environment Profile for onboarding-time capability, context, cost, quota, permission, and escalation configuration.
- Added E0-E4 capability classes for Reasoning, Remote Mutation, Execution Environment, Agentic Environment, and Human Gate.
- Added explicit verification states: `Implemented — execution unverified`, `Partially verified`, and `Execution verified`.

#### Changed

- Required agent/tool selection to follow required confidence, validation, capability, and permission analysis rather than precede it.
- Established least-cost eligible execution surface selection while prohibiting cost optimization from weakening Definition of Done.
- Updated Recon, Prompt generation, templates, onboarding, governance, glossary, and repository guidance to support surface escalation and bounded handoffs.
- Kept provider-specific product names, credits, quotas, subscriptions, and pricing as environment configuration instead of framework architecture.

### Repository Cleanup workflow

#### Added

- Added `Run LEAP Cleanup` as a specialized Governance workflow for repository artifact decommissioning.
- Added the cleanup contract, operational Prompt, compact request template, cleanup modes, decommission-set schema, approval gate, and effective-status rules.

#### Changed

- Routed approved cleanup execution through LEAP Refactor Prompt and existing Validation/Handoff behavior instead of adding a lifecycle phase.
- Required authority, dependency, consumer, public-path, and canonical-replacement evidence before decommissioning.
- Defined cleanup modes as `archive-only`, `controlled-migration`, and `destructive-cutover`, separate from Agent Execution Mode.
- Established Git history as the default archive for destructive cutovers and required structural, semantic, and behavioral validation where relevant.

### First-class LEAP Skills

#### Added

- Added `docs/leap-skills.md` as the canonical reference for reusable execution capabilities.
- Added `templates/leap-skill-template.md` for portable Skill Contract definitions.
- Added Capability / Skill Review to Recon after Build Unit boundaries are clear enough.
- Added Skill source, loading method, permission fit, required/optional status, and Skill-specific verification to agent handoffs.

#### Changed

- Defined the Build Unit / Skill boundary: Build Units define **what** bounded implementation responsibility is delivered; Skills define reusable **how** for specialized execution.
- Kept Skills outside the Mission / Strategic Outcome / Initiative / Delivery Unit / Build Unit hierarchy and outside the LEAP lifecycle phase model.
- Updated Recon and LEAP Prompt standards and request templates to select and compose Skills without assuming harness-native availability.
- Made Skill authority subordinate to the governing Prompt and repository policy.
- Added progressive disclosure guidance so deep Skill references load only when relevant.
- Updated canonical framework doctrine, glossary, navigation, entry points, and release metadata.

#### Deferred

- Did not add a mandatory Skill registry, automatic Skill discovery service, self-modifying framework loop, or new persisted continuity store. These remain evidence-gated follow-up areas.

### Parallel-capable project documentation

#### Added

- Added `docs/project-documentation-model.md` as the canonical project documentation hierarchy.
- Added `docs/maintainer/project-documentation-migration.md` for semantic reconciliation of legacy Layer documents.
- Added Strategic Outcome, Initiative, Delivery Unit, Roadmap, Domain, Architecture, Planning Boundary Review, and cross-Initiative / cross-Domain concepts.
- Added examples for parallel Initiatives and collapsed Delivery Units.

#### Changed

- Established the preferred traceability model:

  ```text
  Mission / Project Charter
          ↓
  Strategic Outcome
          ↓
  Initiative
          ↓
  Delivery Unit
          ↓
  Build Unit
  ```

- Defined Roadmap as a scheduling, priority, dependency, milestone, release, status, and parallelism view rather than permanent Initiative ownership.
- Defined Domains as persistent responsibility boundaries with a many-to-many relationship to Initiatives.
- Defined Architecture as technical structure rather than a strategic planning level.
- Clarified that Delivery Units may collapse for small work and Build Units are not necessarily independently deployable.
- Marked generic project-planning `Layer` as legacy-compatible and deprecated as the preferred planning level.
- Updated canonical docs, Charter, Recon, Prompt, Governance, templates, examples, navigation, user guidance, and repository `AGENTS.md`.

#### Compatibility

- Preserved the LEAP name, Layered House Standard, LEAP LHS, qualified Architecture Layers, public documentation paths, Phase 0 compatibility stubs, and existing downstream Layer documents pending reconciliation.
- Agent Pack alignment is versioned separately in the Agent Pack repository.

### Baseline Freshness Check

- Added Baseline Freshness Check as Recon preflight behavior.
- Added optional `leap.baseline.yaml` example and schema.
- Clarified that Charter is not required before every Recon.

### Project setup instructions

- Added full ChatGPT Project Instructions and LEAP command coverage to project setup guidance.

### Materiality Gate

- Added Materiality Gate guidance for inspect-first, question, and assumption discipline.
- Formalized the shared `INSPECT -> CLASSIFY -> ASK / ASSUME / STOP -> RE-EVALUATE` decision model.
- Added explicit `Materiality-Gated` and `No Gate` clarification modes.
- Defined `No Gate` as `ASK -> ASSUME + DISCLOSE` only when safe; hard blockers remain `STOP`.
- Made clarification recursive but bounded, with zero questions as a valid and common outcome and no arbitrary minimum question count.
- Aligned Charter, Recon, Prompt generation, request templates, workflow guidance, glossary, and ChatGPT Project setup instructions with the shared behavior.

### Dependency & Contract Recon

- Added Dependency & Contract Recon, dependency-register guidance, example, schema, risk classification, and read-only provider evidence rules.

### Dedicated LEAP Agent Pack repository

- Moved distributable `AGENTS.md` template ownership to the separate Agent Pack repository.
- Added docs-domain routing and Agent Pack update guidance.

### LEAP Prompt taxonomy and LHS clarification

- Clarified that LHS is a structured LEAP Prompt format rather than a lifecycle phase.
- Standardized the lifecycle as `LEAP Charter -> LEAP Recon -> LEAP Prompt -> Implementation -> Validation/Handoff`.

### LEAP Charter and Brownfield reconciliation

- Added canonical Charter doctrine, Greenfield and Brownfield modes, migration maps, archive guidance, and compatibility stubs for older Phase 0 paths.

### LEAP v0.1.9 - Repository canonicalization and Prompt flattening

- Established canonical current framework files and flattened operational Prompts.
- Older version detail remains in Git history, release notes, and tags.
