# pathbit-academy-ai

## 0009_saida_estruturada

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Year:** 2026\
**Article ID:** 0009\
**Author:** Eliel Sousa\
**Category:** Artificial Intelligence / Structured output with local LLMs

<a id="0009---structured-output-with-local-llms"></a>

<a id="0009--structured-output-with-local-llms"></a>

---

### Summary

Compare free text, JSON mode, and schema-constrained output. Measure parsing, schema compliance, business accuracy, and the separate embedding routing baseline.

---

### Technologies and Models Used

- `Ollama`, `Docker Compose`, `JSON Schema`, `jsonschema`, `Jupyter`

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
docker exec pathbit-ollama ollama pull nomic-embed-text

python src/main.py --check
run_dir="$(mktemp -d)"
python src/structured_lab.py --output-dir "$run_dir" --repeat 2
```

Activate the environment in your shell. In PowerShell, use `.venv\Scripts\Activate.ps1` in place of `source .venv/bin/activate`.

Read the per-call results and compare compliance with semantic accuracy. The historical `system_one_comparativo.json` file records the local embedding baseline.

#### Other ways to run it

```bash
run_dir="$(mktemp -d)"
python src/structured_lab.py --output-dir "$run_dir"
python src/structured_lab.py --output-dir "$run_dir" --models qwen2.5:0.5b --base-url http://127.0.0.1:11434

python src/main.py
jupyter notebook notebooks/saida_estruturada.ipynb
```

Use `--base-url` to point the runner at another Ollama server. Set `OLLAMA_BASE_URL` before starting Jupyter to use the same endpoint in the notebook.

---

### What you will learn

1. Distinguish valid JSON, schema compliance, and business correctness.

---

### Generated artifacts

The commands write this run to the temporary directory created by `mktemp -d`. Choose a new directory for each run you want to compare. The module’s `data/` folder holds the reference run.

`structured_resultados.csv`, `structured_resumo.csv`, `structured_resumo_modelo.csv`, `system_one_comparativo.json`, `structured_relatorio.md`, `structured_comparativo.png`

The reports also capture latency and token counts by mode and model.

---

### Useful links

- [Full article (PT-BR)](article/ARTICLE.md) · [Source](src/structured_lab.py)
- [LinkedIn article (PT-BR)](article/ARTICLE_LINKEDIN.md) · [LinkedIn post (PT-BR)](article/POST_LINKEDIN.md)
- [Full article (PT-BR)](article/ARTICLE.md)
- [LinkedIn article (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [LinkedIn post (PT-BR)](article/POST_LINKEDIN.md)
- [Notebook (PT-BR)](notebooks/saida_estruturada.ipynb)
- [Repository](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
