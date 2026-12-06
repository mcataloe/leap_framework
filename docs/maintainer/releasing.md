# Releasing the LEAP Framework

The version lives in [`VERSION.md`](../../VERSION.md). [`scripts/release.py`](../../scripts/release.py) changes it; nothing else should edit the version by hand. The script uses only the Python standard library.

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
2. The workflow runs `scripts/release.py release`, which drops the candidate suffix, rolls every unreleased CHANGELOG section into one `## X.Y.Z - DATE` section, and runs all checks. It then opens a release PR.
3. Review and merge the PR. That is the approval.
4. On the merge, the **Publish release** workflow creates the tag `leap-framework-vX.Y.Z` and a GitHub Release whose notes are that CHANGELOG section. It does nothing for a candidate version, or when the tag already exists.

The GitHub Release keeps each release's notes, so under the [release-notes policy](release-history.md) older release sections can later be removed from `CHANGELOG.md`.

Choosing `candidate` in step 1 opens a PR that only bumps the candidate, for when a change landed without one.

The workflow needs **Settings → Actions → General → Allow GitHub Actions to create and approve pull requests** turned on: https://github.com/mcataloe/leap_framework/settings/actions. PRs opened by the workflow's token don't start other workflows, so the Prepare release workflow runs every check itself before opening the PR.

## Agent Pack

Release the framework first when both change. The Agent Pack has the same tool and workflows, with tags `leap-agent-pack-vX.Y.Z`; its compatibility range with the framework lives in its manifest.
