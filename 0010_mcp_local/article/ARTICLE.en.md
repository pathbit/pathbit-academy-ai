# Local MCP tools with Ollama over stdio

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

Model Context Protocol standardizes interaction between a host, clients, and servers. This lab launches a local MCP support server as a subprocess and asks Ollama, reached separately over local HTTP, to select a tool. All support actions in the example are simulated.

## Required software

[Python 3.13 or 3.14](https://www.python.org/downloads/) · [Ollama](https://ollama.com/download)

[Lab setup and dependencies](../README.en.md)

## Understand the primitives and transports

MCP uses JSON-RPC. Tools expose operations, resources expose context identified by URIs, and prompts expose reusable templates. The demonstration exercises tools. After initializing the session, the client calls `tools/list` to obtain each tool’s name, description, and `inputSchema`. It uses newline-delimited JSON-RPC over the child process’s stdin and stdout. The 2025-11-25 specification also describes Streamable HTTP, the replacement for the older HTTP+SSE transport. Streamable HTTP can use SSE internally. [MCP transports](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports) · [MCP tools](https://modelcontextprotocol.io/specification/2025-11-25/server/tools)

## Validate the plan and the arguments

The client includes the discovered catalog in the planner prompt and requests a schema-constrained envelope from Ollama. It validates the envelope, checks the selected name against the discovered catalog, and validates the arguments against that tool’s schema before `call_tool`. The support server provides `buscar_politica`, `criar_ticket`, and `resumo_atendimento`. The planner uses a fixed tool enum and argument hints in addition to the discovered catalog. Extend both when adding a supported tool. The lab captures the tool result so it can be examined separately from the plan. In a deployed host, require authorization for an effect and handle tool errors before using the result. [Tool server](../src/mcp_server.py) · [Harness](../src/mcp_lab.py)

## Manage the child process explicitly

Stdio opens no MCP listening port. The child process runs with the permissions given to it by the host and can still access files or the network where permitted. Use a managed subprocess lifecycle and execution limits. Reserve stdout for protocol messages and send diagnostics to stderr. If developing a custom server and output is delayed, check whether the SDK flushes messages or the process needs unbuffered I/O. [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## Separate timing measurements and decision quality

The isolated 50-call stdio run measured p50 at 0.99 ms, p95 at 1.53 ms, and a mean of 1.08 ms. In the end-to-end fixture, mean MCP calls ranged from 4.7 to 7.5 ms and mean model planning from 1,764.4 to 2,213.3 ms. These measurements cover different work. All three model runs reached 100% structural validity on the fixture, while tool-selection accuracy ranged from 33.3% to 83.3%. [Isolated stdio measurements](../data/mcp_latencia_protocolo.json) · [Model and MCP results](../data/mcp_resumo.csv)

The per-scenario CSV records the chosen and expected tools, validation outcome, and timing. Full reproducibility also needs versioned model and input metadata handled under an appropriate privacy policy. Explore the two timing reports in the quick start and then test how a human decision can control a persistent effect. [Quick start](../README.en.md) · [Human approval and idempotency](../../0011_aprovacao_idempotencia/article/ARTICLE.en.md)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](../README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Separate the cost of an MCP call from model time. [notebook (in Brazilian Portuguese)](../notebooks/mcp_local.ipynb)

### How to verify the result

The tool must reject an invalid priority, and a JSON array must not become a plan. These tests check the input contract. Use option 2 to observe transport over pipes.

[Test source](../../tests/test_review_regressions.py) · [Test dependencies](../../tests/requirements.txt)

Run from the repository root.

```bash
python3 -m unittest discover -s tests -p test_review_regressions.py -k test_mcp_
```

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
