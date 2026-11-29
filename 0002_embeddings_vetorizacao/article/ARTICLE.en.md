# Text embeddings, vector similarity and search

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

An embedding maps a text to a fixed-length numeric vector. A compatible embedding model maps queries and documents into a shared space. The position supports retrieval by similarity, including paraphrases where an exact word match is absent. Tokenization, pooling and normalization choices matter, and vector units do not have a fixed human interpretation.

## Required software

[Python 3.13 or 3.14](https://www.python.org/downloads/)

[Lab setup and dependencies](../README.en.md)

## Pick the representation and distance measure

A bag-of-words or BM25 preserves lexical evidence. A dense encoder can match related meanings. For nonzero vectors, cosine similarity divides the dot product by both vector lengths, making it an angular comparison. With L2-normalized vectors, the dot product and cosine similarity are equal. Use the similarity and query/document prefixes recommended for your model. Compare search and indexing behavior on labeled examples before choosing dimensions, context length, language coverage or latency targets.

Use dense retrieval for candidate discovery, recommendation or RAG. Near-duplicate detection needs a calibrated threshold and review of false positives. An exact product code can benefit from lexical search. For ticket routing, compare a classifier trained on reviewed examples with a nearest-category baseline, then check ambiguous cases separately.

## Inspect the neighborhood

Follow the [lab guide](../README.en.md). Encode the example sentences, compare similarity, and inspect the nearest sentences. Then add a paraphrase with different words and a pair that looks similar but has a different intent. Use the observed ranking to explain the model’s strengths and mistakes. A two-dimensional plot summarizes geometry and may distort distances present in the original embedding space.

[Sentence-BERT](https://arxiv.org/abs/1908.10084) · [Sentence Transformers documentation](https://sbert.net/) · [E5](https://arxiv.org/abs/2212.03533)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](../README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Compare the ranking of a paraphrase and an exact term. [notebook (in Brazilian Portuguese)](../notebooks/embeddings_vetorizacao.ipynb)

### How to verify the result

In “Confira a representação e a busca”, a sentence compared with itself should have similarity near 1. The query returns three corpus documents in descending score order. Read the passages to judge whether they answer the question.

[Run the cells using the lab quick start](../README.en.md) · [Notebook](../notebooks/embeddings_vetorizacao.ipynb)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
