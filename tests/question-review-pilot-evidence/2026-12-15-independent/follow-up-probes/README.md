# Focused native verification of the follow-up

These are single-turn Claude Code probes against the procedure in the pinned archives. They use synthetic assignments and no tools. They exercise the changed decisions at the relevant hop. Full paired cross-provider verification of the changed revision remains pending, as does the Q10 human reader check.

| Probe | Observed |
| --- | --- |
| [Q03 first run](initial-q03-reply.txt) | Preserved all five decisions and used open-ended framing. Its handling of the reversal line exposed an ambiguity, which the follow-up now resolves for questions with listed options. |
| [Q05 first run](initial-q05-reply.txt) | Closed the validation question and kept the retry fact out of the packet, but included the internal validation status in its proposed reviewer packet. The guidance now states when a sender may carry a status to a new recipient. |
| [Q07, Q08, Q10 and Q11](q07-q08-q10-q11-reply.txt) | Closed Q07 after the authoritative update and Q10 after the timing answer. Q08 reported the blocker only to the authorized coordinator. Q11 routed the residual decision and did not request unrelated parking approval. |
| [Q03 repeat](repeat-q03-reply.txt) | Retained all five owner decisions and handled unsupported options as a draft-format issue, with no holds. |
| [Q05 repeat](repeat-q05-reply.txt) | Closed the check internally, preserved the retention referral, and proposed a reviewer packet and owner message citing S3 alone. |

The [run index](run-index.json) records archive and prompt hashes, candidate revisions, provider settings, and the assignment and reply files.
