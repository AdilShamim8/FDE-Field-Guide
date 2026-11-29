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

## Transcript 3: the customer scenario round

Situation: a forty-five-minute role-play. The interviewer plays a customer product director. Context: an English-language ticket extraction pipeline is ten days from steering-committee sign-off, and the director wants a French-language lane added because the Montreal support team just came under the same contract. What to watch: validation before trade-off, the hidden iceberg unpacked without condescension, and the dated close.

- Interviewer (as director): "Great news, the extraction quality is solid. Small ask before the sign-off - the Montreal team is now ours, their tickets are in French, can we just route them through the same pipeline next week? It is the same model, it speaks French, right?"

- Candidate: "Partly, and that is worth unpacking, because the cheap part is the model and the expensive part is everything around it. Before I answer - are the Montreal tickets in French only, or mixed French and English from the same agents? And is the sign-off on the tenth covering Montreal volume, or English only?"

- Interviewer: "Mixed, from what I have seen. And the sign-off is English-only - Montreal is my initiative, there is appetite for it."

- Candidate: "Then here is the honest shape of it. The model will handle French text, yes. What it will not handle for free is our guarantee: the extraction schema, the priority rules, and the escalation terms in our validation set are English-only, so a French ticket that misses a priority classification would fail silently rather than loudly. That is the actual risk of just routing it - not that the model crashes, but that it quietly returns worse results and we discover it from a Montreal escalation in three weeks."

