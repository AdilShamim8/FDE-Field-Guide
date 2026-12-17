# Lesson 38 - Observability: watching what you shipped

This lesson is for people who ship and hope. You get the three signals every deployment needs.

## The plain version

After handover, nobody watches your system more closely than its logs. Three signals cover most FDE needs: a request log you can search by customer case, an error count with the top failures named, and a latency or cost figure per day so drift is visible. The Google SRE book - free online, pinned in this repository's own further reading - is the reference for service objectives and measurement; the guide's deployment chapters apply the same discipline to customer handover. Start smaller than feels satisfying: three metrics, one dashboard, one alert that pages nobody but you.

## In your work

Add those three signals to your Lesson 37 container: request log, error counter, per-day cost or latency figure. Then write the one-paragraph status update you would send the customer from those numbers alone.

## Related documents

- [Lesson 37](37-deployment-basics.md) - the previous lesson in the course
- [Lesson 39](39-handover.md) - the next lesson in the course
- [FDE 101 home](../fde-101/README.md) - the course index and how the four parts connect
- [Glossary](../GLOSSARY.md) - plain definitions of the terms this lesson uses
- [Deployment section](../deployment/README.md) - readiness reviews and handover gates

## Further reading

- [Google SRE book](https://sre.google/sre-book/table-of-contents/) - service objectives and measurement, free online

Sources for this lesson were verified 2026-12-11; where a figure carries its own date, that date governs.
