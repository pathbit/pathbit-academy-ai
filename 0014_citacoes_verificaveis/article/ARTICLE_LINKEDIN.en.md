# Verifiable RAG citations

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0014_citacoes_verificaveis/article/ARTICLE_LINKEDIN.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0014_citacoes_verificaveis/article/ARTICLE_LINKEDIN.es.md)

A RAG citation has verifiable provenance when its ID is in the supplied context and the quote occurs in that source. Both checks can run without a model call.

The lab accepts an exact quote, abstains when wording changes, and rejects an absent source. It also includes a real quote used to support a five-minute promise. Provenance passes in that case, and the deadline still needs evidence.

Check source IDs and exact quotes against the supplied context and abstain when a citation fails. [Instructions and runnable examples](https://github.com/pathbit/pathbit-academy-ai/tree/master/0014_citacoes_verificaveis/README.en.md).

## Required software

[Python 3.10+](https://www.python.org/downloads/)

[Lab setup and dependencies](https://github.com/pathbit/pathbit-academy-ai/blob/master/0014_citacoes_verificaveis/README.en.md)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](https://github.com/pathbit/pathbit-academy-ai/blob/master/0014_citacoes_verificaveis/README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Compare an exact quotation, an altered one, and a citation of a missing source. [notebook](https://github.com/pathbit/pathbit-academy-ai/blob/master/0014_citacoes_verificaveis/notebooks/citacoes_verificaveis.en.ipynb)

### How to verify the result

Change a word in the quotation or use an ID that was left out of the context. Both must lead to abstention. A literal match confirms the source and passage, while support for the claim requires a separate evaluation.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0014_citacoes_verificaveis/article/ARTICLE.en.md#how-to-verify-the-result).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
