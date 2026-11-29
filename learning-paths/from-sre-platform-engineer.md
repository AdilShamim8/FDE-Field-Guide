# From SRE and Platform Engineer to FDE

You already keep other people's systems alive, which is half of the FDE job in a different orientation: instead of operating your company's platform for internal users, you will build and hand over systems inside a customer's estate for their operators. This route adds the customer arc - discovery, scoped delivery, and evaluation - to reliability instincts you already have. The percentages below come from the historical 146-posting scrape (February-July 2026) and are not re-measured on the current sample; read them as orientation, not as live demand data.

## What you already have

- Production ownership under pager pressure - the incident discipline FDE interviews score in behavioral rounds, including the habit of ending an incident with a permanent change
- Infrastructure and deployment fluency - the 47.0% of postings naming AWS and the container and CI tooling around it; you can size, deploy, and debug what you ship
- Observability practice - structured logs, metrics, and dashboards; the same discipline transfers to proving a system works at a customer site
- Blameless post-mortem writing - the exact communication artifact customer-facing incidents require
- Comfort operating inside constraints you did not choose - the daily condition of customer estates with their proxies, change freezes, and audit calendars

## What you need to learn

- Discovery before solution - the instinct to interview operators and map workflows before selecting technology; your training biases toward "make it reliable" before "is this the right thing"
- Building with ambiguity as an input - specs that are partial and stakeholders that contradict each other; the [ambiguity chapter](../skills/05-ambiguity-and-prioritization.md) covers the triage habits
- LLM application patterns - retrieval, extraction, and evaluation shapes you may not have operated; the [AI pillar](../ai/README.md) is the accelerated version
- Customer-facing communication - explaining risk and limits to non-engineers without the internal-platform luxury of a shared runbook dialect
- Scoping and saying no - engagement boundaries, change memos, and the trade-off conversations in [managing expectations](../customer/04-managing-expectations.md)

## Projects to build

- Reliability-flavored triage service - implement the [ticket triage reference](../portfolio/reference-project/README.md) or an equivalent classifier with a health endpoint, a rollback flag, and a restore drill; your differentiator is doing the operational artifacts better than career changers - the runbook, the kill-switch rehearsal, and the documented recovery time
- Public-data thin slice - pick one workflow from the [project briefs](../portfolio/02-project-ideas.md), scope it in one page with acceptance criteria, build it against a permitted public dataset, and hand it over with an exit-check list; the point is practicing scoped delivery, not the code
- Incident story conversion - take three real incidents from your on-call history and rewrite them in the [STAR+P structure](../interviews/05-behavioral.md) with measured results and the prevention beat; you already have the raw material interviewers want

## Suggested path

1. Work through the [discovery question bank](../skills/02-discovery-and-requirements.md) against a real or role-played workflow, and write the one-page problem statement.
2. Build the triage service project including the evaluation harness from [evaluation and testing](../ai/03-evaluation-and-testing.md); an SRE who ships an eval suite stands out immediately.
3. Rehearse the [customer scenario rounds](../interviews/04-customer-scenarios.md) with a peer; your risk area is jumping to operational fixes before the discovery questions.
4. Run the [interview preparation schedule](../interviews/13-interview-prep-schedule.md) with emphasis on the scenario and story weeks.

## Timeline

Expect eight to twelve weeks part-time if you already run production systems: two for discovery habits, four for the LLM application patterns and the project, two for scenario and story rehearsal. The [expert practicum](expert-fde-practicum.md) is the version for engineers who want the gates checked before applying rather than after.

## Your advantage

Operators trust you fast. In customer rooms, the credibility an SRE earns by saying "here is the pager burden this design creates, and here is the rollback" is the same credibility FDEs need on day one, and most career changers have to fake it. Lead with it: your interview stories should feature the reliability judgment, the handover discipline, and the post-mortem habits, with the customer arc as the thing you are visibly building.

## Related documents

- [Discovery and requirements](../skills/02-discovery-and-requirements.md) - the skill this route builds first
- [Customer scenarios](../interviews/04-customer-scenarios.md) - the interview round that tests your new half
- [Engagement lifecycle](../customer/01-engagement-lifecycle.md) - the delivery arc from discovery to handover
- [Software engineer route](from-software-engineer.md) - the adjacent route with more coding emphasis
