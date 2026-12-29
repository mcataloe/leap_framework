# {{NAME}}

Owner: {{OWNER}}. Private working repository for LEAP work on {{PROJECT}}.

| Path | Holds |
|---|---|
| `AGENTS.md`, `CLAUDE.md` | Entry point for assistants |
| `COMPANION.md` | Project config: repositories, tracker, preferences |
| `orchestration/bindings.md` | Your settings for the LEAP orchestrator on this project |
| `skills/` | Skills for this project |
| `knowledge/` | Approved facts, rules and lessons, with an index |
| `candidates/` | Dream's findings, waiting for approval |
| `dossiers/` | One file per ticket: `<ISSUE-KEY>-<slug>.md` |
| `research/` | Discovery, Recon and Pressure Test results |
| `decisions/` | Your record of decisions, linked to the official ones |
| `.leap/` | Managed by LEAP. `local.md`, `state.json` and `orchestration/` (the orchestrator's board, answers, queue, lane index and journal) stay on this machine |

## On a new machine

```bash
python3 .leap/framework/scripts/setup_repos.py local --project <path to the project checkout>
python3 .leap/framework/scripts/setup_repos.py sync
```

How dream works and how to schedule it: `.leap/framework/docs/leap-dream.md`.
