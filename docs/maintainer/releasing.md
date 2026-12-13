# Releasing the LEAP Framework

[`VERSION.md`](../../VERSION.md) holds the version and date for the Framework and bundled Agent Pack. Use [`scripts/release.py`](../../scripts/release.py) to update both. It regenerates the bundled manifest, template metadata, and README version line using the Python standard library.

## Versions

Semantic versioning:

- **Patch:** wording, links, and non-behavioral fixes.
- **Minor:** backward-compatible behavior, workflows, fields, or templates.
- **Major:** breaking changes to LEAP Core, markers, public paths, or required behavior.

Between releases the version is a candidate, `X.Y.Z-candidate.N`. Every behavior change bumps it, in the same PR as the change.

## Every behavior change

1. Make the change and record it in `CHANGELOG.md` under an `## Unreleased - <topic>` heading.
2. Run `python3 scripts/release.py candidate`. After a release, the first candidate also needs `--next patch`, `--next minor`, or `--next major`.
3. Run the checks in the repository's `AGENTS.md`, plus `python3 scripts/release.py check`.

## Numeric advances and rollout

[Version recommendations](../version-policy.md) defines the decisions and adopter policy. Framework automation counts an accepted push to `main` as one event, including a direct push, a merged PR, or a push containing several commits. Qualifying documentation maintenance counts. Reproduced legacy version updates and exact stable promotions are bookkeeping. A mix of bookkeeping and substantive changes takes the recommendation for the substantive changes.

The numeric writer takes the inspected version explicitly. For example, `python3 -B scripts/release.py advance --kind minor --expect 0.3.0-candidate.12` writes `0.4.0-candidate.1` and updates the Framework and bundled Agent Pack together. A major requires an approved migration guide and bundle declarations compatible with the prospective stable version. During report-only rollout, use the current per-change candidate process above.

### GitHub report and isolated writer

The read-only workflow captures the repository, branch, before and after IDs, and push flags before checkout. It retains that record as an Actions artifact and reports a decision when it can substantiate one. The built-in classifier covers editorial maintenance under `docs/user/` and `docs/examples/`, exact bookkeeping, and empty tree changes. Other substantive updates, including normative documentation and code, need an assessment tied to the exact event and its policy revision. Find unresolved decisions in the workflow run and retain the captured payload for replay. Git history cannot recover missing push boundaries.

Run `python3 -B scripts/version_events.py report <push.json> --json-output <report.json>` for the same release-first summary shown in GitHub Actions and a structured record. A numeric report previews the release version from the version at the captured push's starting commit. The isolated writer recomputes the applied version from the settled version in event order. During report-only rollout, the current candidate process still sets the actual release target.

The local writer uses a disposable, unchecked-out ref under `refs/heads/leap-version-canary/`. Create it at the reviewed source baseline and use `scripts/version_events.py seed-canary <ref>`. Fetch the original source commits and run `scripts/version_events.py apply-canary <push.json> <ref>` for each captured event in order. Keep the source branch and canary history separate. Each receipt pins the prior canary commit and the original source commit, and applies the settled numeric version to the source snapshot. For changes requiring assessment, pass `--assessment <decision.json>` from a trusted operator. Its fields are `scope` (repository, ref, before, after, unit, policy), `bump`, `reason`, and an array of `evidence` references. The report supplies the exact scope. For a major, pass `--migration-guide` with the path in the accepted change and evidence.

The writer saves a result and receipt in one Git commit and advances the ref only if it still matches the inspected tip. Retry against the same captured event. Its existing receipt returns the recorded result. Recover out-of-order work from its original intake record before processing the next event. Use `check-ready <canary-ref> <source-tip>` to verify the source history is settled, and `check-promotion <push.json> <source-tip> <canary-ref>` to also verify a proposed promotion matches the source tip and settled candidate.

### Before automatic writes

A hosted rollout needs a disposable Actions ref and a verified writer identity. Authenticate original event records and owner overrides through the repository's approved route. The local ledger assumes control of the canary ref and does not authenticate a GitHub actor or an uploaded assessment. Use retained original events to verify exact-once replay in source order and detect gaps, including pushes made with `GITHUB_TOKEN` that may not start the report workflow.

Before enabling application on `main`, validate the authorized classification coverage, required pre-merge release freshness check, and publication-time freshness coordination on that hosted path. Record the last legacy push as the activation boundary and retire the per-change suffix bump where the numeric writer takes over. Keep the existing stable promotion approval. If writes stop, retain the event records and last settled cursor for replay. Keep published tags and correct any already-applied versions through a forward change.

## Releasing

1. In GitHub, open **Actions → Prepare release → Run workflow**: https://github.com/mcataloe/leap_framework/actions/workflows/prepare-release.yml. Choose `release`.
2. The workflow runs `scripts/release.py release`, which drops the candidate suffix and groups unreleased notes under a release heading in each changelog. It runs the combined checks and opens a release PR.
3. Review and merge the PR. That is the approval.
4. On the merge, the **Publish release** workflow creates the tag `leap-framework-vX.Y.Z` and a GitHub Release with the Framework and bundled Agent Pack notes. Candidates have no tag. If the tag already exists, the workflow skips publication.

The GitHub Release keeps each release's notes, so under the [release-notes policy](release-history.md) older release sections can later be removed from `CHANGELOG.md`.

Choosing `candidate` in step 1 opens a PR that only bumps the candidate, for when a change landed without one.

The workflow needs **Settings → Actions → General → Allow GitHub Actions to create and approve pull requests** turned on: https://github.com/mcataloe/leap_framework/settings/actions. PRs opened by the workflow's token don't start other workflows, so the Prepare release workflow runs every check itself before opening the PR.

If a local update stops and leaves `.leap-release.lock/`, confirm the release command has exited. Check the saved originals against their destinations using `records.json` in that directory. Restore or reconcile the affected files before removing the recovery directory, then run `python3 -B scripts/release.py check`.

## Agent Pack

The bundled command at `agent-pack/scripts/release.py` delegates to the shared tool. Use `scripts/release.py notes VERSION --agent-pack` to read the pack's notes for a specific version. The [standalone Agent Pack](https://github.com/mcataloe/leap_agent_pack) keeps its independent release history and tags.
