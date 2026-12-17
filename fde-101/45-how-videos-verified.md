# Lesson 45 - How this catalog was verified

This lesson explains the catalog's honesty rules before the catalog itself. You get the verification method and what it protects you from.

## The plain version

Every video in Part 3 was checked through YouTube's oEmbed API on 2026-12-11: the API returns the exact title and channel for any existing video, and fails for deleted or private ones. Durations are approximate, read from search-page metadata. Anything that could not be verified was dropped and is listed in the course's evidence note rather than recommended. The AWESOME.md file in this repository carries an older video list reviewed 2026-10-09; where the two overlap, this course's list is the re-checked one.

## In your work

Trust the catalog with the same rule you would apply yourself: before you cite a video in an interview answer or a blog post, open it and confirm it still says what you remember.

## Related documents

- [Lesson 44](44-part-two-recap.md) - the previous lesson in the course
- [Lesson 46](46-role-videos.md) - the next lesson in the course
- [FDE 101 home](../fde-101/README.md) - the course index and how the four parts connect
- [Glossary](../GLOSSARY.md) - plain definitions of the terms this lesson uses
- [Awesome list](../AWESOME.md) - the repository's wider resource index

## Further reading

- [YouTube oEmbed API](https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=KwhgfwOSToQ&format=json) - the verification endpoint this catalog used, live example

Sources for this lesson were verified 2026-12-11; where a figure carries its own date, that date governs.
