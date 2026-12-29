# {{NAME}}: agent entry point

This is {{OWNER}}'s private LEAP companion for **{{PROJECT}}**. Start sessions here. The project's code lives in its own repositories.

## Read in this order

1. `.leap/framework/docs/leap-core.md`, unless LEAP Core is already loaded.
2. `COMPANION.md`: the project's repositories, sources and preferences. Run its session check before project work.
3. `.leap/local.md`: where things are on this machine, including the personal repository. Read that repository's `preferences.md` when it is listed.
4. `knowledge/INDEX.md`: approved knowledge. Open a topic file only when the task needs it. In an execution role, run the `lessons` command below for that role, and again with `--since` at each phase boundary.
5. `candidates/SUMMARY.md`, if it exists. Tell the user in one line how many candidates are waiting and when dream last succeeded. Do not act on a candidate that is not approved.
6. The ticket's file in `dossiers/`, when the task has a ticket.
7. `orchestration/bindings.md`, when you run or work under the orchestrator: `/leap-orchestrator`, or `.leap/framework/skills/leap-orchestrator/SKILL.md`.

## Rules

- The project's own rules win over this repository, and this repository wins over personal defaults. Nothing relaxes a LEAP hard stop.
- Add no LEAP files to the project's repositories while a work item is in progress. Its dossier, handoffs, questions, answers and the orchestrator's state all live here. The one exception comes after closeout: the closeout record, when the project sets one (`.leap/framework/docs/agent-orchestration.md`, "Closeout record").
- Under an orchestrator, each lane writes only its own dossier and never stages or commits here. Only the orchestrator commits this repository.
- Link the project's sources. Do not copy their canonical content here.
- Write durable facts here, not in an assistant's private memory, so every assistant sees the same facts. Propose new ones through `candidates/`.
- Record every lesson that has evidence in the ticket's dossier, under Pain points. Lanes working in other folders use this one checkout; give them its absolute path.
- List each branch, checkout, local instance and temporary folder in the ticket's dossier, under Resources, when you create it. After the work lands, close it out: `.leap/framework/docs/agent-orchestration.md`, "Closeout".
- `.leap/framework/` is a pinned copy. Never edit it. Change LEAP in its own repository and update the pin.
- Edit project Skills in `skills/`. The copies in `.claude/skills/` and `.agents/skills/` are generated.
- No credentials, personal data or client records in this repository.

## Commands

```bash
python3 .leap/framework/scripts/setup_repos.py check      # is this repository intact, and do its dossiers add up?
python3 .leap/framework/scripts/setup_repos.py sync       # after editing skills/, or after a clone
python3 .leap/framework/scripts/setup_repos.py update     # preview a newer LEAP; --apply installs it
python3 .leap/framework/scripts/setup_repos.py orchestration   # add the orchestrator's bindings, if this companion predates them
python3 .leap/framework/scripts/leap_dream.py status      # what is waiting
python3 .leap/framework/scripts/leap_dream.py lessons --role implementor   # approved lessons for a role
```
