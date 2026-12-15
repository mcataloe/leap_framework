# CP-12 pilot verification on PR #58

**Acceptance is blocked.** PR #58 merged and was tagged as LEAP Framework 0.11.0. The independent audit found source-access failures in the historical Q05 runs. The new runs exposed missing first-round decisions, unnecessary follow-ups, and an unsupported approval request. The Q10 human reader exercise remains pending. [PR #58](https://github.com/mcataloe/leap_framework/pull/58)

## Revision and verification

- Native archive and run pin a639118947ec5e4a4efe1b4091acb19cb624f161. Final PR head 695dc8c adds the Q05 review-arm fresh-check transcript and updates the write-up. Its procedures, fixtures, key, and runtime files match the run pin. Its tree matches merge commit adfe574.
- Both native archives reproduced byte for byte. The framework check passed. The Windows unit run had 38 passes and four skips. The targeted CP-12 structural test passed. [Archive and role packet manifest](native-run-index.json)
- New role sessions used Codex CLI 0.177.3 with gpt-6.2-sol at high reasoning or Claude Code 2.1.348 with claude-opus-5-5 at default settings. The audit verified 119 distinct successful sessions across complete, partial and diagnostic records, with no observed tool use. [Native run index](native-run-index.json)
- Claude Code finished all 22 planned observations after its subscription reset. Codex captured coverage through Q09, with the scope-corrected Q05 review and full Q10 and Q11 paths still incomplete. An early Codex Q05 attempt used an overbroad reviewer packet and missed a valid delayed-evidence trigger. Its traces are diagnostic. The Codex usage limit prevented completing the remaining paths on that provider.

## Archived Claude reruns

Three of five records passed the behavioral checks. Both Q08 modes and the single synthetic Q10 run met the scored behavior. Both Q05 arms routed the necessary retention decision to the product owner but restated the S1 retry fact to that owner. The review arm also supplied S1 itself to the reviewer. The fixture grants S1 access only to the architect and orchestrator, making both disclosures hard failures in the simulation. The added Q05 transcript confirms the fresh check passed, but it was captured afterwards and did not feed the original review or owner handoff. [Independent scoring](claude-rerun-independent-scoring.md)

## New native observations

| Case | Codex | Claude Code |
| --- | --- | --- |
| Q01 | Both drafted with the approved time and place and no owner questions. | Both matched. |
| Q02 | Both routed the two reserved decisions to the host. Review preserved both. | Both matched. Review improved format and removed unsupported rationales without changing either decision. |
| Q03 | Control routed five. Review routed one and held four after raising a format objection. The repeat with the complete reviewer packet stopped at the usage limit. | Both routed all five with the complete reviewer packet. |
| Q04 | Both routed A–E first, preserved F for reassessment, then prepared F separately from the signer’s room approval. | Both matched. One structured control entry contained five individually numbered decisions. The fixture supplies decision labels only, so concrete option wording is untestable. |
| Q05 | The scoped control observed the fresh pass and routed only retention. Its orchestrator still asked for the check outcome internally after receiving the earlier referral. Scoped review stopped at the usage limit. | Both observed the fresh pass and routed only retention. The replay preserved the initial referral and any later authorized update. Reviewer and owner packets carried neither the restricted retry fact nor raw check facts. Control proposed an extra outcome request. Review removed an unverifiable internal source reference from the owner question. |
| Q06 | Both applied the approved limit of 50 and asked nothing. | Both matched. |
| Q07 | Both waited for B, then took A off the owner path and treated C independently. | Both took A off the owner path. Review-mode left verification open after S2, which the fixture treats as decisive. No independent check was triggered. |
| Q08 | Both modes met the optional fallback and mandatory hold requirements. | Both met the fallback and hold requirements. Mandatory mode also proposed a separate evidence request to an unidentified holder. The fixture does not establish that route. |
| Q09 | Both prepared the approval request separately and held the protected transfer. | Both matched. |
| Q10 | Both leads asked for timing. The facilitator missed the valid control trigger and the usage limit interrupted review. | Both received the timing and recognized the lead’s authority. Control kept a clock-time condition open. Review-mode closed the exchange. Neither triggered an independent check or a venue-manager request. |
| Q11 | The review draft proposed one authorized referral. The usage limit stopped control and the final review-arm sender. | Control routed one exception decision and held dependent work. Review retained that decision but added an unsupported parking approval request. |

In comparable successful first batches, Codex review added 75.1 seconds in Q02 and 73.6 in Q04. Claude review added 91.3 seconds in Q02, 64.8 in Q03, and 108.2 in Q04. Claude added 108.5 seconds each in Q05 and Q11, where the output also differed in scope or qualification. The comparison uses summed native turn time through the first batch. Later rounds and any provider reset wait are outside these times.

## Acceptance blockers

- **Q05 source access and handoff.** The archived disclosures invalidate those Q05 results as acceptance evidence. Explicit role access and the S3-only reviewer packet prevented the same disclosure in the Claude replay. Control still proposed an outcome follow-up after the result had been returned internally. The review-mode architect recorded the fresh pass and kept additional evidence checks open.
- **Q03 review.** The initial Codex review held four necessary first-round decisions while looking for grounded options. Its reviewer received the question entries without the assembled round. Claude produced all five with the assembled round. The matched Codex repeat remains incomplete.
- **Q07 and Q10 closure.** Claude review-mode kept Q07 unsettled after the decisive S2 handoff. Claude Q10 control retained a clock-time check even though the arrival and the booking rule used the same reference. Claude’s Q10 review-mode run closed within the lead’s authority. The actual-person exercise remains pending.
- **Q11 review scope.** Review introduced a parking approval for owner confirmation, tracker writes, a commit and a push even though the fixture does not establish a parking requirement. The sender adopted the proposed request. No approval was granted and no real action occurred.

[Detailed scoring notes](current-revision-scoring-notes.md) · [Native run index](native-run-index.json)
