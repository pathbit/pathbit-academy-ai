# A correct JSON shape can hide a wrong decision

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0009_saida_estruturada/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0009_saida_estruturada/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0009_saida_estruturada/article/ARTICLE_LINKEDIN.es.md)

Our three-mode benchmark separates parseability, schema compliance, and semantic accuracy. With schema-constrained output, the reference fixture reached 100% structural compliance and 44.4% semantic accuracy.

Validate the output in the consumer and check business correctness on labeled data. The lab also compares a separate embedding router for cases that only need one of a few labels.

[Quick start](https://github.com/pathbit/pathbit-academy-ai/blob/master/0009_saida_estruturada/README.en.md) · [Full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0009_saida_estruturada/article/ARTICLE.en.md)

## Required software

[Python 3.13 or 3.14](https://www.python.org/downloads/) · [Ollama](https://ollama.com/download)

[Lab setup and dependencies](https://github.com/pathbit/pathbit-academy-ai/blob/master/0009_saida_estruturada/README.en.md)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](https://github.com/pathbit/pathbit-academy-ai/blob/master/0009_saida_estruturada/README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Compare JSON conformity and decision accuracy for the same inputs. [notebook (in Brazilian Portuguese)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0009_saida_estruturada/notebooks/saida_estruturada.ipynb)

### How to verify the result

The simulated reply returns 30 days for a statement that said 10. It passes JSON Schema and fails the semantic check. The test confirms that the lab retries invalid formatting and leaves business correctness to the evaluation.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0009_saida_estruturada/article/ARTICLE.en.md#how-to-verify-the-result).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
