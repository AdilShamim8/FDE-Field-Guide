# Lesson 07 - The FDE flywheel

This lesson is for people who heard the word flywheel in an FDE talk and want the concrete loop it names. You get the four-step loop and why each turn makes the next deployment cheaper.

## The plain version

The flywheel: deploy with a customer, learn what actually breaks, harden the product or the integration pattern, redeploy faster. Kevin Bai - a founding FDE at Anthropic, ex-Palantir and ex-Rippling - describes the operational loop as audit, evaluate, deploy: understand the customer's current process, instrument ground truth, ship the smallest working version, then iterate. OpenAI's October 2026 essay states the same loop at company scale: make success repeatable so the second deployment costs less than the first. The pattern generalizes: an FDE team that cannot reuse anything deploys one-offs forever; a team that learns in loops compounds.

## In your work

In interviews and on the job, name the loop explicitly. Ask where learnings from finished deployments land - product, an internal library, or nowhere. The answer measures how much a company's FDE function compounds versus just staffs.
