# When average retrieval performance hides a regression

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0016_regressao_recuperacao/article/ARTICLE_LINKEDIN.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0016_regressao_recuperacao/article/ARTICLE_LINKEDIN.es.md)

A new ranking improves three routine queries and leaves the urgent query without a hit in the top two. Overall Recall@2 and MRR@2 rise from 0.50 to 0.75 but fall from 1 to 0 in the urgent group. The lab's decision accounts for that group and holds the release.

The exercise uses two ranked runs and the same relevance judgments. Increase the cutoff to four and see group recall recover while its first hit remains lower in the ranking.

[Full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0016_regressao_recuperacao/article/ARTICLE.en.md) · Find the code, data, and commands in the [lab](https://github.com/pathbit/pathbit-academy-ai/blob/master/0016_regressao_recuperacao/README.en.md).

## Required software

[Python 3.10+](https://www.python.org/downloads/)

[Lab setup and dependencies](https://github.com/pathbit/pathbit-academy-ai/blob/master/0016_regressao_recuperacao/README.en.md)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](https://github.com/pathbit/pathbit-academy-ai/blob/master/0016_regressao_recuperacao/README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Compare the overall mean with the urgent group at the same cutoff. [notebook](https://github.com/pathbit/pathbit-academy-ai/blob/master/0016_regressao_recuperacao/notebooks/regressao_recuperacao.en.ipynb)

### How to verify the result

At cutoff 2, the mean rises from 0.50 to 0.75 and the urgent group drops to zero. With `--enforce`, the command must exit with code 1. This shows why approval also depends on the critical group.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0016_regressao_recuperacao/article/ARTICLE.en.md#how-to-verify-the-result).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
