# pathbit-academy-ai

## 0007_agentes_tool_calling

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Year:** 2026\
**Article ID:** 0007\
**Author:** Eliel Sousa\
**Category:** Artificial Intelligence / Agents and tool calling with local models

<a id="0007---agents-and-tool-calling-with-local-models"></a>

<a id="0007--agents-and-tool-calling-with-local-models"></a>

---

### Summary

Trace how input filtering, a business rule, a model planner, and an embedding-based router influence a mocked support workflow.

---

### Technologies and Models Used

- `Qwen/Qwen2.5-0.5B-Instruct`, `sentence-transformers`, `transformers`, `Jupyter`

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

The first run downloads public model weights from Hugging Face. Once the weights and dependencies are cached, inference can run locally without an external model API.

#### Quick start

Run the commands from this lab directory.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

python src/main.py --check
python src/agent_runner.py --limit 5
```

Activate the environment in your shell. In PowerShell, use `.venv\Scripts\Activate.ps1` in place of `source .venv/bin/activate`.

The limit selects the first five scenarios. Run the full dataset to see the other decision paths. Ticket creation is simulated locally.

#### Other ways to run it

```bash
python src/agent_runner.py

python src/main.py
jupyter notebook notebooks/agentes_tool_calling.ipynb
```

---

### What you will learn

1. Use the per-case trace to identify which stage made the decision and verify the resulting response.

---

### Generated artifacts

Run in a working copy if you want to keep the versioned reference reports. The runner writes to `data/` beside the lab.

`agent_runs.csv`, `agent_audit_log.jsonl`, `decision_summary.csv`, `retrieval_summary.csv`

Inspect the decision source, model plan, tool calls, and retrieval matches. Inputs are `cenarios.json`, `tool_registry.json`, and `knowledge_base.json` in the same directory.

---

### Useful links

- [Full article (PT-BR)](article/ARTICLE.md) · [Source](src/agent_runner.py)
- [LinkedIn article (PT-BR)](article/ARTICLE_LINKEDIN.md) · [LinkedIn post (PT-BR)](article/POST_LINKEDIN.md)
- [Full article (PT-BR)](article/ARTICLE.md)
- [LinkedIn article (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [LinkedIn post (PT-BR)](article/POST_LINKEDIN.md)
- [Notebook (PT-BR)](notebooks/agentes_tool_calling.ipynb)
- [Repository](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
