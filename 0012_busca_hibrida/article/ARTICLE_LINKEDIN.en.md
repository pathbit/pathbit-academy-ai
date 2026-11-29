# Hybrid retrieval for RAG

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0012_busca_hibrida/article/ARTICLE_LINKEDIN.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0012_busca_hibrida/article/ARTICLE_LINKEDIN.es.md)

A query can carry an exact identifier and a concept expressed differently in the index. RRF adds contributions from positions in lexical and vector rankings. That makes the rankings comparable without calibrating the two scoring scales.

In the lab, fusion improves lexical coverage for the password query. On the RE42 query, first place stays relevant, but coverage falls from 1.0 to 0.5 compared with vector retrieval. Evaluate both the first answer and the other results you show.

Compare lexical retrieval, cosine similarity, and Reciprocal Rank Fusion using labeled queries. [Instructions and runnable examples](https://github.com/pathbit/pathbit-academy-ai/tree/master/0012_busca_hibrida/README.en.md).

## Required software

[Python 3.10+](https://www.python.org/downloads/)

[Lab setup and dependencies](https://github.com/pathbit/pathbit-academy-ai/blob/master/0012_busca_hibrida/README.en.md)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](https://github.com/pathbit/pathbit-academy-ai/blob/master/0012_busca_hibrida/README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Compare exact-identifier retrieval with two and three results. [notebook](https://github.com/pathbit/pathbit-academy-ai/blob/master/0012_busca_hibrida/notebooks/busca_hibrida.en.ipynb)

### How to verify the result

Fusion improves “redefinir senha”, but at cutoff 2 it can retrieve fewer relevant documents than vector search for “protocolo RE42”. At cutoff 3, hybrid recall for the latter reaches 1. Compare both queries before choosing the cutoff.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0012_busca_hibrida/article/ARTICLE.en.md#how-to-verify-the-result).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
