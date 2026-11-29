# Retrieval-augmented generation with a vector database

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

Retrieval-augmented generation (RAG) brings a relevant slice of an external corpus into a generation request. Sources can stay current and traceable if the ingestion pipeline handles additions, updates and deletions. An irrelevant or missing passage can still produce unsupported claims.

## Required software

[Python 3.13 or 3.14](https://www.python.org/downloads/)

[Lab setup and dependencies](../README.en.md)

## Trace documents through the pipeline

Extract text, split it into coherent chunks, assign stable identifiers and store origin metadata. Embed each chunk and index the vectors. Query with a compatible embedding model. Return the top candidates after applying access and scope filters, and pass only useful evidence to the generator.

Fixed-size chunking is a simple baseline. Recursive splitting follows document boundaries, and semantic splitting uses changes in meaning. Tune chunk length and overlap on query examples. More overlap can preserve boundary context at the cost of repeated candidates, storage and prompt tokens.

## Improve retrieval and measure it separately

Vector search finds paraphrases. Lexical search is useful for exact phrases and identifiers. Reciprocal Rank Fusion combines the rankings by position. A reranker can rescore a limited candidate pool, with additional latency. A faster approximate index, such as HNSW, trades retrieval quality and memory against search time. Measure recall at a fixed cutoff on labeled queries, and check answer grounding and citation validity separately. Prevent access to other users’ sources before supplying a passage to the model.

## Reproduce with Chroma

Run the [lab](../README.en.md). Build the local collection, ask examples with relevant and missing evidence, and inspect the passages returned before evaluating the generated answer. A comparison between two chunk sizes is meaningful when you keep the dataset, queries and embedding model fixed.

[Original RAG paper](https://arxiv.org/abs/2005.11401) · [Chroma documentation](https://docs.trychroma.com/) · [RRF paper](https://cormack.uwaterloo.ca/cormacksigir09-rrf.pdf)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](../README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Compare passages retrieved for questions with and without evidence. [notebook (in Brazilian Portuguese)](../notebooks/rag_vector_database.ipynb)

### How to verify the result

In “Confira a divisão e a recuperação”, splitting `ABCDEFGHIJ` with size 5 and overlap 2 yields `ABCDE`, `DEFGH` and `GHIJ`. An overlap equal to the chunk size must be rejected. The query also checks the origin and order of both retrieved passages.

[Run the cells using the lab quick start](../README.en.md) · [Notebook](../notebooks/rag_vector_database.ipynb)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
