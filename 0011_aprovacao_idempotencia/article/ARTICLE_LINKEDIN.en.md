# A retry can recover the existing ticket

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0011_aprovacao_idempotencia/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0011_aprovacao_idempotencia/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0011_aprovacao_idempotencia/article/ARTICLE_LINKEDIN.es.md)

If a client times out after a ticket is committed, it can retry with the original request key. In the lab, the executor checks the stored approval and writes the ticket inside one SQLite transaction.

A uniqueness constraint keeps one ticket per proposal. The pending and rejected paths leave the database without a ticket. The quick start shows how to check all three outcomes.

[Quick start](https://github.com/pathbit/pathbit-academy-ai/blob/master/0011_aprovacao_idempotencia/README.en.md) · [Full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0011_aprovacao_idempotencia/article/ARTICLE.en.md)

## Required software

[Python 3.10+](https://www.python.org/downloads/)

[Lab setup and dependencies](https://github.com/pathbit/pathbit-academy-ai/blob/master/0011_aprovacao_idempotencia/README.en.md)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](https://github.com/pathbit/pathbit-academy-ai/blob/master/0011_aprovacao_idempotencia/README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Try before approval, then compare the identifier returned by two approved attempts. [notebook (in Brazilian Portuguese)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0011_aprovacao_idempotencia/notebooks/aprovacao_idempotencia.ipynb)

### How to verify the result

A pending proposal must be rejected. After approval, concurrent calls with the same key return the same ticket and SQLite contains one record. This checks the idempotent effect as well as the CLI response.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0011_aprovacao_idempotencia/article/ARTICLE.en.md#how-to-verify-the-result).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
