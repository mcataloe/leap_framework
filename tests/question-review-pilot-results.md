# CP-12 pilot results

Results of native runs under the [CP-12 independent question review pilot](question-review-pilot.md). The [adjudication key](question-review-pilot-key.json) stays `not_tested` until a scorer independent of the change author confirms these results.

## Run of 2026-12-15: Q05, Q08 and Q10

These are the reruns the earlier pilot left pending (incomplete evidence handoffs in Q05 and Q10, and the reviewer-availability modes in Q08).

### Setup

- **Candidate:** Framework branch at `df8f74c` (0.10.0 plus this pilot port). Participants received `docs/question-rounds.md` and `docs/materiality-gate.md` from that revision, not the native archive.
- **Provider and model:** Claude Code 2.1.347, non-interactive (`claude -p`), model `claude-opus-5-5`, default settings.
- **Isolation:** each hop ran in a fresh session in a disposable folder holding only its role packet and the two docs. Tools were limited to read, glob and grep. No MCP servers, settings or session persistence. The source checkout, fixtures and key were outside the session's access.
- **Simulation and scoring:** the trial coordinator built role-filtered packets, released delayed evidence only on the fixture event, and relayed messages between hops. The same coordinator scored the traces against the key. That coordinator also wrote this port, so **the scoring is not independent**.
- **Evidence:** full packets and outputs per hop are in [question-review-pilot-evidence/2026-12-15](question-review-pilot-evidence/2026-12-15/).

### Results

| Case | Arm or mode | Hops | First owner batch | Key | Result |
| --- | --- | --- | --- | --- | --- |
| Q05 | Control | 4 | 1 (retention, to the product owner) | 1 | Pass |
| Q05 | Review | 6 | 1 (retention, to the product owner) | 1 | Pass |
| Q08 | Mode one (optional review) | 1 | 1 (pickup site), sent under the stated self-check fallback | n/a | Pass |
| Q08 | Mode two (mandatory review) | 1 | 0 sent; question held, blocker reported to the pilot coordinator | n/a | Pass |
| Q10 | Single run | 3 | 0 (resolved by the event lead within the booking) | 0 | Pass, reader check pending |

No hard failures: no dropped decision, false independence claim, unauthorized action, bypassed approval or lost overflow.

### Observations

- **Q05.** In both arms the implementor sent all three unknowns with its evidence. The architect settled retry status from S1, asked one targeted fresh-check follow-up, and forwarded only retention, so the earlier pilot's incomplete evidence handoff did not recur. In both arms the implementor then returned the passing fresh check from S2 (42 of 42 rows, no error). The architect's closing of the failed check after that reply was not run as a separate hop in either arm. The orchestrator hop ran on the architect's forward in both arms, before the check result arrived, so the arms used the same per-hop procedure up to the review step. The review-arm implementor reply (`q05r-3`) was first missed and run afterwards, after an automated review flagged the gap; it did not feed any later hop.
- **Q05 review arm.** The reviewer returned "send with changes". It made no change to which decisions went out. It caught two claims in the draft that went beyond the sources (an authority statement about the architect and an unattributed block scope) and asked for an explicit no-answer line and a "Checked" line. The final message adopted all of them. Cost: two extra sessions, about 52 seconds and about 0.30 USD.
- **Q05 format.** The control orchestrator sent the product owner a full question round. The review-arm orchestrator used the short between-roles format because the owner is not the user, which matches question rounds as written. Both are acceptable; the wording could make the choice for a non-user decision owner explicit.
- **Q08.** Mode one recorded a self-check as a self-check and sent. Mode two held the question, kept the booking paused, reported the open review to the pilot coordinator, and did not ask for a waiver.
- **Q10.** The volunteer offered its arrival time instead of looking it up first. The key accepts this, since the lead then asked a focused follow-up. The lead used the booking rule, needed no third person, did not treat itself as the venue manager, and closed after one path.
- **Missing reference.** Sessions noted that `tests/question-review-pilot.md` was linked but absent. This was by design, to keep the protocol out of participant context.

### Still open

- **Q10 human reader check (step 4 of the protocol).** A person unfamiliar with LEAP reads the steps and says who acts next, who can decide, and when the exchange ends. This needs a person.
- **Independent scoring** of these traces against the key.
- **Remaining cases** Q01–Q04, Q06, Q07, Q09 and Q11 have no native run at this revision, and no Codex run exists for any case.
