# Selection signals and scorecards

Evidence status, reviewed 2026-11-29: the decision mechanics, signal taxonomy, and self-assessment below are an authored framework informed by published hiring guides and this repository's practice rubrics. They are not a company's internal rubric. No company interviewed with this document approved it, and predictive validity of any signal below is unmeasured.

This file is for two readers: candidates who want to know what a selection decision actually weighs, and engineers asked to interview FDE candidates who need a defensible structure. You get how loops convert round performance into decisions, the signal taxonomy that recurs across this guide's rubrics, how to demonstrate each signal with evidence, and a self-assessment scorecard for finding your own weak axis before the loop does.

## How selection decisions are structured

Across published practitioner accounts, FDE loops share a decision shape even when the rounds differ (pattern, not law):

- Independent rounds, shared axes - each interviewer scores their round on a small scorecard without seeing other rounds' feedback, then a debrief compares notes. The published three-axis model in [the interview process](01-interview-process.md) (technical depth, deployment realism, client communication) is one instance of this shape; many employers run the same idea with different labels.
- A floor on every axis - a candidate must clear a minimum bar on each axis rather than averaging out. A brilliant designer who cannot survive a hostile customer conversation fails on the communication floor, and no amount of architecture brilliance compensates for it. This is why the [customer scenario round](04-customer-scenarios.md) exists as its own round rather than a section of the technical screen.
- A debrief with a decision rule - the committee or hiring manager converts round scorecards into one of roughly three outcomes: strong hire, hire, no hire. The take-home rubric in [take-homes](06-take-homes.md) shows the band structure the rest of the loop mirrors.
- Calibration artifacts - interviewers anchor on shared anchors and written signals rather than gut feel. This is also why rubrics in this repository are published at all: candidates and interviewers converge faster when the signals are explicit.

Two consequences follow for candidates. First, you cannot strategize a single strong round; every round has a floor. Second, the marginal value of preparation goes to your weakest axis, not your strongest, because floors eliminate and peaks do not. The self-assessment at the end of this file exists to find that axis.

## What the signals mean

The taxonomy below consolidates the signals this guide's round chapters already score, so you can read any rubric in this collection as a variation of the same six signals. Each entry lists the signal, the observable behavior that evidences it, and the behavior that evidences its absence. This is our interpretation of the round rubrics in this repository, offered as a study aid rather than a scoring policy.

- Agency under ambiguity - evidence: you decompose a vague problem statement into a scoped question, state assumptions, and act on them; absence: you ask the interviewer what they want or stall waiting for specifications. Scored in [discovery questions](07-question-bank.md) and every scenario round.
- Ownership at the boundary - evidence: your incident stories end with what you personally decided and what you changed permanently; absence: your stories route blame to the customer, the model provider, or a teammate. Scored in [behavioral rounds](05-behavioral.md).
- Defensive engineering depth - evidence: happy path fast, then timeouts, validation, retries, and a test executed live; absence: pseudocode that never runs, or silence about failure behavior. Scored in [coding rounds](02-coding-and-technical.md).
- Deployment realism - evidence: you ask who operates the system, what leaves the customer boundary, and what happens when it breaks at night; absence: scale theater and public-endpoint defaults. Scored in [system design](03-system-design.md).
- Composure under pressure - evidence: under interruption you become more structured, not more defensive; absence: arguing with the role-played customer or freezing. Scored in [customer scenarios](04-customer-scenarios.md).
- Honest uncertainty - evidence: you say "I do not know, here is how I would find out" and label estimates as estimates; absence: invented numbers, or confident claims about companies' internal processes you cannot know. This signal runs through every round and is the cheapest one to demonstrate and the cheapest one to lose.

## Related documents

- [Interview process](01-interview-process.md) - the stage-by-stage loop and its three-axis decision model
- [Customer scenarios](04-customer-scenarios.md) - where composure and discovery signals are scored live
- [Behavioral rounds](05-behavioral.md) - ownership and agency signal practice with story structures
- [Take-homes](06-take-homes.md) - a published band rubric showing how committees convert signals to outcomes
- [Project selection masterclass](../portfolio/04-project-selection-masterclass.md) - the portfolio-side rubric with the same band logic

## Further reading

- [Nehal Vyas interview guide](https://fde.hinehal.com/blogs/fde-interview-questions) - practitioner account of loop structure and rejection archetypes
- [Sundeep Teki interview guide](https://www.sundeepteki.org/advice/the-definitive-guide-to-forward-deployed-engineer-interviews-in-2026) - frontier-lab loop descriptions that informed this taxonomy
