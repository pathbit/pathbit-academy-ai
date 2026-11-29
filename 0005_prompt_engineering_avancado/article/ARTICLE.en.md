# Prompt engineering with a comparative benchmark

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

A prompt that looks good in one demonstration can still produce malformed output at scale. This lab evaluates two local models on a common support-ticket task and compares instruction strategies across the same examples.

## Required software

[Python 3.13 or 3.14](https://www.python.org/downloads/)

[Lab setup and dependencies](../README.en.md)

## Freeze the task, vary the instruction

Qwen2.5 and FLAN-T5 process a baseline, a structured template, a few-shot prompt and a checklist. The structured prompt requests a summary, a priority and a next action on three named lines. A prompt can request a format, and the output may still violate it. Validate the result before treating it as an interface. [Schema-constrained generation in lab 0009](../../0009_saida_estruturada/article/ARTICLE.en.md)

## Report separate checks

Score the format, expected keywords, priority and semantic similarity to the reference summary. Compare those values with the mean. Similarity cannot establish factual correctness, and a strong mean can hide unusable priorities. In the published slice of two cases per strategy, Qwen few-shot scored 0.741 versus 0.408 for the baseline. Priority accuracy in that slice was 50%. The result shows what happened on those cases, with broad performance left to a larger test set.

## Repeat and inspect the output

Run the [quick start](../README.en.md) and open `data/benchmark_resultados.csv` and `data/benchmark_resumo.csv`. Compare per-case results before comparing the mean. Keep model, dataset, generation options and parser constant when you change the prompt. For an automated deployment decision, add cases by risk and explicit acceptance criteria. [Regression testing in lab 0006](../../0006_llm_evals_regressao/article/ARTICLE.en.md)

[Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) · [FLAN study](https://arxiv.org/abs/2210.11416) · [Qwen2.5 technical report](https://arxiv.org/abs/2412.15115)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](../README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Inspect per-ticket results and check where the mean hides priority errors. [notebook (in Brazilian Portuguese)](../notebooks/prompt_engineering_avancado.ipynb)

### How to verify the result

A reply with an empty `resumo:` followed by `prioridade: alta` fills two of the three fields. Its structure score must be 2/3, while the priority can still be correct. The test shows why the two dimensions are measured separately.

[Test source](../../tests/test_review_regressions.py) · [Test dependencies](../../tests/requirements.txt)

Run from the repository root.

```bash
python3 -m unittest discover -s tests -p test_review_regressions.py -k test_prompt_structure
```

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
