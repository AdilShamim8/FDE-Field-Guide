# Interview chapter: build versus buy

Practice material for the build-versus-buy round, which the gap register (H1)
verified as untaught: the trade-off lived only in
[trade-offs and decision records](../system-design/03-trade-offs-and-decision-records.md),
never as an interview competency with rubrics and retests.

## What the round actually tests

Not whether you know the acronyms. The interviewer wants to see a decision
process that survives their pushback: constraints elicited first, options
framed honestly (including do-nothing), costs and risks named with sources,
and a recommendation with a revisit trigger. The failure mode is picking a
side in the first minute and defending it with vibes.

## The frame that scores well

1. Open with the decision question and its constraints: who owns operations
   after delivery, what the budget authority actually is, what the deadline
   is, what compliance requires. Say which of these you are inferring.
2. Force at least three options: build, buy, and do-nothing (or de-scope).
   A round with only two options is a coin flip with narration.
3. Cost each option across the [four cost lines](../customer/07-deployment-economics.md):
   implementation, run, maintenance, and the current-state cost. Use ranges.
4. Name the option-specific risks: build has schedule risk and key-person
   risk; buy has integration impedance, vendor lock, and roadmap
   misalignment; do-nothing has the compounding cost you already measured.
5. Recommend with the revisit trigger: "buy now, revisit at 10x volume" or
   "build the module seam now, buy the tool around it" - and say who owns
   the trigger.

## Worked prompts

- Prompt 1: Your customer runs a 40-person support floor and wants a ticket
  summarizer. A vendor sells one at 12 per seat per month; your two-week
  prototype would cover 70 percent of cases. Walk me through the decision.
  Strong answers: elicit volume and value per summary first, compute the
  buy cost at full adoption, weigh the 30-percent gap and the eval burden,
  and land on a staged pilot with a measured comparison window.
- Prompt 2: The team wants to build an internal model gateway because the
  managed one costs 4,000 a month. Build is six engineer-weeks. What do you
  ask before recommending? Strong answers: what the six weeks exclude
  (operations, security review, token-custody hardening), who runs it at
  03:00, and whether 4,000 a month is actually material to the budget it
  comes from.

## Common mistakes

- Answering with a general principle ("build for core, buy for commodity")
  without applying it to the prompt's numbers. The principle is the opening;
  the arithmetic is the answer.
- Forgetting maintenance ownership: a buy the customer cannot operate
  becomes a build you own forever.
- Treating do-nothing as a strawman. Its measured current-state cost is the
  denominator of the whole decision; dismissing it loses the baseline.

## Rubric (each 0-2)

- Constraint elicitation: named, dated, distinguished known from inferred.
- Option framing: at least three, honestly costed, do-nothing included.
- Risk specificity: named per option, with owners, not generic.
- Recommendation: decided, with a revisit trigger and its owner.
- Pushback response: recompute, do not re-assert.

Retest independently: have someone who has not read this chapter play
interviewer with prompt 2 and score you cold; below 7 of 10 means repeat the
drill, not the reading.
