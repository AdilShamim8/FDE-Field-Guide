# From QA Engineer to FDE

You already think in failure modes, which is the discipline most career changers lack and the one FDE interviews score hardest: the [failure maneuver](../skills/03-communication-and-storytelling.md) in a demo, the hardening beat in a coding round, and the prevention beat in a behavioral story are all QA instincts wearing different clothes. This route adds delivery ownership and the customer arc. Percentages below come from the historical 146-posting scrape (February-July 2026) and are not re-measured on the current sample.

## What you already have

- Test design as risk design - equivalence classes, boundary values, and blast-radius thinking translate directly into the [production readiness review](../deployment/03-production-readiness-checklist.md) mindset
- Regression discipline - the golden-set habit from [evaluation and testing](../ai/03-evaluation-and-testing.md) is a QA habit retrained on new artifacts; you already know why a regression suite exists
- Defect accounting - writing a defect with reproduction steps is the [defect ledger](../engineering/01-prototyping-and-pocs.md) habit; most engineers have to be taught it
- Tooling fluency - CI pipelines, mocks, and contract tests; the 34.0% of postings naming CI/CD is assumed ground for you
- Suspicion of green checkmarks - the instinct that a passing suite is a claim, not a proof, which is exactly the [evidence discipline](../STYLING.md) this repository runs on

## What you need to learn

- Building, not only breaking - writing the service under test end to end, where the [foundations lessons](foundations/README.md) start
- Customer discovery - asking operators about workflows before writing test plans about them; the [discovery question bank](../skills/02-discovery-and-requirements.md) is the entry
- Shipping ownership - deploying, monitoring, and carrying the pager for your own code, per the [engagement lifecycle](../customer/01-engagement-lifecycle.md)
- Production debugging without a repro kit - triage from logs and metrics rather than a defect report, per [debugging methodology](../troubleshooting/01-debugging-methodology.md)

## Projects to build

- Tested triage service - build the [ticket triage reference](../portfolio/reference-project/README.md) or equivalent, but differentiate on the evaluation artifacts: a labeled set with an adjudication log, a defect ledger, and a drill that proves the rollback - the parts you would demand from anyone else, written by you
- Test-first thin slice - one [project brief](../portfolio/02-project-ideas.md) built where the golden set is written before the service, with the sampling date stamped on every score; this makes your QA identity the portfolio's spine rather than a footnote
- Incident story conversion - take three production escapes you filed as defects and rewrite them as [STAR+P stories](../interviews/05-behavioral.md) with the prevention beat; QA engineers' defect histories convert to ownership stories with unusual ease

## Suggested path and timeline

1. [Foundations](foundations/README.md) end to end, including the SQL and HTTP lessons - roughly four to six weeks part-time.
2. The tested triage service with its evaluation artifacts - four weeks.
3. [Customer scenario rehearsal](../interviews/04-customer-scenarios.md) with doubled weight - your risk is defending quality gates as process rather than as customer protection, so practice the framing where the gate is their insurance.
4. The [interview preparation schedule](../interviews/13-interview-prep-schedule.md) with the story inventory started from your defect history.

Count ten to fourteen weeks part-time. The [expert practicum](expert-fde-practicum.md) remains the depth check for any route; its evaluation and recovery gates are where you will move fastest.

## Your advantage

You are credible about failure. In a customer room, the engineer who says "here is exactly how this breaks, here is what it costs, and here is the control that catches it" is the one trusted with the rollout plan - and that sentence is a QA engineer's native language. Lead with it.

## Related documents

- [Foundations course](foundations/README.md) - the delivery-depth on-ramp
- [Evaluation and testing](../ai/03-evaluation-and-testing.md) - your existing discipline applied to AI systems
- [Debugging methodology](../troubleshooting/01-debugging-methodology.md) - triage without reproduction steps
- [Software engineer route](from-software-engineer.md) - the adjacent route with more build emphasis
