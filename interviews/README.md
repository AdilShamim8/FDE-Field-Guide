# Interview preparation

Practice engineering decisions, customer discovery, and clear explanations of work you can defend. Reviewed 2026-10-09. This collection contains authored practice questions and rubrics informed by published guides; it is not a set of authenticated company interview transcripts. Previously asserted hiring conversion rates had no traceable measurement and are withdrawn. The 2026-11-29 expansions add chapters 9 through 19 - screens, selection signals and scorecards, interviewer-side loop design, mock transcripts, a preparation schedule, company research, offer evaluation, follow-up and rejection analysis, a drill bank, a story worksheet, and loop logistics - plus fill-in [templates](templates/README.md), all authored practice material on the same terms.

## Reading order

1. [Interview process](01-interview-process.md) - preparation framework; confirm the actual loop with your recruiter
2. [Coding and technical rounds](02-coding-and-technical.md) - constrained engineering exercises
3. [System design](03-system-design.md) - architecture and trade-off discussion
4. [Customer scenarios](04-customer-scenarios.md) - authored role-play scripts
5. [Behavioral rounds](05-behavioral.md) - practice story structures; use your own events and measurements
6. [Take-homes](06-take-homes.md) - proposed deliverables and acceptance checks
7. [Question bank](07-question-bank.md) - synthesized prompts and suggested responses
8. [Coding solutions](08-coding-solutions.md) - runnable exercises and their limits
9. [Recruiter and hiring manager screens](09-recruiter-and-hiring-manager-screens.md) - first-call filters, response shapes, and logistics
10. [Selection signals and scorecards](10-selection-signals-and-rubrics.md) - how loops convert round performance into decisions, and a self-assessment
11. [Designing FDE loops](11-designing-fde-interview-loops.md) - interviewer-side round design, calibration, and debrief protocol
12. [Mock interview transcripts](12-mock-interview-transcripts.md) - an authored full loop with annotated exchanges and a debrief
13. [Preparation schedule](13-interview-prep-schedule.md) - a four-week day-by-day plan with a day-of playbook
14. [Company and role research](14-company-and-role-research.md) - reading postings, employer research passes, and red flags
15. [Offer evaluation](15-offer-evaluation.md) - offer anatomy, verification questions, and negotiation practice
16. [Follow-up and rejection analysis](16-followup-and-rejection-analysis.md) - same-day debriefs, follow-up cadence, and the rejection worksheet
17. [Practice drill bank](17-practice-drill-bank.md) - timed solo drills per round with self-scoring standards
18. [Story inventory worksheet](18-story-inventory-worksheet.md) - eight story slots, calibration, and the follow-up pressure test
19. [Onsite and remote loop logistics](19-onsite-and-remote-loop-logistics.md) - remote setup, onsite travel, and between-round recovery

## Templates

Fill-in [worksheets](templates/README.md) implement the debrief, scorecard, story, follow-up, and drill chapters: copy them and complete them the same day the event happens.

## Dataset and checks

The [question dataset](dataset/fde_interview_questions.json) contains 53 curated practice records. Its historical `tested_at` lists are unverified company attributions, and `verified_date` is a legacy declaration, not an event record. The sixteen records added on 2026-11-29 carry no company attribution in `tested_at` and are marked as authored practice. Read the [dataset status](dataset/README.md) before reusing it as research.

From the repository root, with the reference dependencies installed:

```bash
.venv/bin/python -m pytest interviews/code -q
.venv/bin/python interviews/dataset/validate_dataset.py
.venv/bin/python interviews/dataset/ten_pass_verification.py
```

The JSON checks validate structure, declarations, and cross-references. They do not verify that a company asked a question or approved a rubric. Unit tests validate the exercised code paths, not production deployment readiness.

## Related documents

- [Expert practicum](../learning-paths/expert-fde-practicum.md) - build evidence you can defend
- [Reference project](../portfolio/reference-project/README.md) - bounded implementation and executable checks
- [Evidence discipline](../STYLING.md) - source and claim requirements

## Further reading

- [Nehal Vyas](https://fde.hinehal.com/blogs/fde-interview-questions) - published preparation guidance
- [Sundeep Teki](https://www.sundeepteki.org/advice/the-definitive-guide-to-forward-deployed-engineer-interviews-in-2026) - practitioner guide; not a company scoring policy


## Academy additions (2026-12-26)

- [Build versus buy round](20-build-vs-buy-round.md) - the frame, worked prompts, common mistakes, and rubric
- [Business impact round](21-business-impact-round.md) - defending measurement plans instead of inventing numbers
- [Interactive mock rounds](simulators/README.md) - a deterministic scenario runner with rubric scoring and expected reasoning
