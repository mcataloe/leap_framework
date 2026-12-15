# LEAP Personal Repository

A personal repository holds one developer's LEAP setup across all their projects: personal agent guidance, working preferences, writing-style profiles, personal Skills, and an index of their project companions. Create it with [Set up LEAP Personal Repo](../prompts/leap-repo-setup-standard.md#set-up-leap-personal-repo). Keep it private.

It holds nothing project-specific. Project rules belong in the project's `AGENTS.md`. Your work on one project belongs in its [companion repository](leap-companion-repo-template.md).

## Layout

```text
<name>-leap-personal/
  README.md        what this is and how to install it on a new machine
  AGENTS.md        personal global guidance, from the Agent Pack separated global template
  preferences.md   working preferences that apply to every project
  style/           writing-style profiles from the leap-writing-style Skill
  skills/          personal Skills, one folder each with a SKILL.md
  companions.md    index of project companion repositories
  .gitignore       ignores local caches and anything with credentials
```

## README.md

```markdown
# <Name> LEAP personal setup

Private. Personal LEAP guidance, preferences, writing style and Skills.

## Install on a machine
1. Copy or link AGENTS.md to each assistant's global instruction location (see the LEAP Agent Pack tool table).
2. Copy each folder in skills/ to the assistant's personal Skills location.
3. Point assistants without a file system (for example ChatGPT) at preferences.md and the relevant style/ profile in their project or custom instructions.

Framework: LEAP <version or commit>.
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
