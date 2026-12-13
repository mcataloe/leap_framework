<!--
LEAP_DOC_METADATA:
  audience: user, maintainer, agent
  doc_type: canonical-reference
  authority: canonical
  applies_to: downstream-leap-projects
END_LEAP_DOC_METADATA
-->

# LEAP Program Profile

Status: optional. Use it when several repositories, teams, or agent workspaces must observe the same rules. A single repository does not need one.

## Purpose

LEAP's always-loaded rules have two layers: [LEAP Core](leap-core.md) and each repository's `AGENTS.md`. A requirement that applies to a whole program (several repositories, applications, or work streams) has no home in either. It ends up written into the one repository or work stream where someone first met it, and work anywhere else never loads it.

A program profile is the layer between them. It holds two kinds of rule:

| Kind | Meaning | Who can change it | Enforced |
|---|---|---|---|
| **Constant** | A requirement every repository and workspace in the program must meet | Only the profile's owner, through the profile's own change process | Yes, by a check that does not depend on an agent reading instructions |
| **Default** | The recommended way to work, shipped so everyone starts from the same baseline | Any lower layer, by recording the override | No |

Typical constants come from law, regulation, contract, or security policy: an accessibility conformance level, a data-retention rule, a ban on secrets in logs. Typical defaults are engineering choices: a test target above the legal minimum, a review checklist, a preferred tool.

## Order and inheritance

```text
LEAP Core
  ↓
Program profile: constants, then defaults
  ↓
Repository AGENTS.md (project section)
  ↓
Closer-scoped AGENTS.md, local overrides
  ↓
Task: Prompt, Quick LEAP Brief, or plan
```

Each layer inherits everything above it.

- A lower layer may **add** rules or **tighten** inherited ones.
- No lower layer **relaxes** a LEAP Core hard stop, the honest-verification rules, or a program constant. This holds for repository files, local overrides, task instructions, and individual installs of a shared kit.
- A lower layer may **override a default** only by recording, in its own instructions: which default, the replacement, why, who decided, and the date. An unrecorded override is drift; report it as a finding.
- Approval to perform a hard-stop action still comes per instance, as LEAP Core says. That approves one action; it does not change the rule.

## What a constant needs

Each constant states:

```text
ID:          stable identifier, for example PC-001
Rule:        one checkable sentence
Applies to:  the repositories, paths, or kinds of change in scope
Source:      why it exists (law, contract, policy), with a link
Check:       how it is verified, and where the check runs
Owner:       who may change it
```

A constant without a check is a default with a strong name. Write a check, or call it a default.

## Enforcement

Instructions are requests. A constant is only as strong as what enforces it, so give each one at least one of:

- a CI job that fails a merge or pull request when the rule is broken;
- an integrity check on the profile itself (for example, a recorded hash of the constants file that a setup or update script verifies), so an install cannot quietly edit a constant;
- a required field in the review or validation output that names the constant's check and its result.

When a change falls inside a constant's scope, [LEAP Validation](../prompts/leap-validation-standard.md) reports that constant's check. A check that did not run is listed under "Checks not run", and the work cannot be reported as Execution verified.

## Where it lives

- Keep one canonical profile per program, owned by the program, not by any single repository's team. A shared repository or the team's distributed agent kit both work.
- Repositories point to it from the project section of their `AGENTS.md`; they do not copy it.
- Load the constants every session (load tier 0). Load the defaults with them when they are short; otherwise list them as a reference the agent searches when its task touches them.
- Keep it small. Every constant loads every session; a rule that never fires should be removed.

## Example

Synthetic, for illustration only.

```markdown
# Program profile: Example Portal

Owner: platform architecture group. Changes: pull request to the profile repository, reviewed by the owner.

## Constants

- PC-001 Accessibility. Every user-facing change meets the accessibility conformance level the program is legally required to meet. Applies to: all web clients. Check: automated accessibility scan in CI, plus keyboard-only and 200% zoom checks recorded in validation for new forms and overlays.
- PC-002 No secrets in logs. Applies to: all services. Check: log-redaction test in the shared CI template.

## Defaults

- PD-001 Accessibility test target: one level above the legal minimum. Override by recording the reason in the repository's `AGENTS.md`.
- PD-002 A regression test for every bug fix, shown failing on the base revision.
```

A repository that cannot yet run PC-001's scan does not drop the constant. It reports the scan under "Checks not run" until it can.

Programs can record shared version defaults here and let each repository declare its release units, writer, and cadence. See [Version recommendations](version-policy.md).

## Anti-patterns

| Anti-pattern | Failure it causes |
|---|---|
| A program-wide rule written into one repository's `AGENTS.md` | Work in every other repository misses it |
| "Repository rules take precedence" with no exception for constants | A repository file can quietly relax a legal or security requirement |
| A constant with no check | It holds only while every agent happens to read it |
| Preferences recorded as constants | Constants stop meaning "never", and real ones get overridden |
| Copying the profile into each repository | Copies drift; nobody knows which is current |

See [LEAP Core](leap-core.md), [Glossary](glossary.md#program-profile), and [LEAP Validation](../prompts/leap-validation-standard.md).
