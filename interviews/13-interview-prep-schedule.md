# Interview preparation schedule

Evidence status, reviewed 2026-11-29: this schedule is our recommendation, built from the round guides in this collection. It is not a measured program with outcome data, and four weeks assumes you can already code and have at least one customer-adjacent story; use the [background routes](../learning-paths/README.md) instead if that is not true.

This file is for candidates with a loop scheduled or imminent. You get a four-week day-by-day schedule that covers every round, a final-72-hours protocol, and a day-of playbook. The schedule front-loads diagnosis: preparation hours go to your weakest axis, not your favorite one, because selection runs on floors rather than averages. See [selection signals](10-selection-signals-and-rubrics.md) for why.

## Before the schedule: diagnose first

Spend the first evening scoring yourself on the six-signal self-assessment in [selection signals](10-selection-signals-and-rubrics.md) and reading the [interview process](01-interview-process.md) overview. Write down your weakest signal and your strongest. The schedule below assumes the common profile - adequate engineering, weak scenario and story work - so swap emphasis wherever your diagnosis differs:

- If defensive engineering depth is the weak row, add one timed exercise from [runnable exercises](code/) to every weekday of weeks one and two, and move the mock loop earlier.
- If composure is the weak row, double the scenario rehearsal in week three and recruit a peer who will actually play hostile personas from [customer scenarios](04-customer-scenarios.md).
- If ownership stories are the weak row, the story inventory work in week one is your critical path; nothing else compensates for it.

Also confirm logistics with your recruiter in week one: which rounds, in what order, what format each is, and whether a take-home is involved. The [screen guide](09-recruiter-and-hiring-manager-screens.md) has the questions to ask. A schedule built on guesses about the loop is half a schedule.

## Week 1: inventory and technical foundations

- Day 1 - score the self-assessment; read [the interview process](01-interview-process.md) and [selection signals](10-selection-signals-and-rubrics.md); confirm the loop structure with your recruiter.
- Day 2 - draft a written story inventory: eight stories from your own work, each sketched as situation, tension, your decisions, measured result, prevention. Do not polish; inventory comes first. The structure is [STAR+P](05-behavioral.md).
- Day 3 - run one timed exercise from [coding rounds](code/): sixty minutes, narrating aloud. Record yourself. Note where narration stopped.
- Day 4 - second timed exercise, different problem family (parsing, then retry or rate limiting). Review both recordings for silent trade-offs - decisions you made without saying them.
- Day 5 - pick the three weakest stories from the inventory and pressure-test each with a follow-up chain: what did you personally decide, how was that number measured, what happened after handover. Rewrite each story where the chain breaks.
- Weekend - read [customer scenarios](04-customer-scenarios.md) end to end once, without rehearsing. Familiarity first, rehearsal later.

## Week 2: technical depth and system design

- Day 8 - third timed exercise; add a written constraint list before coding and a closing production-debt narration. Compare against the [coding rubric](02-coding-and-technical.md).
- Day 9 - system design rehearsal one: run one prompt from [system design](03-system-design.md) alone, on paper, in forty-five minutes, speaking the ten constraint probes aloud.
- Day 10 - design rehearsal two with a peer acting as interviewer; their only job is to interrupt with "who operates this" and "what happens when it fails at night" whenever you skip those.
- Day 11 - capacity arithmetic drill: vector memory, token throughput, and queue sizing from the worked examples in [system design](03-system-design.md), done on paper until reproducible without notes.
- Day 12 - take-home triage if your loop has one: read [take-homes](06-take-homes.md), pick the brief closest to your loop, and write the one-page plan you would submit before writing any code.
- Day 13 - story inventory second pass: cut to six stories, add one number with a stated measurement basis to each, and rehearse two of them aloud against a timer.
- Weekend - full mock coding round under loop conditions: camera on, shared editor, sixty minutes, recording kept.

## Week 3: scenarios, stories, and the first full mock

- Day 15 - scenario rehearsal one: run one scenario from [customer scenarios](04-customer-scenarios.md) with a peer playing the persona and keeping the hidden goals secret until the debrief.
- Day 16 - scenario rehearsal two, different scenario; this time record it and audit for defensive speech patterns - interruptions, filler, explaining before acknowledging.
- Day 17 - behavioral mock: a peer drills one story for twenty minutes with follow-up chains from [behavioral rounds](05-behavioral.md). Two stories per session is enough; depth beats coverage.
- Day 18 - question bank sweep: read [the question bank](07-question-bank.md) in full; for any question you cannot start an answer to in ten seconds, write a one-line skeleton, not a script.
- Day 19 - first full mock loop: screen, coding, scenario, behavioral, back to back, ninety seconds between rounds. This is the single most valuable day in the schedule; do not skip it.
- Weekend - recover deliberately, then review the mock recording and update the self-assessment scores. Adjust week four accordingly.

