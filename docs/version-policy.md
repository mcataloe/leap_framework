<!--
LEAP_DOC_METADATA:
  audience: user, maintainer, agent
  doc_type: reference
  authority: canonical
  applies_to: leap
END_LEAP_DOC_METADATA
-->

# Version recommendations

For work with a declared version and release policy, recommend the increment from the accepted change and the contracts the project supports, including documented prerelease commitments. Record what changed, who depends on it, and the supporting evidence. Re-evaluate on a changed base, squash, or edited change. An unresolved compatibility finding holds the affected version decision until it is resolved.

| Recommendation | Evidence |
|---|---|
| Major | The accepted change breaks a supported contract. Verify the underlying change approval and the affected compatibility declarations and migration path. |
| Minor | The accepted change adds a compatible capability. |
| Patch | The accepted change makes a compatible correction or an update the project classifies as maintenance. |
| Skip | The event is already applied, wholly outside the release unit, or consists solely of verified bookkeeping. |

Apply the highest warranted bump per independently versioned unit. Mixed bookkeeping and substantive changes use the substantive changes. Follow a project's declared policy for initial development and alternative version schemes. For SemVer, **patch** is the third number, even when the project calls it the release number.

Lead each user-facing recommendation with the full target release version and bump type, for example **0.3.0 (minor)**, followed by the reason and evidence. Put a candidate or prerelease identifier in supporting metadata when it matters for the writer. If the decision is pending or the event warrants no bump, state that outcome without proposing a release version.

## Decision and application

For LEAP Framework, prepare the chosen stable version with the change. A qualifying push to `main` publishes that version's tag after validation of the accepted commit. See [Releasing](maintainer/releasing.md) for the Framework's cadence and writer.

A recommendation binds repository, ref, exact before and after commits, release unit, policy revision, recommended increment, evidence and reason. Record a successful application separately, including the selected increment, previous and resulting versions, and the event receipt. In write-enabled scope the supported recommendation proceeds by default once the required evidence and checks pass. If an authorized owner records an override before application, bind the actor, reason, increment, and evidence to the same exact event and release unit. Apply an override within policy that still satisfies the supported compatibility findings. A correction after application is a new recorded decision. Preserve published history.

Version application uses the project's authorized writer and permissions. The approval for the underlying change and the project's rules for publishing and deploying still apply. If the project's writer or policy is unknown, retain the recommendation and hold the write.

## Downstream adoption

Record the binding in the existing repository release guidance or [Program Profile](program-profile.md). The project's established version writer stays authoritative.

| Record | What to specify |
|---|---|
| Release unit | Files and supported contracts, plus how to distinguish shared and independent versions |
| Version authority | Source files, scheme, compatibility commitments, and prerelease rules |
| Trigger and cadence | The accepted event, how it is identified, and when the policy applies one bump |
| Writer and validation | Authorized tool and ref, exact target input, coherence checks, and recovery |
| Override authority | Authorized owners and the mechanism that authenticates and records their exact-event override |
| Publication | Who or what approves publishing, tagging, and deployment |

For a project with an npm package and lockfile, an adopting policy can treat a compatible fix to `2.5.0-rc.1` as `2.5.1-rc.1`. Compute that exact target first. Run `npm version 2.5.1-rc.1 --no-git-tag-version --ignore-scripts --workspaces-update=false` from the package root when those options fit the repo's setup. Verify the package and lockfile records and retain the project's separate release process. Repositories with multiple independent packages record and apply a choice for each affected release unit at their own cadence.

The Framework's event cadence and rollout are in [releasing LEAP](maintainer/releasing.md).
