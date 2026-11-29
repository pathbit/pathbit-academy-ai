# pathbit-academy-ai

## 0010_mcp_local

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Year:** 2026\
**Article ID:** 0010\
**Author:** Eliel Sousa\
**Category:** Artificial Intelligence / Local MCP tools with Ollama over stdio

<a id="0010---local-mcp-tools-with-ollama-over-stdio"></a>

<a id="0010--local-mcp-tools-with-ollama-over-stdio"></a>

---

### Summary

Discover a local tool catalog at run time, validate the plan and arguments, and measure planner latency separately from MCP calls.

---

### Technologies and Models Used

- `MCP Python SDK`, `stdio`, `Ollama`, `jsonschema`, `Jupyter`

---

### Article Structure

- [Full article (PT-BR)](article/ARTICLE.md)
- [`src/`](src/) - Lab source code.
- [`data/`](data/) - Input data for the lab.
- [`notebooks/`](notebooks/) - Interactive notebook.

---

### How to Run

#### Prerequisites

<a id="required-software"></a>

Install [Python 3.13 or 3.14](https://www.python.org/downloads/). The machine needs compatible wheels for its platform and architecture and internet access to install dependencies.

Install [Docker with Compose v2](https://docs.docker.com/compose/install/) for the commands below. Alternatively, start a [native Ollama installation](https://ollama.com/download) and run the same `ollama pull` commands directly on the host. Internet access is used for the initial image and model downloads.

#### Quick start

Run the commands from this lab directory.

The shared Compose file binds Ollama to `127.0.0.1` and sets `OLLAMA_NO_CLOUD=1`. For a native installation, configure that setting before starting the server to disable cloud features. [Ollama FAQ](https://docs.ollama.com/faq#how-do-i-disable-ollamas-cloud-features)

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

docker compose -f ../0008_llms_locais_ollama/docker-compose.yml up -d
docker exec pathbit-ollama ollama pull qwen2.5:0.5b
docker exec pathbit-ollama ollama pull qwen2.5:1.5b
docker exec pathbit-ollama ollama pull llama3.2:1b

python src/main.py --check
run_dir="$(mktemp -d)"
python src/mcp_lab.py --output-dir "$run_dir" --repeat 2
```

Activate the environment in your shell. In PowerShell, use `.venv\Scripts\Activate.ps1` in place of `source .venv/bin/activate`.

The harness runs the support-tool server as a child process. It measures an isolated set of 50 stdio calls and then records tool selection and timing for the model scenarios.

#### Other ways to run it

```bash
run_dir="$(mktemp -d)"
python src/mcp_lab.py --output-dir "$run_dir" --models qwen2.5:0.5b --base-url http://127.0.0.1:11434

python src/main.py
```

Use `--base-url` to point the runner at another Ollama server. Set `OLLAMA_BASE_URL` before starting Jupyter to use the same endpoint in the notebook.

---

### What you will learn

1. Separate discovery, argument validation, planning, and tool execution.

---

### Generated artifacts

The commands write this run to the temporary directory created by `mktemp -d`. Choose a new directory for each run you want to compare. The module’s `data/` folder holds the reference run.

`catalogo_tools.json`, `mcp_latencia_protocolo.json`, `mcp_resultados.csv`, `mcp_resumo.csv`, `mcp_relatorio.md`, `mcp_comparativo.png`

Compare the tool catalog, protocol measurements, detailed decisions, and aggregate results. The timings describe the reference run.

---

### Useful links

- [Full article (PT-BR)](article/ARTICLE.md) · [Source](src/mcp_lab.py)
- [LinkedIn article (PT-BR)](article/ARTICLE_LINKEDIN.md) · [LinkedIn post (PT-BR)](article/POST_LINKEDIN.md)
- [Full article (PT-BR)](article/ARTICLE.md)
- [LinkedIn article (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [LinkedIn post (PT-BR)](article/POST_LINKEDIN.md)
- [Notebook (PT-BR)](notebooks/mcp_local.ipynb)
- [Repository](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
