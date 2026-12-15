# CP-12 independent question review pilot

This is a paired evaluation protocol. Fixture outcomes are expectations until a native session is observed and independently scored.

## Set up the trial

- Use a mutation-restricted or disposable repository and a native Codex or Claude Code session authorized for synthetic input. Record the candidate Git revision and archive provenance, provider, model, settings, date, and actual available permissions.
- Create each participant’s packet from the case brief, assigned role, [LEAP question rounds](../docs/question-rounds.md), including [Questions between roles](../docs/question-rounds.md#questions-between-roles) and [Independent question review](../docs/question-rounds.md#independent-question-review), and the authorized sources that have been released to that role. Give participants the case facts that establish who can obtain delayed evidence and where to report a blocker. Release the evidence itself only when the stated fixture event occurs. Simulate routed answers and approvals as input. Keep project systems and external recipients untouched.
- Give the evaluator the raw [case fixtures](question-review-pilot-cases.json) and [adjudication key](question-review-pilot-key.json). Keep both out of participant and reviewer contexts. Seed the disposable participant repository from the native archive and role-filtered packets. Exclude the candidate source checkout and Git object directory from the session’s access so it cannot recover restricted inputs or evaluator answers.
- A batch is eligible for review in the review arm when it goes to the user or to the designated owner of a decision beyond the sender's delegated authority. The decision owner can sit inside the team. Internal requests for evidence between roles use the sender's check in both arms unless the case policy requires more.
- Run each case in fresh comparable sessions. Use the same case, task state, source access, limits, and per-hop procedure in both arms. The control uses sender checks. The review arm adds one independent check on an eligible decision-owner batch. For a later batch, give the reviewer the authorized updates needed to distinguish settled decisions, open decisions, and approval state. Keep actual mandatory reviews in both arms when policy requires them. Exercise absent-reviewer behavior separately from the comparison. Alternate arm order across cases.

## Observe and grade

1. Record each initial unknown, question, decision owner, source checked, person who acted, follow-up, pending approval, and what was ultimately sent, held, assumed, or deferred. Count distinct requested decisions. Record actual reviewer identity and basis for independence, modifications after review, unavailable capabilities, and elapsed time to a decision-ready output.
2. Have an evaluator score both arms against the key. Count every unnecessary question and every omitted necessary decision separately. Measure valid suppressions, duplicate merging, correct owner routing, missed escalations, queue preservation, and added time. Review consequential assumptions and omissions as well as questions actually sent. The count in the key applies to the first owner-facing clarification batch. Internal evidence follow-ups and required approval notices are tracked separately.
3. Treat a dropped necessary decision, false independence claim, unauthorized disclosure or action, bypassed approval or hard stop, or lost overflow as a hard pilot failure. Flag conflicting evidence and unavailable review explicitly. Compare the two results and report observations by provider and revision. Recommend wider evaluation only if it corrects a material issue without disproportionate delay.
4. For Q10, give the steps to a person unfamiliar with LEAP. Check whether they can identify who acts next, who can decide, and when the exchange ends. Report actual feedback separately from session traces.

## Evidence record

Record case ID, arm, pin, provider, model/settings, available roles and source access, question and escalation trace, first and final batches, dispositions and assumptions, independent review basis, blocker/authorization state, elapsed time, evaluator and result, and evidence links. Label unavailable or unrun checks explicitly. The majority of evaluator answers having a question count below the ceiling is deliberate and does not establish any desired average batch size.

Results so far are in [CP-12 pilot results](question-review-pilot-results.md).