## Week 4: polish and logistics

- Day 22 - fix the weakest moment from the mock loop with a targeted rehearsal of exactly that exchange, not a general rerun.
- Day 23 - company research block: reread the posting, team pages, and product docs, and write your question list per round.
- Day 24 - compensation research from [dated sources](../job-market/02-compensation.md); write your range and its basis on one card you can state in one sentence.
- Day 25 - story inventory final pass: six stories, each surviving the follow-up chain, each with the prevention beat intact. Stop adding stories after this day.
- Day 26 - logistics: confirm times, links, equipment, and the take-home submission mechanics if any; test the camera, microphone, and editor you will actually use.
- Weekend - rest. Preparation after this point has negative returns; confidence maintenance, not cramming, is the job.

## The final 72 hours

- Two days out - reread your own materials, not new ones: the self-assessment, your question lists, the story inventory skeletons. New material this late mostly adds anxiety.
- One day out - one light timed exercise at half intensity to keep the narration habit warm; then stop. Prepare the physical or remote setup: water, notebook and pen, backup link, phone number of the recruiter for connection failures.
- The evening before - lay out the day-of schedule with times, run the [day-of checklist](#the-day-of-playbook), and sleep at a normal hour. Sleep is a performance input, not a reward.

## The day-of playbook

- Ninety minutes before - eat something ordinary, walk for ten minutes, and read your one-page summaries. Do not open the question bank.
- Thirty minutes before - set up the room or the call: camera at eye level, door closed, notifications off, water in reach, notebook open to a page titled with the round's name and its signals, copied from [selection signals](10-selection-signals-and-rubrics.md).
- During each round - treat every question as an evidence opportunity rather than a test: narrate constraints, label estimates, ask the clarifying question. When a round goes badly, write one line about it and move to the next; rounds are scored independently, and carrying a bad round into the next one is the only unforced error the schedule cannot prevent.
- Between rounds - five quiet minutes, water, and one page of notes on what the last round actually probed; committee verification probes often repeat across rounds, and a repeated probe tells you what to make concrete in the next one.
- After the loop - write the same-day debrief before dinner: which rounds happened, what each probed, what you said you would send as follow-up material, and the questions you asked. Memory of an interview decays within hours.

## The one-week compression

When the loop lands inside a week - a cancellation slot, an accelerated process - the four-week schedule compresses by cutting coverage, not depth on the weakest axis. The triage:

- Day one - self-assessment, story inventory pass one (all eight slots, one line each), and the recruiter call for loop structure. The story inventory is never cut; it carries more rounds than any other artifact.
- Day two - two timed coding drills and one scenario rehearsal, recorded; the recording review replaces a second rehearsal.
- Day three - story inventory pass two: cut to six, add the measurement basis to each, pressure-test three aloud. One design rehearsal on paper, spoken.
- Day four - the questions list per round, compensation research on one card, and logistics confirmation; evening off, deliberately.
- Day five - the loop. The [day-of playbook](#the-day-of-playbook) applies unchanged.

What gets cut in the compression: the second mock loop, additional question-bank coverage, and any new material after day three. What never gets cut: the story inventory, one scenario rehearsal, and sleep. A compressed candidate with six solid stories and one rehearsed scenario outperforms a candidate who skimmed everything, because loops drill rather than sample.

## Related documents

- [The interview process](01-interview-process.md) - the loop the schedule rehearses
- [Selection signals and scorecards](10-selection-signals-and-rubrics.md) - the self-assessment that sets your emphasis
- [Coding and technical rounds](02-coding-and-technical.md) - the exercise formats for weeks one and two
- [Behavioral rounds](05-behavioral.md) - the story structure week one inventories
- [90-day roadmap](../learning-paths/90-day-fde-roadmap.md) - the longer arc this schedule compresses when a loop is imminent

## Further reading

- [Sundeep Teki interview guide](https://www.sundeepteki.org/advice/the-definitive-guide-to-forward-deployed-engineer-interviews-in-2026) - practitioner preparation sequencing that informed this schedule
