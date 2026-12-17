# Lesson 32 - Retrieval: grounding answers in customer documents

This lesson is for people who need the FDE's most-shipped pattern: answering questions from the customer's own documents. You get the concept and a verified course.

## The plain version

Retrieval-augmented generation means fetching relevant passages from a document collection and including them in the prompt, so answers cite the customer's material instead of the model's memory. DeepLearning.AI's RAG short course is the free verified entry point; Microsoft's Azure learning path covers enterprise knowledge retrieval in its modules; the CampusX LangChain playlist (21 videos, verified 2026-12-11) teaches the whole build hands-on. The FDE twist is that the corpus is messy, permissioned, and changing - the guide's reference project works exactly that problem with grounded quotes.

## In your work

Build the smallest possible version on documents you actually have: chunk, embed or index, retrieve top three, answer with citations. Then break it with a question the corpus cannot answer and watch what it says - that failure mode is your Lesson 35 evaluation target.

## Related documents

- [Lesson 31](31-mcp.md) - the previous lesson in the course
- [Lesson 33](33-evaluation-core.md) - the next lesson in the course
- [FDE 101 home](../fde-101/README.md) - the course index and how the four parts connect
- [Glossary](../GLOSSARY.md) - plain definitions of the terms this lesson uses
- [AI engineering section](../ai/README.md) - the guide's chapters on application patterns and evaluation

## Further reading

- [DeepLearning.AI short courses](https://www.deeplearning.ai/short-courses/) - the RAG short course, checked 2026-12-11
- [CampusX: Generative AI using LangChain](https://www.youtube.com/playlist?list=PLKnIA16_RmvaTbihpo4MtzVm4XOQa0ER0) - 21-video hands-on series, playlist verified 2026-12-11
- [Microsoft Learn: AI applications and agents](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/) - the beginner Azure path including enterprise retrieval, updated 2026-11-11

Sources for this lesson were verified 2026-12-11; where a figure carries its own date, that date governs.
