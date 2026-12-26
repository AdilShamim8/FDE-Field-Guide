# Customer handover package template

The checklist an operating team signs to accept a system. Handover is complete when a
named person on the customer side can run, explain, and recover the system without you.

## Header

- System and version handed over:
- From (FDE team) / to (customer operators, named):
- Handover date and acceptance status:

## Components

- Runbook link (start, stop, health check, common failures, escalation):
- Access and credentials rotation procedure (who rotates, how often):
- Monitoring and alert routing (which dashboard, who is paged):
- Data retention, backup, and restore procedure (last restore drill date):
- Known limitations (explicit list, no softening):

## Acceptance

- The operator completed a supervised start/stop cycle on (date):
- The operator resolved a rehearsed failure using only the runbook on (date):
- The operator explained the system's failure modes back to the team (date):
- Escalation path and on-call handoff confirmed by (name, date):

## Open items at handover

- Item, owner, date committed (these transfer to the customer's backlog; an empty
  list here means the handover package is incomplete, not perfect):

## Evidence note

Acceptance is recorded with names and dates. A handover that has not been rehearsed is
a plan, and this package says so in its status field.
