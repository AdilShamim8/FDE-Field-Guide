# Lesson 37 - Deployment: from your laptop to their rack

This lesson is for people whose code has never run anywhere but their machine. You get the concept in three minutes and a real pipeline in twenty-nine.

## The plain version

Deployment means the system runs somewhere the customer controls - their cloud account, their server, their container platform - and keeps running without you watching. Aced's 3-minute video covers the concept; Shaw Talebi's 29-minute walkthrough ships a model service with FastAPI, Docker, and AWS. Both verified 2026-12-11. The guide's foundations already give you runnable Python; this lesson is the step after code works: making it start on boot, survive restarts, and log where someone else can read the logs.

## In your work

Containerize one small service of yours this week - a Dockerfile, a health endpoint, a restart. The FastAPI playlist in the resources section is the structured path if you want the full API craft.

## Related documents

- [Lesson 36](36-security-basics.md) - the previous lesson in the course
- [Lesson 38](38-observability.md) - the next lesson in the course
- [FDE 101 home](../fde-101/README.md) - the course index and how the four parts connect
- [Glossary](../GLOSSARY.md) - plain definitions of the terms this lesson uses
- [Deployment section](../deployment/README.md) - the guide's promotion and readiness-review chapters

## Further reading

- [Aced: deploying a model in 3 minutes](https://www.youtube.com/watch?v=mAvyG9OS4uY) - the concept, oEmbed-verified 2026-12-11
- [Shaw Talebi: deploy with FastAPI, Docker, AWS](https://www.youtube.com/watch?v=pJ_nCklQ65w) - the hands-on pipeline, 29 min, oEmbed-verified 2026-12-11
- [Mohit Decodes: FastAPI full course playlist](https://www.youtube.com/playlist?list=PLsjpRo2EZP1IYYPoAC9vk2hw_0djPAQ1-) - structured API-building series, playlist verified 2026-12-11

Sources for this lesson were verified 2026-12-11; where a figure carries its own date, that date governs.
