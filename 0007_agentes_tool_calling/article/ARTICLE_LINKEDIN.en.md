# Trace the tool decision before relying on it

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0007_agentes_tool_calling/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0007_agentes_tool_calling/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0007_agentes_tool_calling/article/ARTICLE_LINKEDIN.es.md)

The lab’s support agent can choose a tool through a business rule, a JSON plan, or an embedding route. A plan with well-formed fields still needs trust and authorization checks before an application applies a real effect.

The runner captures the decision source, tool result, and final text separately. Its tickets are simulated, so you can inspect how the workflow behaves without changing an external system.

[Quick start](https://github.com/pathbit/pathbit-academy-ai/blob/master/0007_agentes_tool_calling/README.en.md) · [Full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0007_agentes_tool_calling/article/ARTICLE.en.md)

## Required software

[Python 3.13 or 3.14](https://www.python.org/downloads/)

[Lab setup and dependencies](https://github.com/pathbit/pathbit-academy-ai/blob/master/0007_agentes_tool_calling/README.en.md)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](https://github.com/pathbit/pathbit-academy-ai/blob/master/0007_agentes_tool_calling/README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Compare an accepted call with a case blocked before execution. [notebook (in Brazilian Portuguese)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0007_agentes_tool_calling/notebooks/agentes_tool_calling.ipynb)

### How to verify the result

Compare a request for a duplicate invoice with a checkout error. The rules select policy lookup and ticket creation respectively. The test also rejects an argument of the wrong type before the plan can call a tool.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0007_agentes_tool_calling/article/ARTICLE.en.md#how-to-verify-the-result).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
