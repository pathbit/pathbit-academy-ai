# LLM evaluations and regression gates

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

The release candidate is a complete configuration, including the model, prompt, and generation settings. The lab compares three candidates on the same support cases. Routine improvements can lift the average while a critical refund or cancellation answer gets worse.

## Required software

[Python 3.13 or 3.14](https://www.python.org/downloads/)

[Lab setup and dependencies](../README.en.md)

## Build a candidate registry

The `qwen_generico` baseline uses Qwen2.5-0.5B-Instruct with a free-text prompt. `qwen_estruturado` keeps that model and asks for a fixed response format. `flan_estruturado` tests the same fields with FLAN-T5-small, an encoder–decoder model. The first comparison isolates a prompt change. The third candidate changes the model family as well. Record the exact model revision and runtime when comparing independent runs. [Candidate registry and runner](../src/eval_runner.py)

## Label the cases before scoring

Each record in `eval_dataset.csv` contains a question, source context, a gold answer, required terms, an operational category, and a risk level. Use cases tied to the behavior you need to preserve, such as the return deadline and the condition of the packaging. Category and criticality make it possible to inspect narrow failures even as the overall score rises. [Dataset](../data/eval_dataset.csv) · [Behavioral testing with CheckList](https://aclanthology.org/2020.acl-main.442/)

![Regression risk illustrated](../assets/01.png)

## Combine three measurements

The runner averages embedding cosine similarity to the gold answer, recall of required terms, and a context-overlap metric named `faithfulness`. The last metric is the proportion of unique response tokens longer than four characters that also appear in the context. Negation can reverse the meaning while keeping most of the same words, so add checks for decisions and numbers whose exact value matters. After averaging the components, multiply by 1.5 for `alta`, 1.0 for `media`, and 0.8 for `baixa`. The result can exceed 1.

## Gate the highest-ranked candidate

For each case, subtract the baseline’s weighted score from the candidate’s weighted score. A delta below −0.05 is a regression. The release gate checks the top-ranked candidate. Its aggregate gain must be at least 0.05 weighted points and it must have no high-criticality regressions below the threshold. The delta is expressed in weighted points. Absolute quality still calls for category floors, unseen cases, and repeat runs.

In the reference artifacts, `flan_estruturado` scores 1.357 and the baseline 0.750. The recorded regressions belong to `qwen_estruturado`. The current runner filters regressions by the selected candidate. The preserved report reflects the earlier runner and is evidence of that run. [Candidate ranking](../data/candidate_summary.csv) · [Reference report](../data/relatorio_evals.md)

## Reproduce the evaluation

Use the three-case smoke test to confirm setup, then run the full suite in a working copy. Inspect the per-case generations, category summary, critical cases, and baseline deltas before interpreting the gate. The next lab moves from evaluating answers to reviewing tool decisions. [Quick start](../README.en.md) · [Agents and tool calling](../../0007_agentes_tool_calling/article/ARTICLE.en.md)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](../README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Identify a critical case that can block approval even when the mean improves. [notebook (in Brazilian Portuguese)](../notebooks/llm_evals_regressao.ipynb)

### How to verify the result

The test keeps the same average gain and changes only which candidate owns the critical regression. A regression in the discarded candidate leaves the winner eligible. A regression in the winner blocks the release.

[Test source](../../tests/test_review_regressions.py) · [Test dependencies](../../tests/requirements.txt)

Run from the repository root.

```bash
python3 -m unittest discover -s tests -p test_review_regressions.py -k test_gate
```

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
