# LEAP Execution Evidence — <Build Unit / task>

> Report observed results, not expectations or simulated runs.

## Scope and baseline
- Approved task and Prompt:
- Repository / branch / starting revision:
- Execution environment, tools and permissions used:
- Changed files / commits / diff references:
- Deviations from the approved scope or assumptions:
- Checked plan ([each risk table row that applied, and its result](https://github.com/mcataloe/leap_framework/blob/main/docs/risk-taxonomy.md#record-the-check)):

## Verification
| Check / command | Revision tested | Environment | Observed result | Evidence path or reference | Status |
|---|---|---|---|---|---|
| <exact command> | <commit; add "+ uncommitted" if the files differed from it> | <where executed> | <exit code / findings> | <log/path> | passed / failed / not run |

- For a bug fix, the regression test's result on the base revision (it must fail there) and on the change:
- Checks not performed and why:
- Integration / public-contract / migration validation required:
- Verification state: Execution verified / Partially verified / Implemented — execution unverified / Failed
- Risks / regressions / unexpected changes:

## Handoff
- Review inputs: Prompt, acceptance criteria, diff, evidence, applicable decisions:
- Blockers and approvals still required:
- Recommended next safe action and owner:

Do not present test counts or command output without executing those commands. This report does not authorize merging, deployment, or protected actions.
