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
