# Context budgeting for RAG

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0013_orcamento_contexto/article/ARTICLE_LINKEDIN.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0013_orcamento_contexto/article/ARTICLE_LINKEDIN.es.md)

After retrieval, the space available has to fit the whole JSON document. IDs, sources, text, quotes, and UTF-8 characters all contribute to the measured size.

The lab reserves 245 bytes and fits two passages into 214 bytes. A third is excluded by the source quota and a fourth by size. The report records both reasons. Use your application's tokenizer to measure a token budget.

Select passages by relevance, cap each source, and check the size of the JSON that will be sent. [Instructions and runnable examples](https://github.com/pathbit/pathbit-academy-ai/tree/master/0013_orcamento_contexto/README.en.md).

## Required software

[Python 3.10+](https://www.python.org/downloads/)

[Lab setup and dependencies](https://github.com/pathbit/pathbit-academy-ai/blob/master/0013_orcamento_contexto/README.en.md)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](https://github.com/pathbit/pathbit-academy-ai/blob/master/0013_orcamento_contexto/README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Lower the budget and inspect which sources are absent from the delivered JSON. [notebook](https://github.com/pathbit/pathbit-academy-ai/blob/master/0013_orcamento_contexto/notebooks/orcamento_contexto.en.ipynb)

### How to verify the result

The test measures the UTF-8 bytes of the delivered JSON and checks that a smaller passage can still fit after another is skipped. A limit below the empty envelope’s size must be rejected. Compare byte counts when inspecting the report.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0013_orcamento_contexto/article/ARTICLE.en.md#how-to-verify-the-result).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
