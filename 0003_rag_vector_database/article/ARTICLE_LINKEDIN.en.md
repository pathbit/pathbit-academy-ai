# A RAG answer starts with the passage your system retrieves

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0003_rag_vector_database/article/ARTICLE_LINKEDIN.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0003_rag_vector_database/article/ARTICLE_LINKEDIN.es.md)

A support assistant gets a question about a new refund deadline. The source was updated last week, but the index retrieves an older passage. The generator now has the wrong evidence in front of it. Fixing the prompt leaves that upstream problem in place.

Our Chroma lab follows the document from text extraction to chunking, indexing and retrieval. Keep origin metadata so you can inspect the passage that reached the model. A short chunk can omit a condition next to a deadline. Overlap can preserve the condition and also return redundant candidates. Try two chunk sizes with the same corpus, embedding model and test questions.

Check retrieval and answer quality separately. Return a ranking for questions with an expected source and include a question where the collection lacks evidence. Inspect the retrieved passages before looking at the final response. Then check whether each cited source was supplied and actually supports the claim. Enforce access rules before any passage enters the generation request.

[Full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0003_rag_vector_database/article/ARTICLE.en.md) · [Quick start](https://github.com/pathbit/pathbit-academy-ai/blob/master/0003_rag_vector_database/README.en.md)

## Required software

[Python 3.13 or 3.14](https://www.python.org/downloads/)

[Lab setup and dependencies](https://github.com/pathbit/pathbit-academy-ai/blob/master/0003_rag_vector_database/README.en.md)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](https://github.com/pathbit/pathbit-academy-ai/blob/master/0003_rag_vector_database/README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Compare passages retrieved for questions with and without evidence. [notebook (in Brazilian Portuguese)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0003_rag_vector_database/notebooks/rag_vector_database.ipynb)

### How to verify the result

In “Confira a divisão e a recuperação”, splitting `ABCDEFGHIJ` with size 5 and overlap 2 yields `ABCDE`, `DEFGH` and `GHIJ`. An overlap equal to the chunk size must be rejected. The query also checks the origin and order of both retrieved passages.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0003_rag_vector_database/article/ARTICLE.en.md#how-to-verify-the-result).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
