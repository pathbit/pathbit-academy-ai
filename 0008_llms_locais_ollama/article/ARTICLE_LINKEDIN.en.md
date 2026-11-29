# Measure local inference one stage at a time

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0008_llms_locais_ollama/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0008_llms_locais_ollama/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0008_llms_locais_ollama/article/ARTICLE_LINKEDIN.es.md)

The fastest generator in our reference run did not return the shortest complete response. Different output lengths, model loading, and prompt processing affect end-to-end latency.

Use Ollama on loopback to measure the first visible chunk, total response time, and tokens per second. After downloading the model, the same lab can serve both chat and embeddings locally.

[Quick start](https://github.com/pathbit/pathbit-academy-ai/blob/master/0008_llms_locais_ollama/README.en.md) · [Full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0008_llms_locais_ollama/article/ARTICLE.en.md)

## Required software

[Python 3.13 or 3.14](https://www.python.org/downloads/) · [Ollama](https://ollama.com/download)

[Lab setup and dependencies](https://github.com/pathbit/pathbit-academy-ai/blob/master/0008_llms_locais_ollama/README.en.md)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](https://github.com/pathbit/pathbit-academy-ai/blob/master/0008_llms_locais_ollama/README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Compare time to first token and total duration on the same machine. [notebook (in Brazilian Portuguese)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0008_llms_locais_ollama/notebooks/llms_locais_ollama.ipynb)

### How to verify the result

The simulated stream starts with an empty event, delivers “OK” in two pieces and reports two tokens in 200 ms of generation. The client must measure 100 ms to first content, 400 ms total and 10 generation tokens per second. Each metric has a different basis.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0008_llms_locais_ollama/article/ARTICLE.en.md#how-to-verify-the-result).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
