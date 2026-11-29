# What should change when your assistant gets an update?

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0004_rag_vs_finetuning/article/ARTICLE_LINKEDIN.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0004_rag_vs_finetuning/article/ARTICLE_LINKEDIN.es.md)

A support team updates a policy and also asks the assistant to return the same fields on every ticket. The policy introduces new facts. The response format is a behavior the team needs to evaluate. Distinguishing those changes helps you choose a useful experiment.

In this Pathbit Academy lab, retrieval supplies reference material at request time. Its useful checks include whether the current passage is retrieved and whether it supports the answer. A LoRA adapter trains small updates to chosen layers while keeping the base model weights frozen. Evaluate whether it improves the behavior on separate cases and whether performance drops on tasks the base model could already handle.

The notebook compares base generation and RAG and includes a LoRA training example. A hybrid can use both when the use case requires current references and consistent behavior. The lab’s cost calculator illustrates assumptions for the exercise. Use your own data and deployment costs when comparing architectures for production.

[Full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0004_rag_vs_finetuning/article/ARTICLE.en.md) · [Quick start](https://github.com/pathbit/pathbit-academy-ai/blob/master/0004_rag_vs_finetuning/README.en.md)

## Required software

[Python 3.13 or 3.14](https://www.python.org/downloads/)

[Lab setup and dependencies](https://github.com/pathbit/pathbit-academy-ai/blob/master/0004_rag_vs_finetuning/README.en.md)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](https://github.com/pathbit/pathbit-academy-ai/blob/master/0004_rag_vs_finetuning/README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Compare the base and RAG runs on the same inputs. Evaluate the adapter on separate cases. [notebook (in Brazilian Portuguese)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0004_rag_vs_finetuning/notebooks/rag_vs_finetuning.ipynb)

### How to verify the result

In “Confira o que muda em cada abordagem”, the RAG documents must come from the corpus, LoRA must train only a subset of the parameters, and the assumed costs must match at the break-even point. Use questions held out from training to measure answer quality.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0004_rag_vs_finetuning/article/ARTICLE.en.md#how-to-verify-the-result).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
