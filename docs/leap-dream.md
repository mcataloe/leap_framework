<!--
LEAP_DOC_METADATA:
  audience: user, maintainer, agent
  doc_type: canonical-reference
  authority: canonical
  applies_to: leap-framework
END_LEAP_DOC_METADATA
-->

# LEAP Dream

LEAP Dream reads recent assistant sessions for one project, proposes what is worth remembering, and waits for a person to approve it. It runs from a [companion repository](../templates/leap-companion-repo-template.md), on demand or on a schedule. The [`leap-dream`](../skills/leap-dream/SKILL.md) Skill is the entry point, and [`scripts/leap_dream.py`](../scripts/leap_dream.py) does the work.

It is not an audit of an assistant's instructions, and it never edits an assistant's own memory. One narrow exception: a session where a [LEAP Core](leap-core.md) rule was applied, broken, or got in the way becomes a LEAP proposal whose statement starts with `LEAP Core:`, which is how the [Core rationale register](leap-core-rationale.md#evidence-that-a-rule-fires) learns whether a rule fires.

## Stages

| Stage | Done by | Result |
|---|---|---|
| Collect | Script | Lessons recorded in dossiers, the user's messages, assistant replies, saved memory notes, changed handoffs and the user's commit subjects since the last run, redacted |
| Extract | A mid-tier model per assistant | Findings with evidence. Each assistant reads only its own sessions |
| Reconcile | One strong model | Add, update, merge or retire proposals against approved knowledge, and repeats of what is already known |
| Check | Script | Drops proposals with missing evidence, unknown targets or wording that was rejected. Nothing is dropped for length; the summary lists ten and counts the rest |
| Approve | A person | Approved entries in `knowledge/`, listed in its index, or a draft proposal for LEAP |

`run` writes only to `candidates/` and `.leap/state.json`. A project finding goes to the companion. A finding that holds on any project goes to the personal repository, when `.leap/local.md` names one. Without one it waits in the companion, and approval is refused until you add a personal repository or change the candidate's `Scope` line to `project`.

## Lessons

Each lesson lives in one place, the narrowest where it is true. Every move needs approval.

| Scope | True for | Approved into |
|---|---|---|
| `project` | This project | The companion's `knowledge/` |
| `personal` | This developer, on any project | The personal repository's `knowledge/` |
| `framework` | Anyone using LEAP | A draft in the personal repository's `leap-proposals/` |

- **Recording.** Agents write lessons in a dossier's [Pain points](work-item-dossier.md#lessons). Dream reads each one whole, however long the dossier is.
- **Repeats.** A lesson that is already waiting or approved adds evidence to that entry instead of a second one. Reading the same dossier or session again adds nothing. Repeats of an approved entry are kept in `candidates/repeats.jsonl` and join the entry at its next approved change. A repeat from another role widens a waiting candidate to that role; for an approved entry, dream proposes an update. The script recognizes identical wording; the reconcile model recognizes other wording and can miss it.
- **Counting.** "Seen 3 times" means three separate tickets or sessions. A session that names a ticket counts together with that ticket's dossier. Dream sees only the part of a session it is reading, so a session that named its ticket earlier can count separately.
- **LEAP proposals are never sent.** Approving one writes a draft without its evidence. Approval is refused when the text contains the companion's, personal repository's or a project folder's name, a ticket key, a home path or a URL. That check cannot recognize every private detail, so read the draft before you post it: LEAP is public.
- **Several projects.** Dream compares one companion with the personal repository. It does not notice that two companions hold the same lesson.

List the approved entries for a role, from both repositories. This reads only:

```bash
python3 .leap/framework/scripts/leap_dream.py lessons --role implementor --since 2026-01-31
```

`--since` takes the date of the last check. Entries carry a date, not a time, so entries from that day are shown again. From another folder, add `--repo <companion>`.

## Rules it enforces

- **Rules come from the user.** A proposed rule must cite the user's own message. Assistant replies and lessons recorded by agents can support a fact or a lesson only.
- **Tool output and pasted text are never read.** They hold most of the secrets and most of the text written by someone else.
- **Common credential formats and email addresses are redacted** before any model call. Redaction is pattern matching and can miss an unusual format, so review candidates before committing them.
- **Raw transcripts are not stored** in the repository. A candidate cites the session and line instead.
- **The models have no project access.** Claude Code runs with its built-in tools and connectors off. Codex keeps a few internal tools that cannot be turned off; it runs with its shell, web search, apps and plugins off, in a read-only sandbox and an empty folder.
- **Findings cross assistants, transcripts do not.** The reconcile model sees the redacted findings from every assistant. If a project forbids that, configure one assistant only.

Check that the project permits reprocessing its sessions before you use dream on client work.

## Models

Set in the companion's `.leap/local.md`, which stays on the machine. The same file holds the [orchestrator's personal overrides](agent-orchestration.md#settings); a project has no `.leap/local.md` of its own.

```text
- dream-extract-claude: sonnet medium
- dream-extract-codex: default medium
- dream-reconcile: claude opus high
```

No single provider is required. Remove an extract line to skip that assistant. Keep the reconcile model steady for a while: changing it changes what is kept, and each candidate records the models that produced it. LEAP names capability levels rather than versions, as [execution routing](execution-routing.md) describes, so use an alias where the assistant has one.

`dream-budget-usd` caps each Claude Code call. Codex has no matching option; the size limit per run bounds it.

## Missed runs and failures

- Each run covers everything since the last one that worked, for each assistant. A missed night is caught up. A day too large for one run continues in the next.
- When one assistant fails, the others still run, and its sessions are read again next time. When reconcile fails, nothing is marked as read.
- `candidates/SUMMARY.md` shows the last run, the last success and what was skipped. Assistants report it at the start of a companion session.
- Assistants delete old sessions on their own schedule. A gap longer than that loses them.

## LEAP updates

Each run checks for a newer LEAP release and records it as `candidates/leap-update-<version>.md`. It never installs one. Dream runs on the pinned version until you run `setup_repos.py update --ref <tag> --apply`. An unreachable network is noted, and the run continues.

## Schedule it

Run it by hand for several days first and judge what it proposes. Then schedule it where the session files are. A cloud schedule cannot see them.

The job needs both assistants on its `PATH`, hence the login shell.

**Linux or macOS (cron):**

```text
0 1 * * * bash -lc 'cd "$HOME/code/<companion>" && python3 .leap/framework/scripts/leap_dream.py run' >> "$HOME/.cache/leap-dream.log" 2>&1
```

**Windows with WSL.** A timer inside WSL does not fire while WSL is stopped, so use Task Scheduler. In PowerShell:

```powershell
$action = New-ScheduledTaskAction -Execute "wsl.exe" -Argument '-d <distribution> -- bash -lc "cd ~/code/<companion> && python3 .leap/framework/scripts/leap_dream.py run"'
$trigger = New-ScheduledTaskTrigger -Daily -At 1am
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -WakeToRun -ExecutionTimeLimit (New-TimeSpan -Hours 2)
Register-ScheduledTask -TaskName "LEAP dream" -Action $action -Trigger $trigger -Settings $settings
```

`-StartWhenAvailable` runs a missed job at the next chance. By default the task does not start on battery power. Remove it with `Unregister-ScheduledTask -TaskName "LEAP dream"`.

## Is it working?

After two weeks, compare: how many candidates you approved, how often you repeated a correction that knowledge already held, and how large the index has grown. If few candidates are approved or corrections still repeat, stop and revise it.
