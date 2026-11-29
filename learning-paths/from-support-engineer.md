# From Support Engineer to FDE

You are the closest non-engineering neighbor to the role: you already sit at the customer boundary, triage the firehose, and know which workflows actually hurt. The transition adds the engineering half - building, testing, and handing over software - and this route is honest about its length: the historical 146-posting sample showed 0.0% entry-level FDE openings, so the path usually passes through an adjacent technical role first. The percentages below are from that same historical scrape and are not re-measured on the current sample.

## What you already have

- Customer proximity - daily exposure to real users, real complaints, and the tone management that [customer scenario rounds](../interviews/04-customer-scenarios.md) test under pressure
- Workflow knowledge - you know the ticket lifecycle, the escalation paths, and which categories dominate; this is the raw material of discovery
- Triage instinct - prioritizing under volume is structurally the same skill as an FDE routing a ticket stream, and your version is trained on live customers
- Product depth - understanding what the software actually does at the boundary, including the failure modes the docs omit

## What you need to learn

- Programming to delivery depth - not tutorials: functions, tests, and debugging under a clock, built through the [foundations lessons](foundations/README.md)
- Data handling - SQL and schema literacy sufficient to profile a customer's data, per the [SQL lesson](foundations/02-sql-and-replay.md)
- Building for operators - the empathy you have, applied as a design constraint: runbooks, review queues, and the [handover discipline](../customer/01-engagement-lifecycle.md)
- Scoped delivery - turning "the queue is a firehose" into a one-page brief with acceptance criteria, per [requirements to spec](../customer/02-requirements-to-spec.md)

## Projects to build

- Ticket automation on real history - export a permitted sample of tickets you personally handled, and build the [complaint pipeline](foundations/code/complaint_pipeline.py) pattern against it: normalize, categorize, and report defect counts; start where the data is real and the stakes are practice
- One workflow, one thin slice - pick the most repetitive workflow from your support work and build the smallest useful automation with a review queue, following one [project brief](../portfolio/02-project-ideas.md) as the shape
- The write-up - document the automation as a customer brief, an acceptance checklist, and a handover note, using the [customer brief template](foundations/customer-brief-template.md); your differentiator is the customer documentation quality

## Suggested path

1. Complete the [foundations course](foundations/README.md) end to end, including the SQL and HTTP lessons; do not skip the evaluation lesson, because it is what separates an FDE portfolio from a scripting portfolio.
2. Build the ticket automation project and its write-up.
3. Target adjacent technical roles first - support engineering at a technical depth, solutions engineering, or implementation roles - using the positioning matrix in [getting hired](../job-market/03-getting-hired.md); each step adds delivery ownership to your customer proximity.
4. From the adjacent role, run the [interview preparation schedule](../interviews/13-interview-prep-schedule.md) with the coding weeks doubled.

## Timeline

Count in quarters, not weeks: roughly one quarter for foundations and the first project, one to two quarters in an adjacent role accumulating delivery evidence, then FDE loops. Candidates who compress this by applying directly to FDE roles without the delivery half tend to fail the technical floors, which the loop cannot average away; see [selection signals](../interviews/10-selection-signals-and-rubrics.md) for how floors work.

## Your advantage

No FDE has your view of the ticket queue. In behavioral rounds, your stories are customer stories by default, and in scenario rounds your tone management is already trained. Frame the engineering half as the thing you are demonstrably building - repositories, tests, and the foundations certificate of work - and the customer half as the asset it is.

## Related documents

- [Foundations course](foundations/README.md) - the six-lesson engineering on-ramp
- [Beginner to FDE](beginner-to-fde.md) - the longer progression this route plugs into
- [Discovery and requirements](../skills/02-discovery-and-requirements.md) - converting your workflow knowledge into scoped briefs
- [Getting hired](../job-market/03-getting-hired.md) - the adjacent-role positioning this route uses
