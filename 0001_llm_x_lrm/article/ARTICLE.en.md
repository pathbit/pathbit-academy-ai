# Language models and reasoning models in production

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

Language models generate text token by token. Reasoning models are language models trained or configured to spend extra compute on intermediate work for some requests. The additional compute can improve multi-step tasks, and it can also increase latency or cost. Look at your workload before deciding which model to use.

## Required software

[Python 3.13 or 3.14](https://www.python.org/downloads/)

[Lab setup and dependencies](../README.en.md)

## Pick metrics by task

For ticket routing or structured extraction, measure exact fields, coverage and response time. For multi-step reasoning, prepare cases with verifiable answers, including edge cases and instructions that might be misunderstood. Score the final answer and evidence available to the application. Intermediate reasoning, when a provider exposes it, still needs independent verification.

Evaluate the same test inputs across candidates. Measure completion rate, errors, latency percentiles, and billing or compute usage. Evaluate a smaller and a larger budget if the provider supports it. Route simple requests to a suitable fast model and escalate only when a rule or validated classifier identifies a task that benefits from more computation.

## Run the comparison

Start the [lab](../README.en.md) and run the notebook cells in order. Inspect answer quality, latency and token counts separately. The local Ollama path compares small Qwen models and validates the notebook flow. For reasoning-model comparisons, use the Groq path and a currently supported model available to your account. Recheck model IDs before running an old cell.

[Groq reasoning API](https://console.groq.com/docs/reasoning) · [Groq model deprecations](https://console.groq.com/docs/deprecations) · [DeepSeek-R1 technical report](https://github.com/deepseek-ai/DeepSeek-R1)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](../README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Compare latency and quality on the same inputs. [notebook (in Brazilian Portuguese)](../notebooks/comparacao_llm_lrm.ipynb)

### How to verify the result

In “Confira a comparação”, both configurations receive the same input. Each must return text and a positive elapsed time. Use the scenario’s expected answer to compare quality separately from latency.

[Run the cells using the lab quick start](../README.en.md) · [Notebook](../notebooks/comparacao_llm_lrm.ipynb)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
