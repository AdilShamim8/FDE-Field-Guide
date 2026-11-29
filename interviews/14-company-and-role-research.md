# Company and role research

Evidence status, reviewed 2026-11-29: the research method and question lists below are our recommendations. Employer-specific interview structure in this file is deliberately absent; loops change and unverified company claims are exactly what this repository's [audit](../AUDIT.md) withdrew. Verify the loop with your recruiter rather than from third-party summaries.

This file is for candidates who have a target employer or a scheduled loop. You get a method for reading an FDE posting so it tells you what the job actually is, a research checklist for the employer, questions to prepare per round, and the red flags that should change your approach or your decision. Research is the cheapest round to pass and the only one you control completely.

## Reading the posting

A posting is a requirements document with an audience, and reading it like an engineer beats reading it like a job seeker. The [getting hired chapter](../job-market/03-getting-hired.md) covers title variations - forward deployed engineer, deployment engineer, solutions engineer under some employers, field engineer - and the same disambiguation applies here. Then triage the posting into three layers:

- Hard requirements - years of experience, clearance, location, on-call stated obligations, language requirements. These filter mechanically; if you do not meet one, the question is whether it is truly hard, which is a recruiter conversation, not a resume gamble.
- Signal requirements - "customer-facing experience", "thrives in ambiguity", "comfortable with travel". These are the selection axes in prose form; map each one to your evidence using [selection signals](10-selection-signals-and-rubrics.md) before writing anything.
- Context lines - the team's mission paragraph, the customer verticals named, the tools listed. These are your research directions, not your resume keywords.

Three specific reads worth doing on any FDE posting. Travel: read the exact phrasing - "up to 30%" and "significant travel" are different commitments, and the interview is where you convert the phrase into an actual pattern (discovery weeks, standing onsite, quarterly waves). On-call: if the posting is silent, the handover question in your interviews is how you learn who carries the pager after a pilot converts. Customer vertical: regulated-industry customers change the job materially; the [regulated industries playbook](../case-studies/04-regulated-industries-playbook.md) describes what that work looks like, and the posting's vertical tells you how much of that playbook is your daily reality.

## Researching the employer

Four passes, in order of signal per minute spent:

- Product pass - use the product's public documentation, not the marketing page. You are looking for the shape a deployment takes: what integrates, what runs where, what an operator does after go-live. One hour of documentation beats five hours of press coverage, because scenario rounds are set inside exactly that shape.
- Team pass - the posting's team and the leadership's public talks or writing. What you are calibrating: whether the team talks about customer outcomes or only about the platform, and whether the field-to-product loop exists in anything they have published. The reverse-interviewing questions in [behavioral rounds](05-behavioral.md) exist to test this live.
- Employer-archetype pass - place the company against the archetypes in [where FDEs work](../role/04-where-fdes-work.md): frontier lab, platform vendor, startup first-FDE, systems integrator, defense. The archetype predicts travel pattern, custom-versus-product code balance, and burnout vector better than any individual statement, and it tells you which interview questions matter most for that employer.
- Market pass - dated market context from the [market overview](../job-market/01-market-overview.md) and its methodology notes, so any headcount or demand claim you encounter is read with its coverage limits attached.

## Questions to prepare per round

Research converts into questions, and questions are scored in every round. Prepare three per round and keep them specific enough that the company website cannot answer them:

- Screen questions - "what does the loop look like and which round carries the most weight", "what travel pattern does this team actually run", "how are engagements staffed - solo or pods". The [screen guide](09-recruiter-and-hiring-manager-screens.md) has the full list.
- Technical questions - "how much of an engagement is greenfield versus extending the platform", "what does the code handover look like when a deployment stabilizes", "what internal tooling exists for the integration work". These signal you are thinking about the work, not the puzzle.
- Design questions - "which deployment topologies recur most for your customers", "where do engagements usually hit compliance friction". Answers calibrate your design round to the employer's actual estate.
- Scenario questions - "what did your hardest handover last year look like", "what happens when an FDE and a customer disagree on go-live readiness".
- Behavioral and debrief questions - the five reverse-interviewing questions in [behavioral rounds](05-behavioral.md): field-to-product loop, deployment veto authority, pager at day sixty, failed-pilot post-mortem, day-ninety success definition. These five read well in every round of every FDE loop.

## Red flags in postings and processes

Any one of these deserves a direct question before you invest weeks in a loop; several together deserve a decision:

- No travel percentage anywhere in the posting or the screen, after two direct asks.
- "Deployment strategist" or "forward deployed" in the title with a quota, pipeline, or revenue language in the body - that is a sales-adjacent role under an FDE name. Not a bad job, a different one; the [role comparison](../role/03-fde-vs-other-roles.md) separates them.
- A loop that cannot be described in stages or durations by the recruiter.
- Pressure to complete a take-home exceeding eight stated hours, or take-homes with no rubric and no reviewer conversation afterward.
- A hiring manager who describes customers primarily as obstacles or the field as a stepping stone to the platform team.
- Compensation pressure to name a number before level, on-call, or travel is discussed.

## Research checklist

- [ ] I can describe what the product does and where a deployment runs, from documentation, not the marketing page
- [ ] I have placed the employer against an archetype and can name what that predicts about travel and code balance
- [ ] I have three questions per round that the website cannot answer
- [ ] I know the exact travel phrasing from the posting and the actual pattern from a human
- [ ] I know which verticals the customers are in and what that implies for compliance work
- [ ] I have checked any market claim I care about against a dated source with stated coverage

## Posting vocabulary decoder

The same words carry different weights in different postings; the decoder lists the phrases worth translating before you calibrate to one:

- "Up to N% travel" and "significant travel" - the first is a ceiling, the second is an unpriced variable; only a human answer about the actual pattern converts either into information.
- "Fast-paced environment" - read as: understaffed relative to scope, and sometimes as: the team ships weekly and learns loudly. The interview question that distinguishes them: "what did the team learn the hard way last quarter?"
- "Wear many hats" - for an FDE posting this is the role described honestly; for a non-FDE posting it is usually a scope warning. The [role comparison](../role/03-fde-vs-other-roles.md) separates the two job families.
- "Customer-obsessed" versus "customer-facing" - the first is a value statement, the second is a structural fact about where you sit; only the second predicts what your calendar looks like.
- "Rockstar / ninja / 10x" - a culture signal more than a requirements signal; cross-check against the team's actual seniority in the interview.
- "Clearance required" or "eligibility" - hard filters with timelines; treat them as recruiter questions, never resume gambles.

The decoder's rule: every phrase you cannot convert into a question is a phrase you are guessing about, and the research pass exists to end guessing before the screen does it for you.

## Related documents

- [Getting hired](../job-market/03-getting-hired.md) - title disambiguation and positioning by background
- [Where FDEs work](../role/04-where-fdes-work.md) - employer archetypes for the archetype pass
- [Selection signals and scorecards](10-selection-signals-and-rubrics.md) - mapping posting language to your evidence
- [Behavioral rounds](05-behavioral.md) - the reverse-interviewing questions research feeds
- [Market overview](../job-market/01-market-overview.md) - dated market context with methodology limits

## Further reading

- [Anthropic FDE job description](https://job-boards.greenhouse.io/anthropic/jobs/5302966008) - a published posting to practice the three-layer triage on
