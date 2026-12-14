<!--
LEAP_DOC_METADATA:
  audience: user, maintainer, agent
  doc_type: canonical-reference
  authority: canonical
  applies_to: leap-framework
END_LEAP_DOC_METADATA
-->

# Working through questions

Check what you can answer, ask the right person when something still matters, and pass on only what remains open. Apply the [Materiality Gate](materiality-gate.md) to decide whether to inspect, ask, assume, defer, or stop. Follow its [question limit](materiality-gate.md#ask) in every ordinary round.

## Who does what

- The **person asking** investigates, checks the question before sending it, and explains what would change.
- The **person asked** checks their own relevant sources and resolves, follows up, or routes the question. They become the person asking when they send a follow-up.
- The **decision owner** is the person authorized to make the call. They can be a peer or someone on another team. A required approval belongs to its designated approver.

People and agents can carry these responsibilities within their actual permissions. The roles in [Agent Execution Roles](agent-execution-roles.md) and the [Orchestrator Pattern](agent-orchestration.md#questions-and-decision-requests) show one way to assign them.

## Steps

1. **Look for the answer.** Check relevant authoritative sources you are allowed to use. Reuse credible, current evidence already gathered. Seek evidence with a reasonable chance of changing the next decision. Answer within your authority or disclose a safe material assumption where the Materiality Gate permits it.
2. **Check the question.** Apply the [pre-send check](#check-before-sending) to each question, including one you intend to ask back to the person who raised it. If none qualify, continue or report the next step without opening a question round.
3. **Ask the right person.** Use the authorized route. Include the work item or decision, what you checked and learned, any missing or conflicting evidence, what is blocked, and who can decide. Keep the handoff proportionate to the decision.
4. **Try to resolve it.** If you are the person asked, verify the relevant handed-off evidence and consult sources available to you. Answer what you can. Ask a focused, checked follow-up when the earlier person can supply information likely to settle the issue.
5. **Close it or pass it on.** Record answers and decisions in the agreed location. If further exchange is unlikely to help, send only the questions that still meet the gate to the next authorized person. Carry forward enough evidence to avoid repeating settled checks. Close the exchange when resolved, safely assumed, deferred, or blocked. Surface a hard stop or required approval promptly through its authorized route and keep unrelated eligible work moving.

The same steps apply each time responsibility changes. Helpers may gather evidence or check a question when the project and runtime allow it. The sending role checks their findings and remains accountable. Follow the existing [delegation policy](native-agent-delegation.md#helpers-at-every-level).

In software delivery, an implementor can be the person asking and the architect the person asked. When the architect sends the remaining question to the orchestrator, the architect becomes the person asking.

For example, a volunteer asks the event lead if a room can open early. The lead checks the booking and asks for the arrival time if that could settle it. If an exception is necessary, the lead passes the remaining question to the venue manager who can authorize it.

## Check before sending

- **Evidence.** Verify discoverable facts first. Identify the relevant sources, freshness, and material gaps. Distinguish evidence, assumptions, and unknowns.
- **Consequence.** Each question must still require input and have plausible answers that change the next decision, recommendation, or action. Remove questions that are already answered, safely assumable, cosmetic, or duplicative. Count distinct decision requests even when they share one bullet.
- **Recipient and wording.** Address the person who can answer or decide. Give enough context to understand the question and the effect of possible answers. For choices, use [the shared format](#presenting-choices).
- **Round and boundaries.** Send the smallest useful batch. Keep meaningful overflow visible and re-evaluate it after answers or new evidence. Track approvals separately and keep affected work paused at a hard stop. Check permissions, confidentiality, and any independent-review requirement before sending.

### Independent question review

Use an independent check when policy requires it or a scoped pilot selects it. In CP-12, the review arm adds an independent check on questions headed to the user or the designated owner of a decision beyond the sender’s delegated authority. The control arm uses the sender’s check. Both arms follow any independent-review requirement in the case policy. The decision owner can sit inside the team. Internal requests for evidence use the sender’s check unless policy calls for more.

Give the reviewer the questions, intended next decision, owner, source references and permitted access, and consequential assumptions or deferred unknowns. Where practical, let the reviewer inspect the evidence before seeing the sender’s recommendation. Check avoidable asks, omitted decisions, and safe alternatives. The reviewer’s disposition conveys no authority. Record what review actually occurred. When mandatory independence is unavailable, leave the check outstanding and escalate through the allowed channel.

## Presenting choices

When a question offers choices, let the user weigh the options before seeing the agent's view, so the recommendation informs the decision without anchoring it.

- Number each question. Under it, list lettered options. Word them neutrally and at comparable depth, and give each its own basis. Put no recommendation markers, "preferred" labels, or attribution of who proposed an option inside the list. A combined or staged path is its own lettered option.
- Directly after that question's options, add one `Recommended:` line naming a lettered option, with its rationale and the consideration most likely to reverse it. Stay within that question's domain: compare only its own options, and do not anticipate other questions. When the evidence supports no option, write `Recommended: none` and say what would settle it.
- Never place a recommendation before or among the options.

Layout, where the output renders Markdown:

- Put the question in bold. Indent each option as a list item that starts with its bold letter, and leave a blank line between options.
- After the last option, put the recommendation in a quote block, in italics with a bold label: one paragraph for `Recommended:` and one for `Would reverse it:`.
- Separate questions with a horizontal rule.

Where Markdown does not render, keep the same order: indented lettered options, then the `Recommended:` and `Would reverse it:` lines.

```markdown
**1. Where should session state live?**

  - **a.** In-process memory, because it is fastest and needs no new infrastructure.

  - **b.** A managed cache, because it survives restarts and scales across instances.

  - **c.** A database table, because it reuses existing storage and backups.

  - **d.** Start with the database table, then move to a managed cache if latency targets are missed.

> _**Recommended: d.** It needs no new infrastructure now and leaves a staged path if load grows._
>
> _**Would reverse it:** a latency target the database cannot meet at launch._

---

**2. Who owns session expiry rules?**

  - **a.** ...
```
