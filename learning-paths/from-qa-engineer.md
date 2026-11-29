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

## Related documents

- [Foundations course](foundations/README.md) - the delivery-depth on-ramp
- [Evaluation and testing](../ai/03-evaluation-and-testing.md) - your existing discipline applied to AI systems
- [Debugging methodology](../troubleshooting/01-debugging-methodology.md) - triage without reproduction steps
- [Software engineer route](from-software-engineer.md) - the adjacent route with more build emphasis
