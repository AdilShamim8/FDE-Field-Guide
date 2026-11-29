# Recruiter and hiring manager screens

Evidence status, reviewed 2026-11-29: questions, filters, and response shapes below are authored preparation material informed by published practitioner guides. They are not company screening policies or transcripts of real calls. Confirm the actual loop, travel expectations, and compensation bands with your recruiter before quoting anything from this file.

This file is for candidates scheduling the first conversations of a Forward Deployed Engineer loop. You get the filters screens actually apply, practice questions with response shapes for the recruiter and hiring manager calls, guidance for the compensation and travel questions that end otherwise strong candidacies, and a preparation checklist. The screen is a cheap gate before an expensive loop, so the failure mode here is mismatch, not difficulty.

## What the screens decide

Screens remove mismatches cheaply. A full loop costs a company many interviewer hours across coding, design, and customer-scenario rounds; a screen costs thirty minutes. The screener is therefore looking for reasons to stop, not reasons to hire. Three filters recur across published practitioner accounts of FDE hiring (pattern, not law):

- Role realism - whether you understand that the job is customer-embedded delivery with travel, ambiguity, and on-call consequences, not a backend role with occasional demos. Candidates who describe the job as "building AI products" or "working with cutting-edge models" without mentioning customers signal a mismatch.
- Logistics alignment - travel appetite, compensation range, notice period, and competing processes. Any one of these being far off the role's reality ends the process politely and quickly.
- Motivation credibility - whether your reason for the role survives one follow-up question. Recruiters and hiring managers probe this because FDE attrition is expensive: an FDE who leaves after six months can leave a customer engagement stranded.

Treat the screen as a two-way filter. You are also collecting information: real travel percentage, team structure, who carries the pager after handover, and how the loop is structured. The questions you ask in a screen are a weak early signal of the same field judgment the later rounds test.

## Recruiter screen questions

Recruiter screens are short, scripted, and logistics-heavy. Answer in your own words; the response shapes below describe structure, not scripts. Each entry lists the question, the filter behind it, and a response shape that passes the filter.

- "Walk me through your background." - filter: can you summarize customer-facing delivery in ninety seconds. Response shape: one sentence on what you build, two or three sentences on the customer boundary of your most relevant work (who used it, what constraint it operated under, what happened after handover), one sentence on why that leads you to this role. Practicing this answer out loud until it fits in ninety seconds is the single highest-leverage screen preparation.
- "Why do you want to be a Forward Deployed Engineer?" - filter: motivation credibility. Response shape: a specific observation from your own work about why deployment is where the hard problems are, plus what you want to learn at the customer boundary. Avoid "passion for AI" framings; they do not differentiate you and they invite a follow-up you cannot answer concretely. See the motivation playbook in [behavioral rounds](05-behavioral.md) for the full structure.
- "This role involves travel to customer sites. What is your expectation?" - filter: role realism. Response shape: state the range you can actually sustain, for example "up to thirty percent works for me; I have done quarterly week-long onsites for the last two years", and one question back about the actual pattern for this team. Inventing enthusiasm for seventy percent travel you cannot sustain sets up a failure months later that costs both sides far more than a declined offer.
- "What are your compensation expectations?" - filter: budget alignment. Response shape: defer the number once, then engage honestly; see the compensation section below.
- "What is your timeline? Are you interviewing elsewhere?" - filter: process logistics. Response shape: honest notice period and an honest summary of other processes, without using other offers as leverage this early. Recruiters update loops for strong candidates with short timelines; they end loops for candidates who misrepresent timelines and get caught in a reference or background stage.

A note on format: recruiter screens are often the place where an accent, video quality, or connection matters least and preparation matters most. The person on the other end talks to hundreds of candidates a month; crisp, honest, structured answers are rare and stand out.

## Compensation, travel, and timeline questions

Compensation questions end more screens than they should, usually through one of three mistakes: anchoring yourself low, refusing to engage at all, or inventing a number you cannot defend. We recommend a two-step approach. First, research the band before the call from dated sources such as the [compensation chapter](../job-market/02-compensation.md) and the employer's own published ranges where they exist; its figures carry sources and dates and change over time. Second, when asked early, defer once with a reason, then answer with a range on the next ask: "I would rather understand the level first - for the right level I am flexible, and based on my research for this market a range of X to Y is where I would expect to land."

Travel questions deserve the same honesty. Published postings in the repository's market sample list travel requirements explicitly, and practitioner guides consistently describe onsite discovery weeks as core to the role rather than exceptional. State what you can sustain, ask what the actual pattern is, and write the answer down; the gap between "up to 25% travel" in a posting and "every other week in a hotel" in reality is a question worth resolving before an offer, not after.

One more screen habit worth practicing: never answer a compensation or travel question with a bare number or a bare yes. Pair every number with a source ("based on my research of this market") and every travel commitment with a boundary ("up to two weeks a month works; more than that I would want to discuss the engagement pattern"). Boundaries stated early read as field judgment; boundaries discovered late read as bait-and-switch on both sides.

## The hiring manager screen

The hiring manager screen sits between the recruiter call and the technical loop, and it weights differently: less logistics, more role judgment. The person on the call will likely be your future lead or the deployment lead for the region, and they are listening for whether you can be sent into a customer room alone. Expect three things (pattern, not law):

