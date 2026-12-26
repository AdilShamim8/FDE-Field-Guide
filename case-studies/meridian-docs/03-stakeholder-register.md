# Stakeholder register - Meridian assistant engagement

Reviewed 2026-12-26. Synthetic scenario.

| Stakeholder | Role in the problem | Influence | Interest | Engagement plan |
|---|---|---|---|---|
| Ops director | Sponsor; feels the ramp cost, approves spend | High | High | Weekly steering; owns success metrics |
| Contact-center supervisor | Day-to-day owner; compliance responder for restricted questions | High | High | Co-design sessions; owns the escalation rule |
| Senior agent | The workflow expert; the shadowed exemplar | Medium | High | Prototype tester; voice of the floor |
| Agents (40) | The users; their behavior determines adoption | Low individually | High collectively | UAT cohort; feedback channel in the tool |
| IT lead | Owns the storage boundary and the ticket API | High | Medium | Architecture review; owns integration approval |
| Legal operations | Owns restricted-policy wording | Medium | Medium | Sign-off on scope filtering design |
| Compliance officer | Owns the incident log | Medium | High | Sign-off on audit design; receives the audit feed |

## Conflicts recorded

- Ops director wants the assistant live in six weeks; IT lead will not rush the
  storage boundary review. Resolution: phase 1 runs inside the existing
  boundary (see the deployment plan).
- Legal wants restricted policies fully invisible to agents; the supervisor
  wants agents to know a restricted policy exists so they can route the
  question. Resolution: the assistant declines with a routing hint, never
  with the restricted content (see the security review).

## Evidence note

A register like this is maintained during the engagement; this one documents
the synthetic scenario. Influence and interest are engagement judgments, labeled
as such, not measurements.
