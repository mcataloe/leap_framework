# LEAP question format

This is a copy of [LEAP question rounds, Question format](https://github.com/mcataloe/leap_framework/blob/main/docs/question-rounds.md#question-format). Change it there, not here.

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
