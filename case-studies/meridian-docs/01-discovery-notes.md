# Discovery notes - Meridian assistant engagement

Reviewed 2026-12-26. Synthetic scenario, written as the real artifact would be.

## Sessions

- Session 1, ops director (45 min): ramp time for new agents; the weekly
  question heatmap from the ticket system; frustration with inconsistent
  answers between agents.
- Session 2, contact-center supervisor (30 min): the eight policy documents live
  in one shared drive folder; two of them (claims, insurance) are restricted to
  supervisors and legal; agents answering a claims question from memory is a
  compliance incident.
- Session 3, senior agent (shadowing, 2 hours): watched 14 policy questions
  handled; 9 answered from memory, 3 looked up in the documents, 2 escalated to
  the supervisor. Agent used a personal sticky-note cheat sheet.
- Session 4, IT lead (20 min): no budget for new infrastructure this year; the
  assistant must run where the shared drive syncs; no data may leave the
  tenant's storage boundary.

## Observed workflow (as shadowed)

Question arrives via chat, agent greets, agent searches memory or walks to the
supervisor desk, agent paraphrases policy from memory, agent types the answer.
No citation is given to the customer. When the policy is restricted, the
supervisor takes over the chat entirely.

## Quantified observations (synthetic scenario inputs)

- 14 questions per agent per day, 40 agents (from the ticket system).
- Mean handle time for a policy question: 6.2 minutes (ticket timestamps).
- Escalation rate to supervisor: 14 percent (tickets tagged escalated).
- Restricted-topic questions reaching agents: about 3 per day (compliance log).

## Open questions recorded

- Who owns each policy document after publication? (Unresolved at discovery.)
- Does the ticket system expose an API for the question heatmap? (IT lead: yes,
  read-only, shared with two other internal tools.)

## Evidence note

Every figure above is a scenario input authored for this case study. In a real
engagement these are the numbers you would pull from the ticket system with the
supervisor watching, and the write-up would carry the query and the date.
