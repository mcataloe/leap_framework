<!--
LEAP_DOC_METADATA:
  audience: user, maintainer, agent
  doc_type: canonical-reference
  authority: canonical
  applies_to: leap-framework
END_LEAP_DOC_METADATA
-->

# LEAP Question Rounds

The one format for every LEAP question to the user. It applies to every workflow and Skill that asks: Discovery, Recon and Recon Lite, Charter, Prompt generation, Pressure Test, Governance, Cleanup, orchestrator decision requests, repository setup, and the writing-style Skill. A workflow may ask fewer questions than this allows. It never uses another format or a higher limit.

The [Materiality Gate](materiality-gate.md) decides **whether** to ask. This page decides **how**, including the [option test](#option-test) that every listed answer must pass.

## Before a round

1. **Sweep the evidence first.** Use everything already at your disposal and approved for the task, as the [Discovery evidence sweep](user/leap-discovery.md#leap-discovery-non-mutating-by-default) describes: the conversation and earlier answers, project memory or companion, the repository and its docs, the tracker, connected tools, and current external sources the project allows.
2. **Gate every question.** Each question passes the Materiality Gate on its own: a plausible answer would change scope, risk, the recommendation, the gate decision or the next action. Inspect what is discoverable. Assume and disclose what is safely assumable. Stop on a hard stop instead of asking.
3. **No duplicates.** Never ask what the sweep, an earlier answer or an earlier round settled. Never ask two questions that decide the same thing. Never ask for polish, confirmation, rapport or coverage.
4. **Test the answers.** Draft the options and apply the [option test](#option-test). If only one survives, there is no question to ask.

Zero questions is a valid round. Say so, state the assumptions you are proceeding on, and continue.

## Round limit

At most **five** questions per round. There is no minimum, and five is a ceiling, not a quota. Put tightly related questions in the same round. Put a question that depends on another question's answer in the next round.

- **Overflow stays visible.** When more questions qualify than fit, send the five that unblock the most, in decision and dependency order. List the rest as held, and check them again after the answers or new evidence, since some may be settled by then. Never drop a held question silently.
- **Approvals are separate.** A required approval (a hard stop, a protected action, a release) does not count toward the five and does not wait behind the round. Send it to its designated approver as soon as it is known, name what it covers, and keep the affected work paused until it is granted. Unrelated work keeps moving.
- **From a waiting list.** When an orchestrator keeps a [list of what waits on the user](agent-orchestration.md#questions-and-decision-requests), choose the questions for the round as above, then send them in the list's order and under the list's numbers. The numbers in a round may then start above 1 and skip.

## Round estimate

Open every round with a header line:

```text
Round <n> of about <m>. Checked: <sources the sweep read>.
```

- Estimate `m` from the open Needs Decision items and the dependencies between them: how many rounds it takes when each round carries the questions that are ready.
- Revise `m` after each round. When it changes, say why in a few words, for example "up from 2: the answer exposed a migration question".
- Stop when further answers would not change the result, even if the estimate said more rounds. Do not hold rounds open to reach the estimate.
- If the user declines a round or says to proceed, state the assumptions you are proceeding on and continue. A hard stop still stops.

## Question format

This section is the reusable part of the page. A Skill that asks questions carries the same text in its folder as `references/question-format.md`, so it works when the Skill is installed on its own. Edit it here, then copy it. `tests/check_framework.py` rejects a copy that differs.

<!-- LEAP_QUESTION_FORMAT_BEGIN -->

Open the round with `Round <n> of about <m>. Checked: <sources read>.` Ask at most five questions and list any others as held. Zero questions is a valid round.

Each question has these parts, in this order:

| Part | Holds | When |
|---|---|---|
| Question | A number and one decision, in bold | Always |
| `Changes:` | What the answer changes | Always |
| Options | Lettered choices, each with what it gains and what it gives up | Two or more choices pass the option test |
| `Ruled out:` | A choice the reader would expect to see, and the evidence against it | Only when its absence would surprise them |
| `Recommended:` | One letter and why, or `none` | With options |
| `Would reverse it:` | What is most likely to change the recommendation or, after `none`, what would settle it | With options |
| `Working assumption if unanswered:` | The safe assumption that applies, or what stays paused | Open-ended questions |

### Option test

Materiality applies to the answers as well as the question. List an option only when all three are true:

1. **An informed owner could pick it.** On the evidence you have, you can name a priority or condition that would make it the best choice.
2. **No other option beats it.** Drop an option when another is at least as good on everything that matters to this decision and better on something. That includes a bare version of an option that is listed with a sensible safeguard. When every option should have the safeguard, state it once as an assumption.
3. **It leads somewhere different.** Picking it changes what happens next.

As a quick check, read the gains and gives-up side by side. If one option gives up nothing, or another gains nothing, the list fails the test.

Then count what is left:

- **Two or more:** ask. Two real options are better than four padded ones.
- **One:** look once more for a real alternative. If there is none, do not ask. When it is safe to assume, state it as an assumption with what ruled the others out, and continue. When it needs approval, at a hard stop or on a decision reserved to an owner, send an approval request for that one action: what it covers and what happens if it is declined. Do not invent alternatives to it.
- **None:** ask an open-ended question when the owner must supply a fact, value, policy, or designation and the evidence gives no grounded options.

Do not overcorrect:

- Rule an option out with evidence, not preference. Never drop a real contender because you do not recommend it.
- Never add an option, or make a weak one sound stronger, to balance the list.
- Keep an option the user raised, or say under `Ruled out:` why it is gone.
- A clear recommendation is still welcome. The test is whether the other options are real choices, not whether the decision is close.

### Wording and layout

- Word the options neutrally and at comparable depth. Put no recommendation markers, "preferred" labels, or attribution of who proposed an option inside the list, and no recommendation before or among the options.
- A combined or staged path is its own lettered option and must pass the test too. If it beats one of its parts outright, drop that part.
- `Recommended:` names one lettered option and compares only that question's own options.
- Where Markdown renders, indent each option as a list item that starts with its bold letter, with a blank line between options. Put `Recommended:` and `Would reverse it:` in a quote block, in italics with bold labels. Separate questions with a horizontal rule. Elsewhere, keep the same order.

```markdown
Round 1 of about 2. Checked: AGENTS.md, src/session/, deploy config, open PRs, issue #41.

**1. Where should session state live?**

Changes: the infrastructure Build Unit and the latency checks.

  - **a.** A managed cache. Gains: fast reads, and room to grow without rework. Gives up: a new service to run and monitor before launch.

  - **b.** A database table. Gains: nothing new to run, and existing backups cover it. Gives up: a database read on every request, and a later migration if load grows.

Ruled out: in-process memory, because the deploy config runs two instances and sessions would not be shared.

> _**Recommended: b.** Expected launch load is low, and it adds nothing to operate._
>
> _**Would reverse it:** a latency target the database cannot meet at launch._

---

**2. Who approves changes to session expiry rules?**

Changes: whether expiry is a hard stop for this Build Unit.

Working assumption if unanswered: the security owner named in AGENTS.md.
```

<!-- LEAP_QUESTION_FORMAT_END -->

A ready decision stays in the round even when it needs the open-ended form.

## Questions between roles

These rules apply in every direction: up, down, and between peers. [Messages between roles](agent-execution-roles.md#messages-between-roles) defines who may talk to whom and what peers can settle. When roles hand work to each other (implementor, architect, reviewer, orchestrator, or people on a team), a question passes through several hands before it reaches the person who can decide. At every hop:

- The **person asking** sweeps the evidence it can reach and gates each question before sending it. It sends only what remains, with what it checked, what it learned, what is missing or conflicting, and what is blocked.
- The **person asked** checks the handed-off evidence and its own sources, and answers what it can within its authority. When the person asking holds something likely to settle a question, such as a test observation or a file it can read, it asks one focused follow-up instead of passing the question on.
- When further exchange is unlikely to help, the person asked forwards only the questions still open. Carry the authorized evidence and latest disposition to the next role. Keep the original open referral with any status update that still applies, so the next role can see both the request and what has changed.
- The **decision owner** is whoever is authorized to make the call: the user, a business owner, or a designated approver. A question reserved to a decision owner goes to them by the authorized route, and dependent work stays paused. Do not loop between roles without a credible new lead, and never treat silence or a helper's view as a decision.

Check what each recipient may receive before routing a handoff, review packet, or owner question. Apply the same access rules to source references, excerpts, and derived facts. Keep restricted details in the originating record. A status update you may read can still have a narrower audience than the new message. Include a source, fact, or status only when the recipient is authorized to receive it and it helps them act. In the recipient-facing `Checked:` line, name only sources you can share with that recipient.

Record each answer in the work item's [dossier](work-item-dossier.md), in its Discovery log, and also in the tracker item or PR the question went out through. When current authoritative evidence settles the question and covers its conditions, close it and tell the person who asked. Track any material follow-up separately, with the specific work it affects. Reopen the decision if new evidence changes the answer. Only the question that finally reaches the user uses the round format on this page. Internal requests for evidence between roles stay short and do not open a round.

For example, an implementor has three open questions. The architect settles one from the design notes and a second after asking the implementor for a test result. Only the third, a product rule, goes to the orchestrator, with the evidence already gathered, and the orchestrator routes it to the product owner.

### Independent question review

Every question gets the sender's own check. Some also need an independent check before they go out:

- **Required** when separate roles do the work, the question goes to the user or another decision owner, and acting on a wrong answer would be costly to undo. Costly to undo means an irreversible or destructive data change, a public contract, a security, privacy or compliance position, or rework beyond the work item.
- **Required** when the project's policy says so, or when a pilot such as the [CP-12 question review pilot](../tests/question-review-pilot.md) selects it.
- **Not required** otherwise, including questions between roles and work done by a single agent.

An approval request is not a question. It goes to its approver as soon as it is known and does not wait for this check. The reviewer must be independent of the sender, and a self-check is never reported as independent.

- Give the reviewer the complete proposed message, including the opening round line and any options, recommendation, or held items the recipient would see. Include the decision owner, the stakes, authorized source references, and material assumptions. Where practical, let the reviewer read the authorized evidence before seeing the recommendation.
- The reviewer looks for questions already answered, decisions left out, safe alternatives to asking, options that fail the [option test](#option-test), and real contenders left off the list. Fix format gaps with the applicable question format and keep ready decisions in the batch. A review finding that would add work or an approval needs an applicable rule and a trigger established by the case. The sender checks that basis before adopting the finding. The sender stays accountable, and the owner still decides.
- Record what review actually happened, by whom, and on what basis it counts as independent.
- When a required independent reviewer is not available, do not send. Leave the check open, report it to the authorized recipient, and keep the gated action paused. A new evidence request needs its own credible source and authorized route. When the review is optional and the policy allows a self-check fallback, use it and record it as a self-check.

## Check before sending

Before you send a round, check it and fix anything that fails. If a check cannot be completed, say so in the round.

1. The header gives the round number, the estimate and what the sweep checked. A changed estimate says why.
2. Every question passed the Materiality Gate and has a `Changes:` line.
3. No question repeats something already settled, and no two decide the same thing.
4. There are no more than five questions.
5. Each question has two or more options that pass the option test, with a recommendation and reversal condition, or uses the open-ended format. No real contender was dropped without a reason.
6. Nothing claims a source was read that was not, and no approval, owner, date or decision was invented.

Discovery's [pre-return QA pass](user/leap-discovery.md#pre-return-qa-pass) adds its own checks for the Domain / Concept Brief.
