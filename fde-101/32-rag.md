# Lesson 32 - Retrieval: grounding answers in customer documents

This lesson is for people who need the FDE's most-shipped pattern: answering questions from the customer's own documents. You get the concept and a verified course.

## The plain version

Retrieval-augmented generation means fetching relevant passages from a document collection and including them in the prompt, so answers cite the customer's material instead of the model's memory. DeepLearning.AI's RAG short course is the free verified entry point; Microsoft's Azure learning path covers enterprise knowledge retrieval in its modules; the CampusX LangChain playlist (21 videos, verified 2026-12-11) teaches the whole build hands-on. The FDE twist is that the corpus is messy, permissioned, and changing - the guide's reference project works exactly that problem with grounded quotes.

## In your work

Build the smallest possible version on documents you actually have: chunk, embed or index, retrieve top three, answer with citations. Then break it with a question the corpus cannot answer and watch what it says - that failure mode is your Lesson 35 evaluation target.