- A walkthrough request - "tell me about an engagement you owned end to end." Choose one with a real constraint: an air-gapped network, a hostile stakeholder, a legacy integration, a rollback. Narrate it as situation, decision points you personally made, measured outcome, and what you changed so the failure class could not recur. The full story structure is [STAR+P in behavioral rounds](05-behavioral.md); the screen version is the same skeleton compressed to three minutes.
- A scenario probe - a short "what would you do if" question, for example "the customer sponsor is pressing to go live and security review has not started." The screen version does not need a perfect answer; it needs the shape of one: acknowledge the business driver, hold the boundary, propose a phased path. The full scenario practice lives in [customer scenarios](04-customer-scenarios.md).
- Your questions - the manager is evaluating whether your questions show field sense. Asking "what does the handover to customer ops look like on your last engagement" or "what happened on your most recent failed pilot" signals that you understand the job. Asking only about promotion ladders and tech stack signals that you do not.

A hiring manager screen is also your best early due-diligence window. You are talking to the person accountable for the engagements you would join. Ask about the pod structure, how engagements are staffed, what percentage of the team's week is customer-facing, and what the last engineer to hold this seat spent their first ninety days doing. The answers calibrate every later conversation you have with the company.

## Questions to ask in a screen

Bring three to five questions and let the screener's answers guide follow-ups. Questions that consistently read well, drawn from the guides in this collection:

- "What does the interview loop for this role look like, and which round carries the most weight?" - practical; also tells you what to rehearse.
- "What travel pattern does this team actually run - weekly, monthly, quarterly waves?" - role realism on your side of the table.
- "How are engagements staffed, and would I be solo on a customer site or part of a pod?" - signals you understand engagement structure; see [where FDEs work](../role/04-where-fdes-work.md) for employer archetypes that differ here.
- "After a pilot hands over, who carries the pager, and how does that transition work?" - the handover question; it recurs in every round and reads well in all of them.
- "What distinguishes the engineers who thrive on this team from the ones who struggled?" - invites a concrete answer that is more useful than any policy statement.

Compensation questions belong in the recruiter screen and offer conversations, not the hiring manager screen. Loop-structure and team questions belong everywhere.

## Red flags to avoid, and to watch for

Red flags you can commit in a screen, each of which maps to a real filter:

- Describing the role in purely technical terms with no mention of customers, travel, or operators.
- Inventing travel enthusiasm or a compensation position you cannot defend with a source.
- Speaking about a past customer or employer in blame terms; screens extrapolate this to your next customer.
- Reciting memorized answers; screeners hear hundreds of candidates and pattern-match scripted responses quickly.
- Having no questions at the end; it reads as low information gathering, which is the core FDE skill.

Red flags to watch for on the other side of the table, worth recording while the process is fresh:

- No straight answer on travel percentage or on-call expectations after two direct asks.
- A loop that cannot be described in stages or durations.
- Pressure to give a compensation number before the level or scope is discussed.
- A hiring manager who describes customers primarily as obstacles.

## Preparation checklist

Work through this list the day before a scheduled screen; each item is a rehearsal, not a review:

- [ ] I can deliver a ninety-second background summary that names the customer boundary of my work
- [ ] I can state my motivation for the role from a specific incident in my own experience
- [ ] I know my honest travel ceiling and can state it as a boundary with a question attached
- [ ] I have researched the compensation band from a dated source and can name a defensible range
- [ ] I have one engagement walkthrough compressed to three minutes with a real constraint in it
- [ ] I have three questions that are not answerable from the company website
- [ ] I have written down the answers I receive, with dates, so offer-stage conversations can reference them

## Referrals and warm introductions

A referral rarely changes a loop's scoring, but it changes whether you get one, and how fast - and how you ask for it is itself a screen. The workable sequence:

- Earn the specifics first - the person referring you is spending their credibility, so they need one sentence they can defend: which of your artifacts, which engagement, which measured outcome. Send them that sentence rather than asking them to invent one from your resume.
- Ask the right person - someone who has seen your work, not the most senior person who will reply. A peer-level referral with specifics outperforms a distant one with a title.
- Make the forward easy - the message they forward should be three sentences you wrote, with the link to the posting and one artifact, so the referring person edits rather than authors.
- Close the loop either way - a referral who hears nothing for three weeks will not refer again; one update at the outcome, whatever it is, keeps the channel alive for the requisition that reopens.

Warm introductions to FDEs already in the role follow the same shape and are worth one question when you get one: "what surprised you in your first ninety days?" - both because the answer calibrates you and because it is the kind of question that reads as field sense in a screen.

## Related documents

- [Interview process](01-interview-process.md) - where screens sit in the full loop and what each later round tests
- [Behavioral rounds](05-behavioral.md) - the motivation and ownership story structures the hiring manager screen previews
- [Question bank](07-question-bank.md) - round-by-round practice prompts with signals
- [Compensation evidence](../job-market/02-compensation.md) - dated multi-source pay bands to research before the screen
- [Getting hired](../job-market/03-getting-hired.md) - title search strategy and positioning by background

## Further reading

- [Anthropic FDE job description](https://job-boards.greenhouse.io/anthropic/jobs/5302966008) - published responsibilities and requirements to mirror in your summary
- [Nehal Vyas interview guide](https://fde.hinehal.com/blogs/fde-interview-questions) - practitioner account of what screens and early rounds filter for
