# Choosing between RAG and fine-tuning

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

A new support policy changes facts. A consistent response format changes behavior. These changes can call for different approaches even when the same application needs both.

## Required software

[Python 3.13 or 3.14](https://www.python.org/downloads/)

[Lab setup and dependencies](../README.en.md)

## Choose the intervention by the change

RAG retrieves evidence from a corpus at request time. It works well for documents that change, or when the answer needs to point to a source. The source needs versioning, access control and a plan for removing obsolete chunks. Measure retrieval coverage, citations and final answers.

Fine-tuning changes learned behavior. It can improve output format, tone, classification or a domain-specific task if the training examples represent what the system needs. LoRA freezes the base weights and trains small, low-rank updates for chosen layers. QLoRA uses a quantized base during adapter training. Track the base model, versioned datasets, configuration and evaluation. Keep general-capability checks to catch regressions after adaptation.

A hybrid architecture can retrieve changing facts and use an adapter for a consistent task. Validate each separately and measure the added cost of indexing, latency, training and operations. The repository’s cost calculator illustrates assumptions for the exercise. It does not represent production prices.

## Compare the three paths

Open the notebook using the [lab guide](../README.en.md). Compare the base model and RAG on the same input and inspect the evidence. Train and evaluate the LoRA example. Use a separate evaluation split when you measure improvement. The local Ollama path handles generation with Qwen, while the training section uses the Hugging Face model named in the notebook. The data and outputs are from a worked demonstration. Production comparisons need representative domain data.

[Original RAG paper](https://arxiv.org/abs/2005.11401) · [LoRA](https://arxiv.org/abs/2106.09685) · [QLoRA](https://arxiv.org/abs/2305.14314) · [Hugging Face PEFT](https://huggingface.co/docs/peft)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](../README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Compare the base and RAG runs on the same inputs. Evaluate the adapter on separate cases. [notebook (in Brazilian Portuguese)](../notebooks/rag_vs_finetuning.ipynb)

### How to verify the result

In “Confira o que muda em cada abordagem”, the RAG documents must come from the corpus, LoRA must train only a subset of the parameters, and the assumed costs must match at the break-even point. Use questions held out from training to measure answer quality.

[Run the cells using the lab quick start](../README.en.md) · [Notebook](../notebooks/rag_vs_finetuning.ipynb)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
