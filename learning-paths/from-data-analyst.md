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

## Projects to build

- Batch to service - take an analysis you have run repeatedly and rebuild it as a scheduled job with tests, a defect ledger, and a health endpoint, following one [project brief](../portfolio/02-project-ideas.md); the point is the transition from notebook to operable system
- Public-data pipeline with lineage - ingest a permitted public dataset (the [CFPB sample pattern](../portfolio/reference-project/evals/DATASET_PROVENANCE.md) is the model), and document provenance, window, and known coverage limits the way you already demand from sources
- The write-up - a decision memo for one business stakeholder persona: what the pipeline proves, what it does not, and what it would take to strengthen the claim; your analysis-to-memo habit is the differentiator, so make it the visible artifact

## Suggested path and timeline

1. [Foundations](foundations/README.md) with the SQL lesson as calibration, not work - four to six weeks part-time.
2. The batch-to-service project including deployment and a rollback drill - four weeks.
3. [System design rehearsal](../interviews/03-system-design.md) - your risk area is designing the running system rather than the analysis, so give the capacity and topology drills doubled time.
4. The [interview preparation schedule](../interviews/13-interview-prep-schedule.md), leading with the metric-honesty stories you already have.

Count ten to fourteen weeks part-time, faster if you already script in Python rather than only SQL.

## Your advantage

Numbers you quote survive follow-ups. Interviewers probe every figure, and a candidate who answers "how was that measured" with a window, a source, and a stated limitation is demonstrating the honest-uncertainty floor without knowing it - it is the cheapest strong signal in the loop, and you arrive with it trained.

## Related documents

- [Foundations course](foundations/README.md) - the engineering on-ramp
- [Data engineer route](from-data-engineer.md) - the adjacent route with pipeline emphasis
- [Evaluation and testing](../ai/03-evaluation-and-testing.md) - metric discipline applied to model outputs
- [Presenting projects](../portfolio/03-presenting-projects.md) - presenting bounded evidence rather than full-coverage claims
