# When RAG retrieval lacks supporting evidence

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0017_abstencao_por_evidencia/article/ARTICLE_LINKEDIN.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0017_abstencao_por_evidencia/article/ARTICLE_LINKEDIN.es.md)

A refund question requires procedure and deadline. Two passages describe the procedure and leave the deadline unsupported. The lab uses passage labels and a threshold to decide whether generation should start.

Moving the threshold from 0.60 to 0.80 prevents one false admission and admits one fewer query. Handling a highly ranked archived policy still requires a separate validity rule.

[Full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0017_abstencao_por_evidencia/article/ARTICLE.en.md) · Find the code, data, and commands in the [lab](https://github.com/pathbit/pathbit-academy-ai/blob/master/0017_abstencao_por_evidencia/README.en.md).

## Required software

[Python 3.10+](https://www.python.org/downloads/)

[Lab setup and dependencies](https://github.com/pathbit/pathbit-academy-ai/blob/master/0017_abstencao_por_evidencia/README.en.md)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](https://github.com/pathbit/pathbit-academy-ai/blob/master/0017_abstencao_por_evidencia/README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Compare coverage at the three thresholds and inspect the archived policy that still passes. [notebook](https://github.com/pathbit/pathbit-academy-ai/blob/master/0017_abstencao_por_evidencia/notebooks/abstencao_por_evidencia.en.ipynb)

### How to verify the result

At threshold 0.80, three of six cases are eligible and an archived policy passes incorrectly. At 0.95 all cases are rejected and the rate among eligible cases is undefined. Observe the effect on coverage and evidence validity.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0017_abstencao_por_evidencia/article/ARTICLE.en.md#how-to-verify-the-result).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
