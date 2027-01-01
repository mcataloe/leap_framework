# LEAP Validation — Standard Operational Prompt

Run LEAP Validation/Handoff on completed or partially completed work.

Validation/Handoff is the required completion step of the LEAP lifecycle. It proves what changed against what was allowed, records what was and was not checked, and states an honest verification state. It is the guardrail that catches scope creep and unverified "done" claims.

Variant of: [`leap-prompt-standard.md`](leap-prompt-standard.md) (Validation Prompt). Verification states are defined in [Execution Routing](../docs/execution-routing.md#5-implementation-state-versus-verification-state).

## Command contract

```text
Run LEAP Validation on <branch, PR, commit range, or working tree>
against <governing Prompt, Quick Brief, issue, or stated scope>.
```

Inherit same-thread context. When no governing scope exists, reconstruct it from the request that produced the work and say so.

Default posture is `validation-only`: inspect and report. Do not fix findings unless the user asks. Re-running checks is allowed; editing source is not.

## Required checks

Perform each check against evidence, not memory of the implementation.

1. **Diff against scope.** List every changed path from the actual diff (for example `git diff --name-status <base>...HEAD` plus uncommitted changes). Classify each as in scope or out of scope against the approved scope, including any recorded and authorized revision. Flag edits to "do not touch" paths. An explanation does not authorize a change. Return unauthorized changes for correction or escalate a material scope decision to the named approver.
2. **Non-goal check.** For each stated non-goal, confirm the diff does not implement it.
3. **Acceptance check.** For each acceptance criterion, cite the evidence (test, output, file, or manual check) or mark it unmet.
4. **Checks run.** List each test, build, lint, or manual check with the command and a short result. Paste failing output, not a summary of it.
5. **Checks not run.** List each required check that was not run and why (unavailable surface, missing credentials, out of time, blocked).
6. **Stop conditions.** List any stop condition that fired during implementation and how it was resolved, or confirm none fired. Flag any stop condition that should have fired but did not.
7. **Hard-stop areas.** Confirm no unapproved dependency, migration, auth, security, data, destructive, or public-contract change is present in the diff.
8. **Docs and source truth.** Confirm required documentation updates were made, or list them as follow-up.
9. **Regression evidence.** For a bug fix, show the regression test failing on the base revision and passing on the change. A regression test never run against the base proves only that it passes.
10. **Program constants.** When the project has a [program profile](../docs/program-profile.md), list each constant whose scope the diff touches with its check and result. A constant check that did not run goes under Checks Not Run.

**Never test against live state.** An instance started to test, debug or capture evidence builds its own configuration from scratch. It never reads or writes the configuration, journal, board or session records of a tool that is in use. A check that did is a finding, even when it passed.

**Make the check refuse the live instance.** A check that drives or screenshots a running instance enforces this itself, so it doesn't depend on who runs it:

- It starts its own instance, on its own port and with its own data folder, and connects only to that one. It has no default target.
- Before it starts that instance, it clears inherited environment settings that could point it at another one, such as a data folder or an address.
- It refuses the live instance's port and data folder before its first action. Those values are written in the check or in the project's settings. It never reads the live instance's configuration to find them.
- When it can't confirm that the target is the one it started, it stops. Report the check as not run.

A check without these refusals is a follow-up to report. An approved check of a deployed service, such as one after a release, follows the project's release process instead.

## Verification state

Report exactly one of the four [verification states](../docs/execution-routing.md#5-implementation-state-versus-verification-state): Execution verified, Partially verified, Implemented — execution unverified, or Failed. For Partially verified, name each pending check under Checks Not Run.

Never report "complete" when the Definition of Done requires checks that did not run. Static review supports confidence; it does not replace a required runtime check.

## Required output

Keep each section short. Write "None" rather than padding.

Use the Follow-up section for eligible recommendations, existing work links, and draft work items. Apply the project setting and drafting rules in [Proactive Work Discovery](../docs/proactive-work-discovery.md).

```markdown
# LEAP Validation — <work item>

## 1. Verification State
<one state from the list above, plus one sentence why>

## 2. Scope Check
| Path | Change | Classification | Note |
|---|---|---|---|

Non-goals respected: yes / no — <detail>

## 3. Acceptance
| Criterion | Evidence | Met? |
|---|---|---|

## 4. Checks Run
| Check | Command | Revision | Result |
|---|---|---|---|

## 5. Checks Not Run
| Check | Why | Risk |
|---|---|---|

## 6. Stop Conditions and Hard Stops
<fired / should have fired / none>

## 7. Follow-up
<docs still needed, unresolved findings, recommended next LEAP work>
```

## Decision

End with one of:

- `accept` — verification state is Execution verified and no findings remain
- `accept-with-follow-up` — acceptable to merge; named follow-ups are recorded. Requires Execution verified, or Partially verified with each pending check named as a follow-up and accepted by the approver. Never use it for Implemented — execution unverified or Failed.
- `return-for-fix` — findings must be fixed before merge
- `escalate` — a human decision is required (hard stop, scope change, or ownership question)

## Dossier

When the work item has a [dossier](../docs/work-item-dossier.md), record the verification state, checks run and not run, and follow-ups there, and update its "Resume here" section.

## Team use

Copy the Verification State, Scope Check, Checks Not Run, and Stop Conditions sections into the pull request description. The [LEAP pull request template](../templates/leap-pull-request-template.md) carries the same fields.
