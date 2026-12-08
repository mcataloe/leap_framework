# LEAP Team Read Template

Output template for [LEAP Team Read](../docs/team-read.md). Private to the requester; never posted or shared. Every claim about a person is cited or labeled (Observed, Stated, Reported, Inferred, Hypothesis, Unknown).

## Request

```text
Run LEAP Team Read.

My role and goal:
- <role, affiliation, tenure on the team, what I need to get done>

Work I will touch in the next quarter:
- <areas, shared components, processes, decisions>

People in scope:
- <names, or "the people whose decisions I will touch">

Approved sources:
- <team channels, tracker comments, code review, published notes,
  my own meeting notes, my own direct messages>

Storage location (private):
- <path or "chat only">

Writing or audience guide:
- <link, or none>

Working-style tendencies layer: yes / no
```

## Output

```markdown
# Team Read: <team>, <date>

Requester: <role>. Sources read: <list with date ranges>. Sources not reachable: <list>.
Next refresh: <date or trigger>.

## 1. Official versus observed structure

| Person | Affiliation | Official title (source) | Observed role (evidence) | Mismatch |
|---|---|---|---|---|

## 2. Decision map

| Decision type | Decides in practice | Expects consultation | Informed | Strength | Evidence |
|---|---|---|---|---|---|

### Gray areas

- **<area>:** who could claim it; what happened when it was crossed (cited).

## 3. Friction episodes

### <short name> (<date range>)

1. <dated step, cited>
2. ...

Norm revealed: <norm>. Strength now: Written / Stated / Practiced / Gray.

## 4. Person cards

### <Name>, <affiliation>, <observed role>

- **Decides or owns:** ...
- **Communication:** channel, length, tone, pace (cited).
- **Lands well:** ... (cited)
- **Creates friction:** ... (cited)
- **Disengages when:** ... (cited)
- **Appears to protect (Hypothesis):** ... Evidence: ... Would disprove it: ...
- **Working-style tendencies (if requested, confidence Low unless stated):**
  - Structure vs experimentation: L / M / H, confidence, evidence, would change it.
  - Thoroughness and follow-through: ...
  - Energy in group discussion: ...
  - Directness vs accommodation: ...
  - Composure under pressure: ...
- **How to work with them:** 3 to 5 concrete moves.
- **Counter-evidence:** ... or "looked for, none found".
- **Evidence quality:** <n> observations, <date range>, <sources>; thin / adequate.

## 5. My position

How others likely read me, and the two or three likeliest missteps.

## 6. Rules of engagement

1. <rule> (from <decision map row or episode>)

## 7. QA pass

- [ ] Claims cited or labeled; no unread source claimed
- [ ] No excluded topics; no clinical language
- [ ] Minimum evidence met or card marked thin
- [ ] Every hypothesis and tendency has a falsifier
- [ ] Both sides cited for gray areas and episodes
- [ ] Nothing posted, shared or changed
```