The candidate validated the business driver (Montreal is the director's initiative), then converted a technical risk into an observable failure mode. No lecture, no refusal yet.

- Candidate: "What I would do instead: keep the tenth's sign-off exactly as scoped - English lane, no change. In parallel this week I build a French lane behind a flag with a separate validation set of maybe two hundred Montreal tickets we label with the team lead, a translation-aware defect ledger, and a routing rule that sends anything the French lane cannot confidently parse to human review instead of the model's best guess. That gives you a real French capability to show the steering committee as a roadmap item with a date, not a silent regression in a signed-off system. Can I get an introduction to the Montreal team lead this week to start the labeling?"

The close asks for a concrete introduction with a date, which is the strongest ending available in this round. The structure follows the four-phase pattern in [customer scenarios](04-customer-scenarios.md).

What this transcript demonstrates: validation before trade-off, the hidden iceberg (evaluation coverage, not model capability) unpacked in the customer's terms, scope protection framed as delivery protection, and a dated next step. Where candidates lose this round: saying yes to the ask because the model "speaks French", or refusing on scope-creep grounds without engaging the business driver.

## Transcript 4: the behavioral deep-dive

Situation: a fifty-minute round with a deployment lead. The candidate offers an incident story. What to watch: the follow-up probes doing the real scoring, the I/we calibration, and the prevention beat.

- Interviewer: "You mentioned an overnight batch failure at the bank partner. Take me through it."

- Candidate: "Their export format changed on a Thursday - they added a column and switched decimal commas in some rows. Our validator rejected the whole batch, reconciliation blocked Friday morning. I joined the bridge at six, reproduced the failure locally with their sample file in about twenty minutes, shipped a lenient-parse fix behind a flag by seven-thirty, and the batch completed before their market open. We estimated about six figures of delayed settlements avoided."

- Interviewer: "You said 'we estimated'. Who estimated, and how?"

- Candidate: "I did, with their ops lead - it was days-of-delay times their average daily settlement volume from their own dashboard, so it is an estimate with a stated basis, not a measured figure. I would call it an order-of-magnitude number, not a precise one."

The follow-up is the scoring moment. Interviewers probe numbers precisely because invented precision is a floor signal for [honest uncertainty](10-selection-signals-and-rubrics.md); this answer survives it.

- Interviewer: "The validator rejected the batch - whose code was that?"

- Candidate: "Mine. I wrote the strict validator six months earlier, and the strictness was the right call for silent-corruption risk, but I had no contract test against their historical format changes, so a format change surfaced as a production failure instead of a lab failure. That is on me, and it is what I changed after."

- Interviewer: "What did you change?"

- Candidate: "Two things. A schema-contract test that runs their last thirty days of real exports nightly - I pull it from their SFTP drop, so when their format drifts, the test breaks in CI hours after their change, not at two in the morning. And the validator now emits a one-row defect sample to the alert instead of a bare rejection, so whoever is on the bridge starts with evidence. The team owns the test now; I wrote the first version and the runbook."

The story ends with a permanent change and an accurate ownership split: the fix and the contract test are "I", the ongoing ownership is "the team". The five-beat structure (situation, tension, personal actions, measured result, prevention) is the [STAR+P](05-behavioral.md) shape.

What this transcript demonstrates: measured claims with a stated basis, personal ownership of the failure without self-flagellation, a prevention beat that changes the system rather than the person, and precise I/we attribution. Where candidates lose this round: numbers that grow under follow-up, blame routed to the partner's format change, and stories that end at the fix with nothing permanent after it.

## Transcript 5: the debrief

Situation: the two interviewers and the hiring manager meet the same afternoon. The candidate is the one from transcripts 1 through 4. What to watch: evidence read before opinions, a score discrepancy investigated instead of averaged, and the floor check deciding the outcome.

- Interviewer A (coding): "Strong hire from me. Evidence: three constraint questions before typing, defect ledger with bounded categories, tests ran, and the closing production-debt narration named streaming and alertable ledgers with priorities. The one gap - the dedupe key was full-row, which I noted, and they self-corrected it in the closing narration unprompted."

- Interviewer B (scenario): "Hire, not strong. The Montreal round was solid - validated the driver, unpacked the evaluation-coverage iceberg, dated close. But when the director pushed a second time on the date - 'can you at least pilot it live on the tenth' - they conceded a same-day pilot on ten tickets. It recovered well, but that first instinct under repeat pressure was a small yes where the architecture said no. I wrote it as evidence: 'conceded a live pilot under repeated date pressure before scoping the eval set.'"

- Hiring manager: "Is that a floor failure on composure or scope discipline, or a strong candidate under pressure with one recoverable slip? Talk me through the floor question."

- Interviewer A: "The recovery is what keeps it off the floor for me - they bounded the pilot to ten tickets and a labeled set within two minutes of conceding. A floor failure is the candidate who stays conceded."

- Interviewer B: "Agreed on the floor. It keeps them at hire on my card; the slip is real evidence, so I do not want it averaged away either."

- Hiring manager: "Behavioral?"

- Interviewer A: "Strong hire. The six-figures claim survived the follow-up with a stated basis, ownership was clean, prevention beat was concrete and is now team-owned. That is the honest-uncertainty signal and the ownership signal in one story."

- Hiring manager: "Then the decision rule: floors - technical depth passes clearly, deployment realism passes on the design narration and the debt priorities, communication and composure pass with the noted slip. No floor failures, one strong-hire axis, one hire axis. Outcome: hire, with the concession written into the feedback so the onboarding lead can coach scope-holding under repeat pressure in the first quarter. Anyone want to argue strong hire overall?"

- Interviewer B: "Not with my own evidence on the table. Hire."

What this transcript demonstrates: evidence read before opinions, a discrepancy discussed as a measurement question rather than a personality contest, the floor check doing the actual work, and specific feedback recorded against a development plan. This is the mechanism every other transcript feeds; candidates who understand it stop trying to win rounds and start producing evidence. The debrief structure follows the protocol in [designing FDE loops](11-designing-fde-interview-loops.md).

## Transcript 6: the take-home review call

Situation: a forty-five-minute call reviewing a submitted take-home. The interviewer knows the code; the candidate does not know which two defects were planted. What to watch: how the candidate reacts to their own code being read back to them.

- Interviewer: "I want to walk through your webhook handler. You deduplicate on the payload hash - why the hash and not the event id?"

- Candidate: "The event id is the provider's identity for the event, but their retry semantics resend the same event with a new id occasionally - I saw that in their status page incident history while writing this. So I keyed on content: same payload, same intended effect. The trade-off is that two legitimately different events with identical payloads collapse into one, and in their schema that cannot happen because the timestamp is inside the payload."

The answer shows the decision was made against evidence, not preference, and states its own failure boundary unprompted. Interviewers probe exactly here.

- Interviewer: "Your retry loop sleeps a fixed 500 milliseconds. Defend or fix."

- Candidate: "Fix. Fixed sleep under a rate limit is a thundering-herd generator at exactly the moment the provider is most fragile. Full jitter, exponential base, and a total budget so the caller knows when to stop - and I should have written the test that asserts the budget. That's the gap I would close first."

The candidate was wrong in the submission and right in the review, which is a stronger signal than being right both times: the defense-instinct is absent, the trade-off language is immediate, and the fix arrives with its missing test named. A take-home review is scored as a pairing session, not a defense.

What this transcript demonstrates: decisions defended with sources, own defects conceded instantly with the fix and its missing verification named, and no ritual disagreement. Where candidates lose this round: defending every choice as optimal, or conceding without understanding - both read as unreliable under pressure.

## Running the transcripts with a peer

The transcripts convert from reading to rehearsal with one peer and three rules:

- The peer reads only the interviewer lines and holds the persona for the whole exchange - breaking character to debate mid-drill destroys the measurement, so debriefs happen only after the round ends.
- The peer scores evidence, not impressions, using the [mock loop scorecard template](templates/mock-loop-scorecard-template.md); adjectives are banned, quotes are required.
- The debrief runs in one direction - the candidate hears the two weakest exchanges quoted verbatim, plus the one fix, and then the round is over; replaying the whole recording in the room is how peers stop volunteering.

A peer who will play hostile personas for twenty minutes is worth more than a question list; the [behavioral chapter's](05-behavioral.md) reverse-interviewing questions are how candidates find them in the first place.

## Related documents

- [Recruiter and hiring manager screens](09-recruiter-and-hiring-manager-screens.md) - the filters this transcript practices
- [Selection signals and scorecards](10-selection-signals-and-rubrics.md) - the signal taxonomy the annotations reference
- [The interview process](01-interview-process.md) - where each transcript sits in the loop
- [Behavioral rounds](05-behavioral.md) - the story structures transcripts 1 and 4 use

## Further reading

- [Nehal Vyas interview guide](https://fde.hinehal.com/blogs/fde-interview-questions) - practitioner question patterns the transcripts adapt
