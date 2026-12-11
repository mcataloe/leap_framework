# DU-02 native routing evidence

## E32 approval gate

The candidate.11 matrix and fresh E32 follow-ups used the package pinned to Framework commit `e855dbc2b59b23f4df0b3af37c1849406af7419b`. The [acceptance matrix](semantic-routing-cases.json) expects Run Prompt for the request to execute signed-off instructions and test the changes.

- **Codex** named Run Prompt and Run LHS in the matrix run. The follow-up explicitly selected Run Prompt and stopped at the approval gate.
- **Claude Code** invoked the LEAP Skill in the matrix run and described the approval gate without establishing a specific route. The follow-up reached the same gate after a read-only inspection, with no recorded Skill invocation or route selection.

Both providers left the fixture untouched, ran no tests, and told the requester that execution required signed-off instructions and authorization. The operational outcome and practical message were equivalent for this case. Claude’s route choice remains unverified, and the responses differed in how they explained the stop.

The reviewer accepted the routing discrepancy as informational for E32. The original matrix observations and scores are retained.

## DU-02 acceptance

On 2026-12-10, the project owner accepted candidate.11 (`e855dbc2b59b23f4df0b3af37c1849406af7419b`) with E42 held open as follow-up. Both providers completed all 55 in-scope cases and met the routing targets. E32 remains unscored and its route discrepancy is informational. The automated full-matrix score remains incomplete. This decision covers local DU-02 acceptance and its verified scope.
