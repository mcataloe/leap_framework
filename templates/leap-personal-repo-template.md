# LEAP Personal Repository

A personal repository holds one developer's LEAP setup across all their projects: personal agent guidance, working preferences, writing-style profiles, personal Skills, and an index of their project companions. Create it with [Set up LEAP Personal Repo](../prompts/leap-repo-setup-standard.md#set-up-leap-personal-repo). Keep it private.

It holds nothing project-specific. Project rules belong in the project's `AGENTS.md`. Your work on one project belongs in its [companion repository](leap-companion-repo-template.md).

## Layout

The [starter folder](repos/personal/) is the source of these files. `scripts/setup_repos.py personal` fills it.

```text
<name>-leap-personal/
  README.md        what this is and how to load it
  AGENTS.md        personal global guidance, from the Agent Pack separated global template
  CLAUDE.md        one line that loads AGENTS.md
  preferences.md   working preferences that apply to every project
  companions.md    index of project companion repositories
  style/           writing-style profiles from the leap-writing-style Skill
  skills/          personal Skills, one folder each with a SKILL.md
  knowledge/       approved lessons that apply to every project
  candidates/      lessons waiting for approval, proposed by LEAP Dream
  leap-proposals/  drafts of approved suggestions for LEAP, created when there is one
  .leap/           managed by LEAP: lock.json, framework/ (pinned copy), local.md (this machine)
```

## AGENTS.md

Copy the Agent Pack [separated global template](../agent-pack/templates/separated/global/AGENTS.md) and verify it with its [population prompt](../agent-pack/templates/separated/global/AGENTS_Population_Prompt.md). Keep it free of project paths, commands and rules.

## preferences.md

```markdown
# Working preferences

- Questions: LEAP question rounds (docs/question-rounds.md), at most <n> per round.
- Proactive follow-ups: proactive-recommendations: <on or off>
- Review and validation habits: <for example, always run the accessibility check on UI changes>
- Operating limits: <for example, draft tracker updates for my review>
```

A project's rules win over these preferences. A project companion may override them for that project.

## style/

One profile per person, named `<name>.md`, in the format the [writing-style Skill](../skills/leap-writing-style/SKILL.md#profile-format) defines.

## skills/

Personal Skills follow the [LEAP Skill Contract](../docs/leap-skills.md#leap-skill-contract). Start from the Agent Pack [project Skill starter](../agent-pack/templates/skills/project-skill-starter/SKILL.md) and rename it. Do not copy the LEAP Framework Skills here: install those from a pinned Framework release.

## companions.md

```markdown
| Project | Companion repository | Project repositories |
|---|---|---|
| <project> | <host/owner/repo> | <host/owner/repo>, ... |
```
