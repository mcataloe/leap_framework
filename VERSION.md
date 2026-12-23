# LEAP Version

Current version: 0.14.0
Status: released; tag leap-framework-v0.14.0
Last updated: 2026-12-23

Each qualifying push to `main` carries a stable version and publishes a Git tag named `leap-framework-vX.Y.Z` with a GitHub Release. [CHANGELOG.md](CHANGELOG.md) records the changes. See [Releasing](docs/maintainer/releasing.md) for release preparation and validation. Active files do not use versioned filenames.

## Framework release provenance (checked 2026-11-19)

Earlier docs recorded baseline `0.1.9` with tag `leap-v0.1.9`. No such tag exists in either repository, so do not describe `0.1.9` as a published release.

The verified published GitHub prereleases are `v0.1.10-alpha` and `v.0.1.11-alpha` (both 2026-05-29), in https://github.com/mcataloe/leap_framework. No stable release tag exists before `0.2.0`, the first release under the `leap-framework-v` tag format.

## Agent Pack

The bundled Agent Pack derives its version and date from this file. Its [manifest](agent-pack/manifests/latest.json) and templates carry those values, and its managed sections embed [LEAP Core](docs/leap-core.md) verbatim. The [standalone Agent Pack](https://github.com/mcataloe/leap_agent_pack) retains its independent version history, including the `leap-agent-pack-v0.2.0` tag.
