# Lesson 27 - Data plumbing: JSON, SQL, and messy reality

This lesson is for people whose data skills stop at clean CSVs. You get the realistic picture and where to practice it.

## The plain version

Customer data arrives inconsistent, duplicated, and undocumented - the guide's own case material documents a market dataset where monthly and cumulative extracts disagree and the discrepancy is preserved rather than hidden. The foundations course covers JSON and SQL on real records, including a deliberate ingestion failure so you see what broken input does. The professional habit: record where data came from, when, and what you changed - the same lineage discipline this repository applies to itself.

## In your work

Take any dataset you trust and break it: duplicate a row, null a field, shift a date. Then write the three checks that would have caught each break. Those checks are what you will write at every customer site.

## Related documents

- [Lesson 26](26-python-for-integrations.md) - the previous lesson in the course
- [Lesson 28](28-llm-app-basics.md) - the next lesson in the course
- [FDE 101 home](../fde-101/README.md) - the course index and how the four parts connect
- [Glossary](../GLOSSARY.md) - plain definitions of the terms this lesson uses
- [Foundations course](../learning-paths/foundations/README.md) - JSON, SQL, and failure lessons with runnable code
- [Customer work](../customer/README.md) - operating inside customer environments and their data rules

## Further reading

- [CFPB complaint catalog](https://www.consumerfinance.gov/data-research/consumer-complaints/) - the real public API the guide's exercises use, checked in earlier ledgers

Sources for this lesson were verified 2026-12-11; where a figure carries its own date, that date governs.
