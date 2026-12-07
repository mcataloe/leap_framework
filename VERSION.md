# LEAP Version

Current version: 0.3.0-candidate.1
Status: unreleased candidate; no release tag

Releases are Git tags named `leap-framework-vX.Y.Z`, each with a GitHub Release. Between releases, every behavior change bumps the candidate suffix (`0.2.0-candidate.1`, `.2`, and so on). [CHANGELOG.md](CHANGELOG.md) records the changes; how to bump and release is in [Releasing](docs/maintainer/releasing.md). Active files do not use versioned filenames.

## Framework release provenance (checked 2026-11-19)

Earlier docs recorded baseline `0.1.9` with tag `leap-v0.1.9`. No such tag exists in either repository, so do not describe `0.1.9` as a published release.

The verified published GitHub prereleases are `v0.1.10-alpha` and `v.0.1.11-alpha` (both 2026-05-29), in https://github.com/mcataloe/leap_framework. No stable release tag exists before `0.2.0`, the first release under the `leap-framework-v` tag format.

## Agent Pack

The Agent Pack is versioned independently. Its current version is in its [manifest](https://github.com/mcataloe/leap_agent_pack/blob/main/manifests/latest.json); its templates embed [LEAP Core](docs/leap-core.md) verbatim. Tag the Agent Pack only after `scripts/check_pack.py --framework` passes.
