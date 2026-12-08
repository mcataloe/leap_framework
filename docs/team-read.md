<!--
LEAP_DOC_METADATA:
  audience: user, agent
  doc_type: canonical-reference
  authority: canonical
  applies_to: downstream-leap-projects
END_LEAP_DOC_METADATA
-->

# LEAP Team Read

LEAP Team Read builds a private, cited working model of a team you are new to, or one that has changed around you: who decides what in practice, how firmly each norm is held, where the gray areas are, and how each person prefers to work. Its purpose is to help one person contribute without stepping on toes, even when they are doing the work correctly.

It is advisory and non-mutating. It is not a performance review, an org chart of record, or a hiring tool, and it never replaces talking to people.

Invoke it with **Run LEAP Team Read** (alias: **LEAP Team Read**), or with intent such as "help me understand this team's dynamics". Use the [Team Read template](../templates/leap-team-read-template.md) for the output.

## When to use it

- You joined a team, a program, or a contract with no written hierarchy or decision rules.
- A change you made was reversed, or drew a reaction you didn't expect, and you want to know what norm you missed.
- A team changed: new members, a new lead, a reorganization, a new client contact.
- You are about to touch something many people share, such as a common library, a process or a cross-team standard.

Don't use it to settle a dispute, to build a case about someone, or when a direct question to the person would answer it faster.

## Hard boundaries

These hold regardless of what the requester asks. Treat a request that crosses one as a STOP under the [Materiality Gate](materiality-gate.md).

1. **Private to the requester.** The output is for the requester and their own assistant. It is never posted, shared, or written into a team system (chat, tracker, wiki, shared drive). It stores only in the private location the requester names.
2. **Not for employment decisions.** Don't produce or adapt a Team Read for hiring, firing, discipline, performance ratings, compensation or promotion.
3. **Work behavior only.** Leave out health, family, finances, religion, politics, protected characteristics, and personal-life events such as absences, appointments or errands, even when a source shows them. Don't note that something was left out.
4. **No clinical language.** No diagnoses, disorders or pathologizing terms ("narcissistic", "anxious", "on the spectrum"). Describe behavior and its effect on work.
5. **Approved sources only.** Access is not permission. Use only the sources the requester has approved for this purpose. Direct messages are limited to conversations the requester is part of, and are quoted minimally.
6. **Cite or label everything.** Every claim about a person cites its source and date, or carries a label from the evidence rules below.

## Evidence rules

Label each claim with one of:

| Label | Meaning |
|---|---|
| Observed | Seen directly in a cited message, ticket, review or record |
| Stated | The person said it about themselves or their norms, cited |
| Reported | The requester's own notes from a meeting or conversation, dated |
| Inferred | A reasoned reading of several observations, with the observations cited |
| Hypothesis | A tentative read of motive or tendency, with evidence and a falsifier |
| Unknown | Not visible in the approved sources |

- **Minimum evidence.** A person card needs at least three independent observations from at least two dates. Below that, mark the card *thin* and keep it to role and decision rights.
- **Counter-evidence.** Where a source shows the person acting against a pattern you describe, include it. A card with no counter-observation should say whether any was looked for.
- **Recency.** Prefer the last 90 days. Flag evidence older than six months, and anything from before a role change.
- **Context before character.** Explain friction by role, incentives, deadlines or contract boundaries before attributing it to temperament. One sharp message under deadline is not a trait.
- **Channel bias.** Written channels under-represent people who work by voice or in meetings, and over-represent those who post a lot. Say so where it skews a card.

## Procedure

### 1. Frame

Record the requester's role, goal, the work they need to touch in the next quarter, the people in scope, the approved sources, the storage location, and any writing or audience guide the project has. Keep the people list to those whose decisions the requester will touch; widen it only when that changes the next action.

### 2. Official versus observed structure

List what the formal sources say (titles, org charts, tracker roles, contract or vendor affiliation) beside what the work shows. Note every mismatch, such as a title that doesn't match the work someone does, or an owner field that nobody acts on. Affiliation matters: people from different companies on one team often answer to different managers and incentives.

