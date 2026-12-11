# Lesson 27 - Data plumbing: JSON, SQL, and messy reality

This lesson is for people whose data skills stop at clean CSVs. You get the realistic picture and where to practice it.

## The plain version

Customer data arrives inconsistent, duplicated, and undocumented - the guide's own case material documents a market dataset where monthly and cumulative extracts disagree and the discrepancy is preserved rather than hidden. The foundations course covers JSON and SQL on real records, including a deliberate ingestion failure so you see what broken input does. The professional habit: record where data came from, when, and what you changed - the same lineage discipline this repository applies to itself.

## In your work

Take any dataset you trust and break it: duplicate a row, null a field, shift a date. Then write the three checks that would have caught each break. Those checks are what you will write at every customer site.
