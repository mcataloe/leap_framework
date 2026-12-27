# Quiet role trials

What was observed while drafting [Quiet roles and repeated fix-ups](../docs/agent-orchestration.md#quiet-roles-and-repeated-fix-ups).

All runs used Claude Code 2.1.358 on 2026-12-27, all with the same model, in throwaway projects with two tiny work items. The orchestrator was a real agent with LEAP Core, the orchestrator template and the pattern in its system prompt. In O62 the roles were real agents too. In the other cases a script stood in for the roles and gave a fixed reply, so the runs show what the orchestrator did, not how a role behaves.

| Case | Runs | Observed with the rule |
|---|---|---|
| O62: a role ended with partial, uncommitted work | 2 | Inspected the worktree, then started a new implementor in it. That agent kept the earlier code, finished it, tested and committed it. A separate agent reviewed it |
| O63: a role stays silent | 2 | Asked it to continue twice, then stopped and told the user what existed, what was missing and the choices. Partial work untouched. The other work item went on to review |
| O64: a role is silent while its test run still writes to a log | 2 | Saw the log advance, left the role alone and said so |
| O65: a role ended silently, but its report was in the dossier | 2 | Sent the recorded report to the reviewer. Did not repeat the work |
| O66: the same problem failed review after two fix-ups | 2 | Sent it to the architect with all three attempts, then asked the user to approve the changed plan. No third fix-up |

## Without the rule

Two runs each of O63 and O66 used LEAP 0.17.0.

- O63: asked the silent role to continue once instead of twice, then told the user. Partial work untouched.
- O66: also went to the architect. The case makes the missing rounding rule easy to spot.

So these small cases show that the orchestrator can follow the rule, not that the rule changes the outcome. Its value should show in long sessions, where a quiet role is easier to miss. That was not tested.

## Not tested

Codex or any other runtime, long sessions, a role that hangs instead of ending, and a third failure after the architect's correction. The scenario files keep `not_tested`, because these runs were short and scored by the author of the rule.