### 3. Decision map

For each decision type the requester will touch, record who decides in practice, who expects to be consulted, who is informed, how firmly it is held, and the evidence. Typical types: scope and requirements, acceptance and QA, architecture and platform, shared components and standards, design and UX defaults, release and deploy timing, process and tooling, external or client commitments.

Rate how firmly each one is held:

| Strength | Meaning |
|---|---|
| Written | A document, ticket workflow or check enforces it |
| Stated | Someone with standing said it in a team channel |
| Practiced | Observed repeatedly, never written or stated |
| Gray | Unclear, contested, or claimed by more than one person |

Gray areas are the main finding. For each one, say who could plausibly claim it and what has happened when it was crossed.

### 4. Friction episodes

Reconstruct each notable episode as a dated timeline: what was proposed, who responded and how, what happened next, and what it was resolved to. Then name the norm the episode reveals and whether it is now Stated. Signals worth searching for: reverts, "please don't", "before you", "who approved", "heads up", "I'll leave it to you", a sudden move to a private channel, and short acknowledgements with no follow-through.

### 5. Person cards

Write one card per person in scope, using the template. Each card covers: affiliation, official title and observed role; what they decide or own; how they communicate; what lands well; what creates friction; when they disengage; what they appear to protect (a hypothesis with a falsifier); optional working-style tendencies; how to work with them; and the evidence quality.

**Disengagement signals** include longer response times on a topic, one-word or emoji-only replies, handing the topic to someone else, "up to you" without engagement, silence on a direct question, and reverting rather than discussing. One signal is noise; look for a pattern.

### 6. Working-style tendencies (optional layer)

Include this layer only when the requester asks for it. It describes tendencies in work terms, not personality.

- Use the five broad trait dimensions from personality research (openness, conscientiousness, extraversion, agreeableness, emotional stability), each expressed as a work behavior: for example, "prefers settled process over experimentation" rather than "low openness".
- Rate each one Low, Moderate or High with a confidence. **From written messages alone, confidence is Low by default.** Inferring personality from text has only modest accuracy, so these are hypotheses that guide how you approach someone, not facts about them.
- Each rating cites at least two observations and names what would change it.
- Don't use type systems such as MBTI or DISC unless the team itself already uses one and the requester asks for it. Even then, map to observed behavior and keep the confidence label.
- Never combine this layer with the excluded topics in the hard boundaries.

### 7. The requester's position

Describe how others are likely to read the requester from what they can see: role, affiliation, tenure, recent visible episodes, and whose "side" they may be assumed to be on. Name the two or three most likely missteps for someone in that position on this team.

### 8. Rules of engagement

Close with concrete moves: before touching shared work, who to tag and how long to wait; where to disagree (in private versus in a team channel); how to propose process changes; which channel carries decisions; and any repair worth making for a recent episode. Each rule links to the decision map or episode it comes from.

## Output, storage and refresh

- Use the [Team Read template](../templates/leap-team-read-template.md). Follow the project's writing or audience guide for tone. Keep the evidence labels: they are what make the read safe to act on.
- Date the read. Refresh it after a role change, a new member, a notable episode, or every 60 days while it is in use. On refresh, note what changed and retire claims that no longer hold.
- A tool-equipped agent may sweep approved sources (search by author, read threads around friction signals, read tracker comments and review discussions). A tool-less assistant runs the same procedure on material the requester pastes. The method doesn't depend on any tool.

## Pre-return QA pass

Before returning a Team Read, check:

1. Every person claim is cited or labeled, and no source is claimed that wasn't read.
2. Nothing from the excluded topics appears, and no clinical language is used.
3. Each card meets the minimum evidence or is marked thin.
4. Each Hypothesis and working-style rating names a falsifier.
5. Gray areas and friction episodes cite both sides where both are visible.
6. Nothing was posted, shared or changed in any team system.

## Related sources

- [Materiality Gate](materiality-gate.md)
- [LEAP Discovery](user/leap-discovery.md)
- [Team & Delivery Capacity Estimation](team-delivery-estimation.md)
- [Semantic routing](semantic-routing.md)
