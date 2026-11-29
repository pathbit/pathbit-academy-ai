# What your search engine learns from text embeddings

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0002_embeddings_vetorizacao/article/ARTICLE_LINKEDIN.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0002_embeddings_vetorizacao/article/ARTICLE_LINKEDIN.es.md)

A customer asks to “get my money back” while the support page says “refund policy.” An embedding model can put those phrases near one another in vector space. Search can use that proximity to recover a useful page despite different wording.

This Pathbit Academy lab follows text through tokenization, encoding, pooling and vector comparison. With nonzero vectors, cosine similarity compares direction after accounting for vector length. The embedding model and its input conventions shape which texts end up as neighbors. An exact product code is a useful test for lexical retrieval, and a paraphrase is a useful test for dense retrieval.

Run the notebook, add a paraphrase in a language your users actually speak, and compare its nearest neighbors with the ones you expect. Include a phrase that shares words with the query and means something different. Check both examples before committing to a model or a duplicate-detection threshold. Read the two-dimensional plot as an illustration of the original vector space.

[Full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0002_embeddings_vetorizacao/article/ARTICLE.en.md) · [Quick start](https://github.com/pathbit/pathbit-academy-ai/blob/master/0002_embeddings_vetorizacao/README.en.md)

## Required software

[Python 3.13 or 3.14](https://www.python.org/downloads/)

[Lab setup and dependencies](https://github.com/pathbit/pathbit-academy-ai/blob/master/0002_embeddings_vetorizacao/README.en.md)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](https://github.com/pathbit/pathbit-academy-ai/blob/master/0002_embeddings_vetorizacao/README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Compare the ranking of a paraphrase and an exact term. [notebook (in Brazilian Portuguese)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0002_embeddings_vetorizacao/notebooks/embeddings_vetorizacao.ipynb)

### How to verify the result

In “Confira a representação e a busca”, a sentence compared with itself should have similarity near 1. The query returns three corpus documents in descending score order. Read the passages to judge whether they answer the question.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0002_embeddings_vetorizacao/article/ARTICLE.en.md#how-to-verify-the-result).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
