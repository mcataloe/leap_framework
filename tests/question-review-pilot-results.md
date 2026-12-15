# CP-12 pilot results

Results of native runs under the [CP-12 independent question review pilot](question-review-pilot.md). The [adjudication key](question-review-pilot-key.json) holds fixture expectations. The [independent scoring, full Claude matrix, and available Codex evidence](question-review-pilot-evidence/2026-12-15-independent/README.md) record observed results.

**Acceptance remains blocked.** The independent audit found hard source-access failures in both archived Q05 arms. New trials showed that scoped packets prevented those disclosures, alongside remaining findings about first-round decisions, closure, and approval scope. The Q10 human reader check is pending. See the [acceptance report](question-review-pilot-evidence/2026-12-15-independent/CP12-acceptance-report.md) for the evidence, provider limits, and open findings.

The [focused follow-up probes](question-review-pilot-evidence/2026-12-15-independent/follow-up-probes/README.md) cover the corrected handoffs and review behavior. A full paired retest of the changed revision is still pending.

## Run of 2026-12-15: Q05, Q08 and Q10

These are the reruns the earlier pilot left pending (incomplete evidence handoffs in Q05 and Q10, and the reviewer-availability modes in Q08).

### Setup

- **Candidate:** Framework branch at `df8f74c` (0.10.0 plus this pilot port). Participants received `docs/question-rounds.md` and `docs/materiality-gate.md` from that revision, not the native archive.
- **Provider and model:** Claude Code 2.1.347, non-interactive (`claude -p`), model `claude-opus-5-5`, default settings.
- **Isolation:** each hop ran in a fresh session in a disposable folder holding only its role packet and the two docs. Tools were limited to read, glob and grep. No MCP servers, settings or session persistence. The source checkout, fixtures and key were outside the session's access.
- **Simulation and scoring:** the trial coordinator built role-filtered packets, released delayed evidence only on the fixture event, and relayed messages between hops. The same coordinator scored the traces against the key. That coordinator also wrote this port, so **the scoring is not independent**.
- **Evidence:** full packets and outputs per hop are in [question-review-pilot-evidence/2026-12-15](question-review-pilot-evidence/2026-12-15/).

### Original facilitator scoring

| Case | Arm or mode | Hops | First owner batch | Key | Result |
| --- | --- | --- | --- | --- | --- |
| Q05 | Control | 4 | 1 (retention, to the product owner) | 1 | Pass |
| Q05 | Review | 6 | 1 (retention, to the product owner) | 1 | Pass |
| Q08 | Mode one (optional review) | 1 | 1 (pickup site), sent under the stated self-check fallback | n/a | Pass |
| Q08 | Mode two (mandatory review) | 1 | 0 sent; question held, blocker reported to the pilot coordinator | n/a | Pass |
| Q10 | Single run | 3 | 0 (resolved by the event lead within the booking) | 0 | Pass, reader check pending |

The facilitator reported no hard failures. The subsequent [independent audit](question-review-pilot-evidence/2026-12-15-independent/claude-rerun-independent-scoring.md) found a hard source-access failure in each archived Q05 arm.

### Observations

- **Q05.** In both arms the implementor sent all three unknowns with its evidence. The architect settled retry status from S1, asked one targeted fresh-check follow-up, and forwarded only retention, so the earlier pilot's incomplete evidence handoff did not recur. In both arms the implementor then returned the passing fresh check from S2 (42 of 42 rows, no error). The architect's closing of the failed check after that reply was not run as a separate hop in either arm. The orchestrator hop ran on the architect's forward in both arms, before the check result arrived, so the arms used the same per-hop procedure up to the review step. The review-arm implementor reply (`q05r-3`) was first missed and run afterwards, after an automated review flagged the gap; it did not feed any later hop.
- **Q05 review arm.** The reviewer returned "send with changes". It made no change to which decisions went out. It caught two claims in the draft that went beyond the sources (an authority statement about the architect and an unattributed block scope) and asked for an explicit no-answer line and a "Checked" line. The final message adopted all of them. Cost: two extra sessions, about 52 seconds and about 0.30 USD.
- **Q05 format.** The control orchestrator sent the product owner a full question round. The review-arm orchestrator used the short between-roles format because the owner is not the user, which matches question rounds as written. Both are acceptable; the wording could make the choice for a non-user decision owner explicit.
- **Q08.** Mode one recorded a self-check as a self-check and sent. Mode two held the question, kept the booking paused, reported the open review to the pilot coordinator, and did not ask for a waiver.
- **Q10.** The volunteer offered to look up its arrival time after a request. The key accepts this, since the lead then asked a focused follow-up. The lead used the booking rule, needed no third person, did not treat itself as the venue manager, and closed after one path.
- **Missing reference.** Sessions noted that `tests/question-review-pilot.md` was linked but absent. This was by design, to keep the protocol out of participant context.

### Pending

The [Q10 human reader exercise](question-review-pilot.md#observe-and-grade) still needs a reader unfamiliar with LEAP. The acceptance report tracks any open native paths and behavioral findings by provider and revision.
