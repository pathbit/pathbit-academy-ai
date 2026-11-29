# A release gate belongs beside the model leaderboard

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0006_llm_evals_regressao/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0006_llm_evals_regressao/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0006_llm_evals_regressao/article/ARTICLE_LINKEDIN.es.md)

A new prompt can lift the average and still miss a critical refund rule. Compare the same cases for each candidate, weight the score by business risk, and check the highest-ranked candidate’s regressions one by one.

The lab preserves a case where the recorded regressions came from a different candidate. The updated gate filters by the selected candidate before deciding whether it clears the gain and critical-case thresholds.

[Quick start](https://github.com/pathbit/pathbit-academy-ai/blob/master/0006_llm_evals_regressao/README.en.md) · [Full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0006_llm_evals_regressao/article/ARTICLE.en.md)

## Required software

[Python 3.13 or 3.14](https://www.python.org/downloads/)

[Lab setup and dependencies](https://github.com/pathbit/pathbit-academy-ai/blob/master/0006_llm_evals_regressao/README.en.md)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](https://github.com/pathbit/pathbit-academy-ai/blob/master/0006_llm_evals_regressao/README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Identify a critical case that can block approval even when the mean improves. [notebook (in Brazilian Portuguese)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0006_llm_evals_regressao/notebooks/llm_evals_regressao.ipynb)

### How to verify the result

The test keeps the same average gain and changes only which candidate owns the critical regression. A regression in the discarded candidate leaves the winner eligible. A regression in the winner blocks the release.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0006_llm_evals_regressao/article/ARTICLE.en.md#how-to-verify-the-result).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
