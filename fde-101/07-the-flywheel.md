# Lesson 07 - The FDE flywheel

This lesson is for people who heard the word flywheel in an FDE talk and want the concrete loop it names. You get the four-step loop and why each turn makes the next deployment cheaper.

## The plain version

The flywheel: deploy with a customer, learn what actually breaks, harden the product or the integration pattern, redeploy faster. Kevin Bai - a founding FDE at Anthropic, ex-Palantir and ex-Rippling - describes the operational loop as audit, evaluate, deploy: understand the customer's current process, instrument ground truth, ship the smallest working version, then iterate. OpenAI's October 2026 essay states the same loop at company scale: make success repeatable so the second deployment costs less than the first. The pattern generalizes: an FDE team that cannot reuse anything deploys one-offs forever; a team that learns in loops compounds.

## In your work

In interviews and on the job, name the loop explicitly. Ask where learnings from finished deployments land - product, an internal library, or nowhere. The answer measures how much a company's FDE function compounds versus just staffs.

## Related documents

- [Lesson 06](06-what-fdes-do-all-week.md) - the previous lesson in the course
- [Lesson 08](08-openai-fde-principles.md) - the next lesson in the course
- [FDE 101 home](../fde-101/README.md) - the course index and how the four parts connect
- [Glossary](../GLOSSARY.md) - plain definitions of the terms this lesson uses

## Further reading

- [Forward Deployed Engineering 101 - Kevin Bai](https://www.youtube.com/watch?v=KwhgfwOSToQ) - the FDE flywheel and audit-evaluate-deploy loop, 17 min video, verified via YouTube oEmbed 2026-12-11
- [OpenAI: What FDE means at OpenAI](https://openai.com/index/forward-deployed-engineering-means/) - make success repeatable, 2026-10-22

Sources for this lesson were verified 2026-12-11; where a figure carries its own date, that date governs.
