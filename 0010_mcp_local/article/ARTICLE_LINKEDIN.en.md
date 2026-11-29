# Measure MCP transport and model planning separately

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0010_mcp_local/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0010_mcp_local/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0010_mcp_local/article/ARTICLE_LINKEDIN.es.md)

This lab starts the MCP tool server as a child process and exchanges protocol messages over stdio. It discovers the tool schemas and validates the selected arguments before calling one.

The reference logs report an isolated 0.99 ms median across 50 stdio calls and separate model-planning times. Stdio avoids a listening port for the tool server. Isolation, permissions, and approvals belong to the host.

[Quick start](https://github.com/pathbit/pathbit-academy-ai/blob/master/0010_mcp_local/README.en.md) · [Full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0010_mcp_local/article/ARTICLE.en.md)

## Required software

[Python 3.13 or 3.14](https://www.python.org/downloads/) · [Ollama](https://ollama.com/download)

[Lab setup and dependencies](https://github.com/pathbit/pathbit-academy-ai/blob/master/0010_mcp_local/README.en.md)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](https://github.com/pathbit/pathbit-academy-ai/blob/master/0010_mcp_local/README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Separate the cost of an MCP call from model time. [notebook (in Brazilian Portuguese)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0010_mcp_local/notebooks/mcp_local.ipynb)

### How to verify the result

The tool must reject an invalid priority, and a JSON array must not become a plan. These tests check the input contract. Use option 2 to observe transport over pipes.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0010_mcp_local/article/ARTICLE.en.md#how-to-verify-the-result).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
