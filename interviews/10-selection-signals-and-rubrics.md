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

## Converting signals into evidence

Interviewers can only score what they observe, so the practical question is what observable artifact carries each signal. Four carriers cover the loop, and each maps to preparation you can do before any interview is scheduled:

- Stories - for ownership, agency, and composure. A story carries a signal only when it contains a decision you personally made, a constraint that made it hard, a measured result, and a permanent change afterward. Build the inventory before the loop using the story worksheet; a story bank of eight covers nearly any behavioral probe. The [behavioral chapter](05-behavioral.md) defines the structure.
- Live performance - for defensive engineering depth, deployment realism, and composure. Signals here are unrehearsable in the narrow sense and highly rehearsable in the broad one: run the [runnable exercises](code/) under time pressure until narrating trade-offs while typing is a habit rather than a performance.
- Artifacts - for honest uncertainty and engineering depth. A repository with a pinned [architecture decision record](../portfolio/reference-project/docs/ADR-001.md), a defect ledger, and a failing-test demonstration carries more signal per minute than any verbal claim. See [presenting projects](../portfolio/03-presenting-projects.md) for the boundary between what a local artifact proves and what it does not.
- Questions - for deployment realism and honest uncertainty. The questions you ask across rounds are scored continuously; the reverse-interviewing lists in [behavioral rounds](05-behavioral.md) and [screens](09-recruiter-and-hiring-manager-screens.md) exist because of this.

A note on evidence discipline that cuts both ways: this repository's own [audit](../AUDIT.md) withdrew unsupported outcome claims, and interviewers run the same filter on candidates. Numbers you quote from your own work should survive the follow-up "how was that measured?" - if the honest answer is "it was an estimate", label it as one in the interview. Candidates who volunteer the measurement boundary of their own results demonstrate honest uncertainty in the act of reporting results, which is why this signal is the cheapest one to demonstrate.

## Candidate self-assessment

Score yourself honestly on each signal before scheduling a loop, using the same three bands the rubrics in this collection use. Findings drive where your remaining preparation hours go; a 2 on any single row is the row to fix first, because floors eliminate.

| Signal | Strong (3) | Adequate (2) | Weak (1) |
|---|---|---|---|
| Agency under ambiguity | I have decomposed vague briefs into scoped work more than once, with artifacts | I have done it once or needed a strong mentor | I have mostly worked from specifications |
| Ownership at the boundary | I have stories with decisions, measured outcomes, and permanent fixes | I have stories, but outcomes are unmeasured | My stories are about the team, not my decisions |
| Defensive engineering depth | Timeouts, validation, and tests are my default; I can demo failure boundaries | I harden when reminded; tests exist but are thin | I mostly write happy paths |
| Deployment realism | I ask who operates it and what leaves the boundary before designing | I ask some constraint questions | I design for the resume, not the operator |
| Composure under pressure | I have been challenged live and stayed structured | I stay polite but tighten up | I avoid or dread adversarial moments |
| Honest uncertainty | I label estimates and unknowns before being asked | I admit unknowns when pressed | I fill gaps with confident-sounding invention |

Interpretation: rows scoring 3 need maintenance, not new work - one rehearsal each. Rows scoring 2 need one deliberate project or exercise each, and the [learning paths](../learning-paths/README.md) route by background for exactly this purpose. Rows scoring 1 need weeks, not hours, which is better to learn from a worksheet than from a rejection.

## Reading your own loop

Between rounds and after decisions, signals reach candidates in diluted form, and reading them well is part of selection:

- Round-to-round changes - when a later interviewer probes an area an earlier round covered, the committee is usually verifying a weak signal rather than testing a new one. Treat repeated probes on the same axis as the loop telling you where the doubt is, and answer with the most concrete evidence you have.
- Timing - a decision that arrives much faster than the recruiter's stated timeline usually means a strong positive or a floor failure; slow decisions usually mean genuine committee disagreement, which is not a verdict on you.
- Feedback you are given - specific feedback ("we wanted more depth on rollout planning") is reliable and rare; generic feedback ("we went with someone more senior") is usually a policy statement, not a diagnosis. Record both with dates, and only act on the specific kind.
- After a rejection - run the self-assessment again and compare against the round where you felt least prepared. If they align, the loop probably measured what it said it measured; if they do not, the more likely explanation is a floor you could not see from inside the round, and a written rejection analysis beats a retelling of the loop from memory.

## Signal antipatterns

Signals can be performed, and interviewers pattern-match the performances. The antipatterns below are the common forgeries of the six signals, each with the tell that exposes it:

- The humblebrag story - ownership performed through stories whose weakness is secretly a strength ("my only flaw is caring too much"). Tell: the failure has no cost; real ownership stories include a number that hurt.
- Quantified vanity - metrics that measure the teller rather than the customer ("closed 47 tickets"). Tell: no denominator, no window, and no consequence to any operator; follow-ups about the measurement basis go nowhere.
- Composure theater - calm voice, no structure; the candidate lowers their volume under pressure but stops asking questions. Tell: the response to interruption is politeness rather than a sharper decomposition.
- Over-hedging - honest uncertainty performed as universal uncertainty, where every answer is qualified into non-commitment. Tell: the candidate never states a position they would defend; the signal requires estimates that are labeled, not absent.
- The vocabulary mirror - deployment realism performed by echoing the interviewer's own terminology back at increased volume. Tell: constraint questions are never asked first; the architecture appears before the boundary.

The pattern under all five: the form of the signal without its cost. Real signals are expensive to fake for thirty minutes because they are habits, and the antipatterns are what habits look like when they are costumes.

## Related documents

- [Interview process](01-interview-process.md) - the stage-by-stage loop and its three-axis decision model
- [Customer scenarios](04-customer-scenarios.md) - where composure and discovery signals are scored live
- [Behavioral rounds](05-behavioral.md) - ownership and agency signal practice with story structures
- [Take-homes](06-take-homes.md) - a published band rubric showing how committees convert signals to outcomes
- [Project selection masterclass](../portfolio/04-project-selection-masterclass.md) - the portfolio-side rubric with the same band logic

## Further reading

- [Nehal Vyas interview guide](https://fde.hinehal.com/blogs/fde-interview-questions) - practitioner account of loop structure and rejection archetypes
- [Sundeep Teki interview guide](https://www.sundeepteki.org/advice/the-definitive-guide-to-forward-deployed-engineer-interviews-in-2026) - frontier-lab loop descriptions that informed this taxonomy
