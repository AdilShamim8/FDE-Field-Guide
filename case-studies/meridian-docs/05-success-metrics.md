# Success metrics - Meridian assistant engagement

Reviewed 2026-12-26. Synthetic scenario. These are the metrics a real engagement
would baseline before delivery and measure after; no numbers here are claimed
as achieved.

## Primary metrics (from the ticket system)

- Mean handle time for policy questions: baseline 6.2 minutes; target under 4.
- Escalation rate to supervisors: baseline 14 percent; target under 8.
- Citation rate: baseline 0 percent; target 95 percent of policy answers.
- Restricted-topic compliance incidents (agent answering a restricted question):
  baseline about 3 per day; target 0.

## Secondary metrics

- New-agent ramp time to unassisted policy answering (supervisor assessment,
  subjective scale recorded as such).
- Assistant decline rate: a healthy assistant declines when it should; a
  decline rate above 30 percent signals retrieval gaps, not success anxiety.

## Measurement discipline

- Baselines are recorded before delivery, from named ticket queries, on a
  named date. Post-delivery measurement uses the same queries on the same
  data window.
- The evaluation plan separates system correctness (golden
  cases) from business impact (these metrics). Passing golden cases does not
  prove business impact; it proves the measurement instrument works.
- Attribution rule: handle-time movement is reported alongside escalation-rate
  movement, because an assistant that speeds answers by guessing shows up as
  handle time down and escalations up.

## Evidence note

All baselines are scenario inputs. The targets are engagement judgments. In a
real deployment this document is signed by the sponsor before build starts,
which is what makes the later business-impact report comparable to something.
