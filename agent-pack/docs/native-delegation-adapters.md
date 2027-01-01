# Native Delegation Adapters (Optional)

This guide implements the [LEAP Framework native delegation policy](https://github.com/mcataloe/leap_framework/blob/main/docs/native-agent-delegation.md) on supported agent runtimes. It is an **opt-in** overlay: existing templates and installations continue working unchanged.

## Installation posture

1. Read the framework policy and your project's actual runtime capabilities and restrictions.
2. Manually merge the shared policy below into the appropriate *editable* project guidance or local override. Do **not** overwrite locked global markers, downstream customizations, or existing `AGENTS.md`/`CLAUDE.md`.
3. Configure native agent enablement using the **installed version's official documentation**, not guesses or copied version-dependent flags. Enable only if permitted by the organization and environment.
4. Test one read-only task, one independent two-worker task, and the sequential fallback before using implementation workers. Record the observed models, effort settings, concurrency, permissions, cost, and validation state.

## Shared policy snippet (for AGENTS.md and/or CLAUDE.md)

```markdown
### LEAP Native Agent Delegation (opt-in)
Default to sequential work. When the runtime exposes native subagents,
delegate only independently bounded work with a demonstrable advantage.
Respect approved Build Units, dependency order, disjoint file ownership,
permissions, data restrictions, stop conditions, and human approval gates.
The coordinator owns final integration and verification. Worker claims
are not proof of executed validation.

Select roles, models, and reasoning effort according to verified runtime
capabilities and task risk; prefer medium for bounded implementation,
high for consequential review, low for mechanical tasks when available.
Never assume a particular model/effort combination exists.
If unavailable or unsafe, continue sequentially without reducing
acceptance criteria. Report the fallback and validation evidence.
```

This is an instruction policy, **not** a native enablement switch, an access-control mechanism, or a guarantee that the coordinator will select a different model.

## Codex adapter

- Use `AGENTS.md` for project governance, and the installed Codex version's supported user/project configuration and agent-definition facilities for execution settings.
- Keep per-worker roles narrowly scoped: e.g., architecture reviewer (read-only), implementation worker (approved Build Unit), test reviewer (independent results), documentation worker.
- Check the current [Codex documentation](https://developers.openai.com/codex/) for the exact configuration keys, allowed reasoning settings, and agent spawning API in **your** release. Do not presume that API agent-session `multi_agent` settings are interchangeable with Codex CLI `config.toml` flags.
- A separate OpenAI Agents API integration can enable `agent.multi_agent.enabled` on session creation; that is an **API-specific** feature, not a substitute for configuring the local Codex CLI. See [Agents API multi-agent documentation](https://developers.openai.com/api/docs/guides/agents-api/multi-agent).

## Claude Code adapter

- Use `CLAUDE.md` for project governance and `.claude/agents/` for optional role-specific subagent definitions when supported by your installed version.
- Choose model and effort values only from currently supported Claude Code settings; do not assume invocation-time effort override mirrors Codex behavior.
- Distinguish ordinary delegated subagents from experimental agent teams, where available. Verify rollout status, enablement, worktree/isolation behavior, and organization policy before adopting either.
- Consult the [official Claude Code documentation](https://code.claude.com/docs/en/sub-agents) and [settings reference](https://code.claude.com/docs/en/settings) before writing executable configuration.

## Orchestrator pattern adapters

How the optional [LEAP Orchestrator Pattern](https://github.com/mcataloe/leap_framework/blob/main/docs/agent-orchestration.md) maps onto runtimes and code hosts. Facts below were read from vendor documentation on 2026-12-06; re-check them against your installed version before relying on them.

**Claude Code** ([subagents](https://code.claude.com/docs/en/sub-agents)):

- Run the orchestrator as the main conversation. Start the architect, implementor, and reviewer as subagents from it (flat dispatch); role helpers run one level below them, and a security helper's own helpers one level below that.
- By default a subagent can start subagents of its own up to three layers below the main conversation; `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` changes the limit, and `1` turns nesting off.
- Subagents cannot use `AskUserQuestion`. Questions come back to the orchestrator in the subagent's result, and the orchestrator asks the user.
- Resume a role with `SendMessage`; a resumed subagent keeps its conversation history. Each new invocation starts a fresh instance.
- By default 64 subagents can run at once in a session, or 32 on a machine with 4 GB of memory or less, from v2.1.349 (`CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`; read 2026-12-23). The pattern's own agent caps default to `none`, so this ceiling is usually the one that binds; when it is hit, agents wait and the orchestrator reports it.
- Role definitions can live in `.claude/agents/`. Agent teams, where available, are a separate feature; verify rollout and isolation before using them for roles.
- Before its first edit, each role confirms it is in its work item's worktree: the working directory and branch match its handoff. If not, it stops and reports; it never works around a wrong directory with absolute paths into another checkout.
- Do not count on a subagent switching into its worktree with `EnterWorktree`. One project saw it refused on 2026-12-06. The [documentation](https://code.claude.com/docs/en/tools-reference#enterworktree-tool-behavior) (read 2026-12-31) says that entering a worktree outside `.claude/worktrees/` asks for the user's approval, and that a subagent with a pinned working directory can only enter one under it. When the switch is refused, the orchestrator may grant that role absolute paths into its own work item's worktree, and nowhere else:
  - The assignment names the worktree's path and branch. The role confirms both with `git -C <worktree>` before its first edit, and uses that path in every edit and command.
  - After each return, the orchestrator checks the main checkout and the other active worktrees for changes the role should not have made, before it routes the handoff.
- To refuse the orchestrator's own [edits to project files](https://github.com/mcataloe/leap_framework/blob/main/docs/agent-orchestration.md#roles-and-levels) beforehand, the user can set a [`PreToolUse` hook](https://code.claude.com/docs/en/hooks) for `Edit|Write|NotebookEdit` (read 2026-12-31). LEAP ships none.
  - Hooks from settings also run for a subagent's tool calls, whose input carries an `agent_id`. Refuse only calls without one, and only for paths in the project's checkouts, so the role agents and the companion's files still work. Try one call of each kind on your installed version before relying on it.
  - This matcher doesn't see files that `Bash` or a script writes. The hook guards against slips and isn't a sandbox.
- After a context compaction, the orchestrator's session does two things before anything else: it re-reads its board and dossiers, and it restarts any listener it was using for the user's answers. One project's run stalled on 2026-12-21 because the listener was gone. This does not call for building a listener where none exists.

**Codex:** orchestrator support is unverified. Run work items sequentially with the same Definition of Done until a trial records how Codex agents nest, resume, and return questions.

**Code hosts:**

- GitHub: pull request authors cannot approve their own pull requests, so `approval-signal: code-host` needs agents to open PRs from an identity other than the approving user. Merge queues are available in public repositories owned by organizations and in private repositories of organizations on GitHub Enterprise Cloud; personal repositories use `landing: pr-order`.
- GitLab: projects can prevent approval by the merge request's author (a Premium and Ultimate setting).
- Both hosts' merge APIs accept the expected head commit and refuse the merge if the head has moved. Always pass it.

**Notifications:** a notification adapter shows full summaries only on the user's machine. Anything it sends elsewhere (a phone push, a chat message) carries no project content, for example "work item 3: one question waiting".

## Ephemeral roles (experimental)

How [ephemeral roles](https://github.com/mcataloe/leap_framework/blob/main/docs/agent-execution-roles.md#ephemeral-roles-experimental) map onto runtimes. Read from vendor documentation on 2026-12-23; re-check against your installed version.

| Runtime | Nested agents | Match `max-role-depth` with |
|---|---|---|
| [Claude Code](https://code.claude.com/docs/en/sub-agents) | Three levels by default | `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`. Both count levels below the main conversation, so use the same number |
| [Codex](https://learn.chatgpt.com/docs/agent-configuration/subagents) | Not stated | No depth setting is documented, so the written limit is the only one. `agents.max_concurrent_threads_per_session` caps agents open at once |
| [VS Code](https://code.visualstudio.com/docs/agents/subagents), Local harness | Off by default, five at most | `chat.subagents.allowInvocationsFromSubagents` turns nesting on; it does not set a number |
| [Gemini CLI](https://geminicli.com/docs/core/subagents.md) | Not allowed | Nothing. Deeper roles run in the same session |

- Claude Code's built-in Explore and Plan agents start without `CLAUDE.md` and `AGENTS.md`. Put the rules that matter on their card, or use a general-purpose agent.
- No runtime above documents a setting that matches `max-nested-agents`. It is a written limit only.
- A hosted session can already have nesting turned off. Check before planning a second level.

## Worker contract

For every delegated task capture: approved Build Unit or bounded scope; source truth and inputs; deliverable; prerequisites; allowed tools and paths; no-touch files; reasoning requirement (not an invented SKU); tests/evidence; stop/escalation criteria; integration owner.

Worker result: changed files / observations; tests actually executed with results; failures; conflicts; outstanding risks; verification state. The parent validates and integrates in dependency order.

## No-regression trial

1. **Recon:** two independent read-only investigations; no mutations. Step 1's plans may seed step 2. The user's answers carry over; approvals do not, and are asked again in step 2, naming what they cover.
2. **Implementation:** two independent, disjoint areas under an explicitly approved Build Unit; verify integration and tests.
3. **Negative:** same-file edits, unknown authorization, missing subagent capability, and unsupported model effort must **not** silently proceed as parallel authorized work.
4. Compare accepted outcomes, retries, wall time, and full token/inference/human review cost against sequential baseline.

## Lifecycle and release boundaries

This guide adds no new lifecycle phase, dependency, background scheduler, required service, or default paid plan. It intentionally does not modify the locked global LEAP section, version numbers, compatibility markers, or existing downstream files. Any future default enablement or schema change requires separate review and versioning.
