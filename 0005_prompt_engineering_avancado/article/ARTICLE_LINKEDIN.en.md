# Did your prompt improve the result, or just the average?

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0005_prompt_engineering_avancado/article/ARTICLE_LINKEDIN.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0005_prompt_engineering_avancado/article/ARTICLE_LINKEDIN.es.md)

A support-ticket assistant writes a clear summary and assigns the wrong priority. A composite score can still rise when the summary improves. The deployment decision needs the individual checks as well as the average.

Our Pathbit Academy lab crosses Qwen2.5 and FLAN-T5 with four instruction styles. It checks format, expected keywords, priority and semantic similarity separately. In the published slice of two cases per strategy, Qwen few-shot scored 0.741 compared with 0.408 for the baseline on the composite metric. It got the priority right in one of the two cases. A plausible summary and a stronger aggregate score still leave that misclassification to investigate.

Run the same dataset and generation settings for each prompt version, then read the per-case CSV before using the aggregate report. Leave a strict check on any output your system must parse. Use more labeled cases to decide whether the improvement holds on your workload.

[Full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0005_prompt_engineering_avancado/article/ARTICLE.en.md) · [Quick start](https://github.com/pathbit/pathbit-academy-ai/blob/master/0005_prompt_engineering_avancado/README.en.md)

## Required software

[Python 3.13 or 3.14](https://www.python.org/downloads/)

[Lab setup and dependencies](https://github.com/pathbit/pathbit-academy-ai/blob/master/0005_prompt_engineering_avancado/README.en.md)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](https://github.com/pathbit/pathbit-academy-ai/blob/master/0005_prompt_engineering_avancado/README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Inspect per-ticket results and check where the mean hides priority errors. [notebook (in Brazilian Portuguese)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0005_prompt_engineering_avancado/notebooks/prompt_engineering_avancado.ipynb)

### How to verify the result

A reply with an empty `resumo:` followed by `prioridade: alta` fills two of the three fields. Its structure score must be 2/3, while the priority can still be correct. The test shows why the two dimensions are measured separately.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0005_prompt_engineering_avancado/article/ARTICLE.en.md#how-to-verify-the-result).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
