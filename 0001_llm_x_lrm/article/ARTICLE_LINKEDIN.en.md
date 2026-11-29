# When is a reasoning model worth the extra compute?

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0001_llm_x_lrm/article/ARTICLE_LINKEDIN.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0001_llm_x_lrm/article/ARTICLE_LINKEDIN.es.md)

An assistant that routes tickets and an assistant that checks a decision against several conditions can receive very different workloads. The routing task might need accurate fields and a quick response. The decision task might need more computation and a final result you can verify.

In the first Pathbit Academy lab, we compare language model configurations using the same inputs. Reasoning models are language models trained or configured to use extra computation for some requests. The useful question is what that computation buys for a specific task. Compare answer quality, time to completion and token use separately. Use cases with known outcomes, including incomplete requests and edge cases.

The local Ollama path exercises the notebook with compact Qwen models. For a comparison with a dedicated reasoning model, the Groq path requires a currently supported model available to your account. Treat a reasoning trace, when exposed by the provider, as a diagnostic artifact. Check the final answer against the expected result.

[Full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0001_llm_x_lrm/article/ARTICLE.en.md) · [Quick start](https://github.com/pathbit/pathbit-academy-ai/blob/master/0001_llm_x_lrm/README.en.md)

## Required software

[Python 3.13 or 3.14](https://www.python.org/downloads/)

[Lab setup and dependencies](https://github.com/pathbit/pathbit-academy-ai/blob/master/0001_llm_x_lrm/README.en.md)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](https://github.com/pathbit/pathbit-academy-ai/blob/master/0001_llm_x_lrm/README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Compare latency and quality on the same inputs. [notebook (in Brazilian Portuguese)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0001_llm_x_lrm/notebooks/comparacao_llm_lrm.ipynb)

### How to verify the result

In “Confira a comparação”, both configurations receive the same input. Each must return text and a positive elapsed time. Use the scenario’s expected answer to compare quality separately from latency.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0001_llm_x_lrm/article/ARTICLE.en.md#how-to-verify-the-result).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
