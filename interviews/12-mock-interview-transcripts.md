# Mock interview transcripts

Evidence status, reviewed 2026-11-29: every transcript below is authored practice material. The dialogue is invented, the interviewers are not real people, and no company ran these exchanges. They exist to show the shape of a strong answer, the moment a weak answer loses the round, and how interviewers convert what they hear into evidence. Use your own events and measurements in real interviews.

This file is for candidates who have read the round guides and need to hear what the behaviors sound like. You get five transcripts spanning a full loop - recruiter screen, coding screen, customer scenario, behavioral deep-dive, and the interviewer debrief that follows - each annotated with what the exchange demonstrates and where candidates lose it. Read each round's guide first ([screens](09-recruiter-and-hiring-manager-screens.md), [coding](02-coding-and-technical.md), [scenarios](04-customer-scenarios.md), [behavioral](05-behavioral.md)); the transcripts practice those chapters, they do not replace them.

## How to read the transcripts

Dialogue lines are marked Interviewer and Candidate. Annotations appear between exchanges as plain sentences. Each transcript ends with a short list of what the exchange demonstrates, phrased as signals so they map onto [selection signals](10-selection-signals-and-rubrics.md).

The strongest way to use these is adversarial: read only the interviewer lines, answer aloud, record yourself, then compare. Reading the model answers first converts practice into recognition, and recognition does not survive a real round.

## Transcript 1: the recruiter screen

Situation: a thirty-minute call with an internal recruiter for a mid-size enterprise AI company. The candidate is a backend engineer with four years of experience and one customer-adjacent project. What to watch: the ninety-second summary, the travel answer, and the compensation deferral.

- Interviewer: "Thanks for making time. To start, walk me through your background."

- Candidate: "I am a backend engineer, four years, mostly Python services in payments. The last two years I owned the integration between our reconciliation service and two bank partners - I wrote the ingestion adapters, sat on the incident channel when their exports broke, and rebuilt the retry layer after one partner started rate limiting us silently. That work is why this role is interesting: the problems I liked most were on the boundary, not in the core service."

The summary runs about forty seconds, names a real constraint (silent rate limiting, broken exports), and ends by connecting to the role. It invites a follow-up about the incident, which the candidate can answer with evidence.

- Interviewer: "What do you know about the forward deployed engineer role? It involves travel."

- Candidate: "From the posting and what I have read: engineers embedded with enterprise customers, scoping the problem, building on the platform inside the customer's constraints, and staying through handover. On travel - the posting says up to thirty percent. I have done quarterly week-long onsites to the bank partners for two years and that rhythm works for me. What does the actual pattern look like for this team - is it discovery weeks, or a standing onsite presence?"

The candidate states a real prior pattern rather than enthusiasm, and asks a calibration question back. The recruiter's answer becomes a fact the candidate can check at offer stage.

- Interviewer: "And compensation - what are you looking for?"

- Candidate: "I would rather understand the level and the on-call structure first. I am flexible for the right level, and based on what I have seen for this market and my experience, a range in the low-to-mid two-hundreds for base is where I would expect to land. Is that inside the band for this role?"

The deferral comes with a reason, and the range, when given, is attached to research rather than to need. Note the candidate asked whether the range fits the band - a question that keeps the conversation collaborative rather than a negotiation.

What this transcript demonstrates: a compressed summary with a boundary constraint inside it, role realism stated through prior behavior, travel answered as a sustainable pattern with a question, and compensation deferred once then answered with a sourced range. Where candidates lose this round: a five-minute chronology of every job, travel enthusiasm that collapses under one follow-up, and refusing to name any range even after the level is described.

## Transcript 2: the coding screen

Situation: a sixty-minute shared-editor round. The prompt: a customer exports a ticket CSV with mixed encodings and missing IDs; produce repaired records and a defect report. The file has one thousand rows, and the interviewer says the real exports have one million. What to watch: the first five minutes, the defect ledger, and the closing narration of production debt.

- Interviewer: "Here is the export. Take the data in, clean it, and give me back the good records plus a report of what was wrong. Any questions before you start?"

- Candidate: "Three quick ones. Do duplicate rows mean the same ticket exported twice, or two tickets with the same number? What should happen to rows with a missing ID - repair, or park them? And is the report for engineers or for the customer's ops lead, since that changes how I classify defects?"

- Interviewer: "Same ticket exported twice, most likely. Missing IDs - your call, tell me what you did. The report goes to their ops lead."

- Candidate: "Then I will deduplicate on the full row, park missing-ID rows in a separate ledger rather than inventing IDs, and keep defect categories coarse enough for an ops lead to action - encoding, duplicate, missing key, bad currency, bad timestamp. Five categories, no more. Starting with a sample of the raw bytes before I write anything."

The candidate asked three questions that change the implementation, committed to answers, and started by inspecting data rather than typing. The category cap is a real decision an interviewer can score: unbounded defect taxonomies are a common over-engineering failure.

Twenty minutes in, the candidate has a working happy path on one hundred rows and narrates while extending it: "Now the encodings - I am checking for a BOM first, then falling back through cp1252 and latin-1, and I will record which encoding each repair used in the ledger so the report can show whether one file is uniformly broken or mixed." The narration is continuous but not performative; each sentence states a trade-off or a constraint.

At minute fifty, tests run green on the sample, and the candidate closes: "What I would not ship this as is a one-shot script. In production the ledger should be appended per batch and alertable, the parse should stream rather than load the file, since a million rows will not fit comfortably in memory, and dedupe keys should come from the customer's system of record rather than the full row, since two different tickets can share a body. Those are the three things I would build next, in that order."

What this transcript demonstrates: constraint questions before code, an auditable defect ledger with bounded categories, tests executed live, and a closing production-debt narration with priorities. The minute counts follow the [vibe-coding timebox](02-coding-and-technical.md). Where candidates lose this round: typing immediately, dropping malformed rows silently, and ending without running anything - each of those maps to a floor signal in [selection signals](10-selection-signals-and-rubrics.md).

## Related documents

- [Recruiter and hiring manager screens](09-recruiter-and-hiring-manager-screens.md) - the filters this transcript practices
- [Selection signals and scorecards](10-selection-signals-and-rubrics.md) - the signal taxonomy the annotations reference
- [The interview process](01-interview-process.md) - where each transcript sits in the loop
- [Behavioral rounds](05-behavioral.md) - the story structures transcripts 1 and 4 use

## Further reading

- [Nehal Vyas interview guide](https://fde.hinehal.com/blogs/fde-interview-questions) - practitioner question patterns the transcripts adapt
