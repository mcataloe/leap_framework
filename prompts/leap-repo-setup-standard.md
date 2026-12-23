# LEAP Repository Setup - Standard Operational Prompt

Set up a developer's LEAP repositories from the base templates: a [companion repository](../templates/leap-companion-repo-template.md) for one project, and a [personal repository](../templates/leap-personal-repo-template.md) for everything that follows the developer across projects. Either can come first. Setting up the personal repository first lets each companion inherit its preferences.

## Start with the script

[`scripts/setup_repos.py`](../scripts/setup_repos.py) creates the layout, pins the Framework inside the new repository and installs the Skills. It writes only to a new or empty folder. Run it from a Framework checkout once the developer has approved the location:

```bash
python3 scripts/setup_repos.py personal --path <new folder> --ref <release tag>
python3 scripts/setup_repos.py companion --path <new folder> --ref <release tag> \
  --project <project checkout> --personal <personal repository>
```

Then follow the behavior below to fill the `TBD` fields from evidence. Without a shell, create the same layout by hand from [`templates/repos/`](../templates/repos/).

## Required behavior

1. **Sweep before asking.** Inspect what already exists: the project repositories and their `AGENTS.md`, any existing companion or personal repository, a filled project companion file, the developer's global agent guidance, and earlier answers in the conversation.
2. **Ask only what the sweep leaves open**, in [LEAP question rounds](../docs/question-rounds.md). Typical material questions: where the repository should live, whether the project permits keeping project material outside its repositories, and which project repositories the companion serves.
3. **Propose before writing.** Show the file plan: each path and whether it is new, filled from a template, or unchanged. Write only after the developer approves it.
4. **Fill from evidence.** Fill template fields only from verified sources. Mark the rest `TBD` with the exact question. Record the Framework release or commit the templates came from.
5. **Never overwrite.** Do not overwrite an existing file. Show the difference and ask.
6. **Approval for outward steps.** Creating a remote repository, setting its visibility, and pushing each need the developer's explicit approval. Create repositories private by default.
7. **No secrets.** Never write credentials, tokens or keys. Keep them in each tool's own configuration.
8. **Verify.** Finish with the checks below and report a LEAP verification state.

## Set up LEAP Companion Repo

```text
Set up a LEAP companion repository for <project> using the LEAP Framework
at <release or commit>.

Project repositories: <host/owner/repo, ...> (or: find them from this checkout)
Companion location: <path, or host/owner/repo to create>, or ask me

Follow prompts/leap-repo-setup-standard.md and
templates/leap-companion-repo-template.md:
- Inspect first. Ask only material, non-duplicative questions in LEAP question rounds.
- Confirm the project permits keeping project material outside its repositories.
  If it does not, stop and recommend a companion file in an approved workspace instead.
- Fill README.md and COMPANION.md from verified references. Link the project's
  own sources; never copy their canonical content.
- If my personal repository exists, copy only preferences this project allows,
  and add the companion to its companions.md.
- Show the file plan and wait for my approval before writing.
- Do not create a remote repository or push without my approval.

Then run COMPANION.md's session check read-only and report the result.
```

**Checks:** every project repository listed in `COMPANION.md` matches its verified identity; links resolve; no credentials appear in the repository; the companion session check passes read-only.

## Set up LEAP Personal Repo

```text
Set up my LEAP personal repository using the LEAP Framework at <release or commit>.

Location: <path, or host/owner/repo to create>, or ask me

Follow prompts/leap-repo-setup-standard.md and
templates/leap-personal-repo-template.md:
- Inspect my current global agent guidance and any existing personal setup first.
  Ask only material, non-duplicative questions in LEAP question rounds.
- Fill AGENTS.md from the Agent Pack separated global template and verify it with
  its population prompt. Move anything project-specific out and tell me where it belongs.
- Fill preferences.md from what I have already told you; mark the rest TBD.
- List my existing project companions in companions.md.
- Offer to build my writing-style profile with the leap-writing-style Skill.
  Do not start it without my approval.
- Show the file plan and wait for my approval before writing.
- Do not create a remote repository or push without my approval.
```

**Checks:** `AGENTS.md` carries the current LEAP Core and no project-specific content; links resolve; no credentials appear in the repository; the repository is private.

## Output

```text
# LEAP Repository Setup - <companion | personal>

## Evidence checked
## Question rounds (if any)
## File plan (approved: yes / pending)
## Files written
## TBD fields and their questions
## Checks run and results
## Verification state
## Next step
```
