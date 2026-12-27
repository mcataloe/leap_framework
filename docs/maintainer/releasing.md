# Releasing the LEAP Framework

A qualifying push to `main` carries one stable release number, whether it is a pull request merge, a direct push, or a push containing multiple commits. The [Publish release workflow](../../.github/workflows/publish-release.yml) validates the accepted tree and publishes its `leap-framework-vX.Y.Z` tag and release notes. A push with no accepted tree changes needs no release.

## Prepare the release with the change

1. Read the current version on `main` in [`VERSION.md`](../../VERSION.md) and check the [published tags](https://github.com/mcataloe/leap_framework/tags).
2. Apply the [version recommendation policy](../version-policy.md). Lead with the full release version and bump type, such as **0.3.1 (patch)**, and record the impact and reason in the change's pull request or direct-push commit.
3. Record the changes in [`CHANGELOG.md`](../../CHANGELOG.md) under `## Unreleased - <topic>`. Record any bundled Agent Pack changes in its changelog.

   Add one line that starts with `To upgrade:` for people who already use LEAP. Name what they must do beyond the normal update, such as a section to copy or a setting to add, and how to check that it worked. Write `To upgrade: nothing to do.` when that is true. The update preview shows these lines, and `scripts/release.py check` rejects a release without one.
4. Include the result of `python3 -B scripts/release.py release --next patch --expect 0.3.0` in the same change. Substitute the selected bump and inspected stable version. The shared writer rolls up the notes and updates the Framework and bundled Agent Pack records together.
5. Run the checks in [`AGENTS.md`](../../AGENTS.md). GitHub repeats the version check against the pull request's merge preview and against the original push to `main`.

A major release also needs the approved compatibility break, the updated bundled compatibility declarations, and its migration guide at `docs/migrations/X.Y.Z.md`. The release check verifies that the guide is part of the accepted change.

If `main` advances while the change is open, reconcile the version records on the new base and apply the recommendation again. The existing approval for the change covers its release preparation. Direct pushes use the same preparation and validation. A substantive push missing the stable version fails publication and needs a corrected change on `main`.

## Publishing and retrying

After the accepted push passes verification, GitHub publishes a tag on that commit and creates a GitHub Release using the Framework and bundled Agent Pack notes. Later pushes can each publish their own tag without moving an earlier tag. If an Actions run fails after the tag is written, rerun that run to finish its release. A tag already bound to another commit is a version collision. Preserve published tags and correct release history through a forward change. The [release history policy](release-history.md) covers older notes.

The published Framework 0.3.0 release is the baseline for this policy. Downstream projects use their own release cadence.

## Isolated version checks

The [recommendation report](../../.github/workflows/report-version.yml) captures the original push record and produces a read-only decision. To reproduce it, use `scripts/version_events.py report <push.json> --json-output <report.json>`.

For isolated prerelease testing, create an unchecked-out ref under `refs/heads/leap-version-canary/` at the reviewed source baseline. Initialize with `seed-canary <ref>`, then use `apply-canary <push.json> <ref>` in source order. Use a trusted, exact-event `--assessment <decision.json>` when the built-in rules cannot classify the change. The report supplies the decision scope. Use `check-ready <canary-ref> <source-tip>` to verify the original events were applied. The canary does not publish tags.

If a local version update leaves `.leap-release.lock/`, confirm the release command has exited. Check the saved originals against their destinations using `records.json` in that directory. Restore or reconcile the affected files before removing the recovery directory, then run `python3 -B scripts/release.py check`.

## Agent Pack

The bundled command at `agent-pack/scripts/release.py` delegates to the shared tool. Use `scripts/release.py notes VERSION --agent-pack` to read the pack's notes for a specific version. The [standalone Agent Pack](https://github.com/mcataloe/leap_agent_pack) keeps its independent release history and tags.
