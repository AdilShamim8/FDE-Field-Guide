# From Data Analyst to FDE

You already do the half of discovery that engineers find hardest: profiling data, questioning its provenance, and distrusting aggregates that hide distributions. The FDE role adds building software on top of that judgment - pipelines and services you ship, not notebooks you present. Percentages below come from the historical 146-posting scrape (February-July 2026) and are not re-measured on the current sample.

## What you already have

- Data profiling as reflex - schema, nulls, distributions, and outliers before conclusions; the [data failure modes](../troubleshooting/03-common-failure-modes.md) are things you have already met
- SQL to fluency - the data-handling baseline most candidates fake; the [SQL lesson](foundations/02-sql-and-replay.md) is a review for you rather than new ground
- Metric skepticism - asking how a number was measured, by whom, over what window; the honest-uncertainty signal in [selection signals](../interviews/10-selection-signals-and-rubrics.md) is your trained default
- Stakeholder translation - turning analysis into a decision memo for a non-technical audience, which is the [decision brief](../skills/03-communication-and-storytelling.md) habit

## What you need to learn

- Software delivery - versioned, tested code that others run without you; the [foundations lessons](foundations/README.md) close this gap function by function
- Service and API shape - moving from batch analysis to a [running system](../engineering/02-apis-and-integrations.md) with failure behavior
- Deployment and operations - what happens after the notebook becomes a job: scheduling, retry, observability, per [deployment patterns](../deployment/02-deployment-patterns.md)
- Customer boundary work - the engagement arc from discovery to [handover](../customer/01-engagement-lifecycle.md), where analysts usually arrive strong on discovery and new on ownership

## Related documents

- [Foundations course](foundations/README.md) - the engineering on-ramp
- [Data engineer route](from-data-engineer.md) - the adjacent route with pipeline emphasis
- [Evaluation and testing](../ai/03-evaluation-and-testing.md) - metric discipline applied to model outputs
- [Presenting projects](../portfolio/03-presenting-projects.md) - presenting bounded evidence rather than full-coverage claims
