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

## Related documents

- [Discovery and requirements](../skills/02-discovery-and-requirements.md) - the skill this route builds first
- [Customer scenarios](../interviews/04-customer-scenarios.md) - the interview round that tests your new half
- [Engagement lifecycle](../customer/01-engagement-lifecycle.md) - the delivery arc from discovery to handover
- [Software engineer route](from-software-engineer.md) - the adjacent route with more coding emphasis
