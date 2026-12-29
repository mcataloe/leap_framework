# Install LEAP native Skills (project scope)

Project-level Skills are optional. No root SKILLS.md is required. Existing LEAP AGENTS.md commands still work without them.

## Authority and prerequisites

The canonical LEAP navigator is maintained in [Framework `skills/leap/SKILL.md`](../../skills/leap/SKILL.md). The [`leap-discovery`](../../skills/leap-discovery/SKILL.md), [`leap-pressure-test`](../../skills/leap-pressure-test/SKILL.md) [`leap-recon`](../../skills/leap-recon/SKILL.md) and [`leap-scrum-master`](../../skills/leap-scrum-master/SKILL.md) Skills sit beside it, with [`leap-writing-style`](../../skills/leap-writing-style/SKILL.md). The writing-style Skill reads a person's own messages, so many people install it in their personal Skills location rather than a shared project. [`leap-dream`](../../skills/leap-dream/SKILL.md) and [`leap-orchestrator`](../../skills/leap-orchestrator/SKILL.md) work only in a companion repository, where `setup_repos.py` installs them. The Agent Pack points to those sources. Use a pinned Framework commit or release when repeatable installation matters, and record it in your project's adoption notes.

OpenAI Codex currently discovers project Skills under .agents/skills/<skill-name>/SKILL.md. Claude Code discovers them under .claude/skills/<skill-name>/SKILL.md. Both use YAML name and description metadata for discovery.

- Codex: https://learn.chatgpt.com/docs/build-skills
- Claude Code: https://code.claude.com/docs/en/skills

## Build and test native plugins

From the Framework checkout, build both bundles from a commit or release tag that contains the packaging script. Choose a new output directory.

```bash
python3 -B scripts/package_leap.py --ref HEAD --output ./leap-native-packages
```

Each archive contains one `leap-native/` plugin, the same navigator, Discovery, Pressure Test, Recon, Scrum Master, writing-style and Dream Skills, offline copies of its Framework references, and a `SOURCE.json` record of the exact Git commit. The builder reads committed files, so local edits and untracked files do not enter the archive. The bundled references can be read without fetching GitHub. Run Framework regression checks and native evaluations from a separate source checkout or evaluation kit, where the test fixtures and evaluator answers are available to the reviewer. A provider session may still require its normal model connection.

### Codex package

Extract the Codex archive into a disposable repository as `plugins/leap-native/`. For a new repo-local marketplace, create `.agents/plugins/marketplace.json` with this entry:

```json
{
  "name": "leap-local",
  "plugins": [
    {
      "name": "leap-native",
      "source": {"source": "local", "path": "./plugins/leap-native"},
      "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
      "category": "Productivity"
    }
  ]
}
```

Use the [OpenAI local marketplace instructions](https://developers.openai.com/plugins/build/plugins#install-a-local-plugin-manually) to install the plugin and verify discovery in a fresh session.

### Claude Code package

Extract the Claude archive, run `claude plugin validate ./leap-native`, and launch `claude --plugin-dir ./leap-native` for a session-local trial. Invoke `/leap-native:leap` to test explicit loading. See the [Claude Code plugin reference](https://code.claude.com/docs/en/plugins/manifest-reference).

Keep a record of the package's source commit and the runtime version. To roll back, disable or uninstall the Codex entry or close the Claude Code session launched with its plugin directory. Restore the prior pin if you are replacing an already approved test installation.

## Install from a local checkout

From the target project root, with the LEAP Framework cloned alongside. Install only the destination for the assistant you use.

Copy each Skill's whole folder, not `SKILL.md` alone. A workflow Skill such as `leap-recon` or `leap-scrum-master` keeps its standard and templates in `references/`, and every Skill that asks questions keeps the question format there.

macOS / Linux:

```bash
for SKILL in leap leap-discovery leap-dream leap-orchestrator leap-pressure-test leap-recon leap-scrum-master leap-writing-style; do
  SRC=../leap_framework/skills/$SKILL
  for DEST in .agents/skills/$SKILL .claude/skills/$SKILL; do
    if [ -e "$DEST" ]; then echo "Review existing $DEST before overwriting"; continue; fi
    mkdir -p "$(dirname "$DEST")" && cp -R "$SRC" "$DEST"
  done
done
```

Windows (PowerShell):

```powershell
foreach ($Skill in @('leap', 'leap-discovery', 'leap-dream', 'leap-orchestrator', 'leap-pressure-test', 'leap-recon', 'leap-scrum-master', 'leap-writing-style')) {
    $Source = "..\leap_framework\skills\$Skill"
    foreach ($Destination in @(".agents\skills\$Skill", ".claude\skills\$Skill")) {
        if (Test-Path $Destination) { throw "Review existing Skill before overwrite: $Destination" }
        New-Item -ItemType Directory -Force (Split-Path $Destination) | Out-Null
        Copy-Item -Recurse $Source $Destination
    }
}
```

ChatGPT also supports Skills in the same `SKILL.md` format on plans that offer them ([OpenAI Academy: Skills](https://academy.openai.com/public/resources/skills)). Add the whole folder there the same way. LEAP's behavior in ChatGPT Skills is not yet verified; record the result in the acceptance matrix below.

The installed files are copies of one canonical source, not separately maintained definitions. Plain copies work; symlinks are not required.

`AGENTS.md` loading per tool is covered in the [README tool table](../README.md#tool-setup).

## Project-specific Skills

Use [project-skill-starter/SKILL.md](../templates/skills/project-skill-starter/SKILL.md) and [Project Skill Population Prompt](../templates/skills/Project_Skill_Population_Prompt.md) only for NEW project-specific capabilities. Rename the template before installing. The standard LEAP navigator must not be repopulated with project facts.

## Upgrade / rollback

Never overwrite customized AGENTS.md or existing SKILL.md without inspection and approval. Compare the old pin with the new Framework pin, review the diff, and copy the canonical Skill body after approval. Roll back by restoring the previously committed copy or removing the newly installed optional Skill; legacy AGENTS.md invocation remains usable.

## Verification

- Confirm each native Skill folder is present, with `SKILL.md` carrying YAML name and description, and its `references/` folder beside it when the source has one.
- Run explicit LEAP help, one Discovery and one Recon request. For Recon, confirm the agent loaded `leap-recon` and read `references/standard.md` when it needed the 24-section report.
- Run an unrelated trivial task and confirm LEAP does not intrude.
- Test destructive cleanup and No Gate scenarios for approval gates.
- Record Codex and Claude results independently; file existence is not proof of native implicit invocation.
- Use the [native acceptance matrix](../../docs/semantic-routing.md#native-codex--claude-routing-acceptance) for both runtimes before declaring behavioral equivalence.
