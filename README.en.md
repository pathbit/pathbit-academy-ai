# 🚀 Pathbit Academy AI

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

Practical articles on artificial intelligence from Pathbit.

## Quick start

Download and extract the repository or clone it with Git. Run this command from its root. On Windows, use `py -3` in place of `python3`. [Download the repository](https://github.com/pathbit/pathbit-academy-ai/archive/refs/heads/master.zip) · [Download Git](https://git-scm.com/downloads/)

Install [Python 3.10 or later](https://www.python.org/downloads/) for this exercise.

```bash
python3 --version
python3 0016_regressao_recuperacao/src/main.py --k 2
```

The expected JSON decision is `"hold"`. Overall recall rises from `0.5` to `0.75`, but recall for the `urgent` group drops from `1.0` to `0.0`. [Lab 0016](0016_regressao_recuperacao/README.en.md)

## Required prerequisites

- **Python.** Install Python 3.13 or 3.14 for the collection. The CLI exercises 0012–0020 also work with Python 3.10+ and run with the standard library. [Download Python](https://www.python.org/downloads/)
- **Per lab.** Check the lab README for packages, models, and credentials. Install Python packages in a separate `.venv` when the README lists them. [Virtual environments](https://docs.python.org/3/library/venv.html)
- **Inference options.** Some older labs offer Ollama locally or Groq Cloud. The offline exercises 0011–0020 require no inference service. [Download Ollama](https://ollama.com/download) · [Groq Console](https://console.groq.com/keys)

## 📚 Available articles

| Article | Year | Topic | Run locally |
| --- | --- | --- | --- |
| [0001 - LLM vs. LRM](0001_llm_x_lrm/article/ARTICLE.en.md) | 2025 | Language and reasoning models. Compare latency, output quality, and trade-offs in model selection. | [Quick start](0001_llm_x_lrm/README.en.md) |
| [0002 - Embeddings and vectorization](0002_embeddings_vetorizacao/article/ARTICLE.en.md) | 2025 | Text representation. Compare vector representations and measure similarity between texts. | [Quick start](0002_embeddings_vetorizacao/README.en.md) |
| [0003 - RAG and vector databases](0003_rag_vector_database/article/ARTICLE.en.md) | 2025 | Retrieval-augmented generation. Build a retrieval pipeline and inspect the effect of segmentation and retrieval on the evidence presented to a model. | [Quick start](0003_rag_vector_database/README.en.md) |
| [0004 - RAG vs. fine-tuning](0004_rag_vs_finetuning/article/ARTICLE.en.md) | 2025 | Architecture choices. Compare retrieval for access to reference material and LoRA training for adapting behavior. | [Quick start](0004_rag_vs_finetuning/README.en.md) |
| [0005 - Advanced prompt engineering](0005_prompt_engineering_avancado/article/ARTICLE.en.md) | 2026 | Prompt design and evaluation. Compare Qwen and FLAN across prompt strategies and measure structural and semantic quality. | [Quick start](0005_prompt_engineering_avancado/README.en.md) |
| [0006 - LLM evals and regression tests](0006_llm_evals_regressao/article/ARTICLE.en.md) | 2026 | LLM evaluation. Evaluate complete deployment candidates, weight critical cases, and identify per-case regressions before release. | [Quick start](0006_llm_evals_regressao/README.en.md) |
| [0007 - Agents and tool calling](0007_agentes_tool_calling/article/ARTICLE.en.md) | 2026 | Agents. Explore a local planner with a JSON contract, business rules, semantic routing, and an audit trail. | [Quick start](0007_agentes_tool_calling/README.en.md) |
| [0008 - Local LLMs with Ollama](0008_llms_locais_ollama/article/ARTICLE.en.md) | 2026 | Local inference. Run models locally after downloading them and review elapsed time, throughput, and output structure. | [Quick start](0008_llms_locais_ollama/README.en.md) |
| [0009 - Structured output](0009_saida_estruturada/article/ARTICLE.en.md) | 2026 | Output contracts. Compare free-text generation, JSON mode, and JSON Schema-guided generation with measured local examples. | [Quick start](0009_saida_estruturada/README.en.md) |
| [0010 - Local MCP](0010_mcp_local/article/ARTICLE.en.md) | 2026 | Model Context Protocol. Discover tools and call them over stdio with Ollama. Measure protocol overhead and examine process isolation. | [Quick start](0010_mcp_local/README.en.md) |
| [0011 - Human approval and idempotency](0011_aprovacao_idempotencia/article/ARTICLE.en.md) | 2026 | Agent operations. Use SQLite to record human decisions and return the same ticket when an approved action is retried. | [Quick start](0011_aprovacao_idempotencia/README.en.md) |
| [0012 - Hybrid search in RAG](0012_busca_hibrida/article/ARTICLE.en.md) | 2026 | Information retrieval. Compare lexical search, cosine similarity, and Reciprocal Rank Fusion. Inspect a case where fusion reduces recall. | [Quick start](0012_busca_hibrida/README.en.md) |
| [0013 - Context budgeting for RAG](0013_orcamento_contexto/article/ARTICLE.en.md) | 2026 | Context engineering. Pack passages by relevance and source limits. Measure the delivered JSON in UTF-8 bytes. | [Quick start](0013_orcamento_contexto/README.en.md) |
| [0014 - Verifiable citations in RAG](0014_citacoes_verificaveis/article/ARTICLE.en.md) | 2026 | Evidence verification. Check source IDs and exact quotes against delivered context. Explore why literal provenance and semantic support require separate checks. | [Quick start](0014_citacoes_verificaveis/README.en.md) |
| [0015 - Incremental RAG ingestion](0015_ingestao_incremental/article/ARTICLE.en.md) | 2026 | Document ingestion. Apply SQLite snapshots in revision order, remove stale chunks, and verify that a retry writes zero chunks. | [Quick start](0015_ingestao_incremental/README.en.md) |
| [0016 - RAG retrieval regressions](0016_regressao_recuperacao/article/ARTICLE.en.md) | 2026 | Retrieval evaluation. Compare Recall@k and MRR@k by query group. Reproduce a regression that better global averages hide. | [Quick start](0016_regressao_recuperacao/README.en.md) |
| [0017 - RAG abstention when evidence is missing](0017_abstencao_por_evidencia/article/ARTICLE.en.md) | 2026 | Evidence coverage. Require evidence for each part of a question before generation. Compare coverage and false admissions across thresholds. | [Quick start](0017_abstencao_por_evidencia/README.en.md) |
| [0018 - Evidence validity in RAG](0018_vigencia_de_evidencias/article/ARTICLE.en.md) | 2026 | Look up the same policy on two dates and see which revision covers each inquiry. | [Quick start](0018_vigencia_de_evidencias/README.en.md) |
| [0019 - Scope-aware evidence retrieval](0019_recuperacao_por_escopo/article/ARTICLE.en.md) | 2026 | Filter by tenant and group before ranking and verify that an out-of-scope document never occupies a top-k slot. | [Quick start](0019_recuperacao_por_escopo/README.en.md) |
| [0020 - Release gates for RAG answers](0020_gate_de_respostas_rag/article/ARTICLE.en.md) | 2026 | Check whether a candidate preserves decisions and valid sources before releasing the change. | [Quick start](0020_gate_de_respostas_rag/README.en.md) |
| [0021 - Decision models for support](0021_decisoes_tipadas/article/ARTICLE.md) | 2026 | Rule baseline, typed choices, and review with Laya, Jev, or Kev. Article in Brazilian Portuguese. | [Quick start](0021_decisoes_tipadas/README.en.md) |
| [0022 - Evaluating decision models](0022_avaliacao_decisoes/article/ARTICLE.md) | 2026 | Automatic coverage, critical routing errors, and paired option-order tests. Article in Brazilian Portuguese. | [Quick start](0022_avaliacao_decisoes/README.en.md) |

## 📖 Documentation

- [Google Colab import error](docs/SOLUCAO_ERRO_COLAB.en.md)
- [Groq client and proxy compatibility](docs/SOLUCAO_ERRO_GROQ.en.md)
- [Package version history](docs/ATUALIZACOES_VERSOES.en.md)

## Regression tests

From the repository root, prepare an environment and run the suite. No model downloads or inference API calls are required.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r tests/requirements.txt
.venv/bin/python -m unittest discover -s tests
```

The last line should be `OK`. In PowerShell, use `py -3` in the first command and `.venv/Scripts/python.exe` in the other commands.

## Article layout

Each numbered directory is a lab. The `README.md`, `README.en.md`, and `README.es.md` files describe requirements and how to run it. The `article/` folder contains the article and publication formats. Sample code lives in `src/`. Labs can also include `data/`, `notebooks/`, `assets/`, and a `requirements.txt`.

## Coding agent setup

Use Node.js 24 or later with npm to recreate the agent setup after cloning the repository. [Download Node.js](https://nodejs.org/en/download).

```console
node .pbai4devs/scripts/sincronizar-agentes/SCRIPT.mjs
node .pbai4devs/scripts/sincronizar-agentes/SCRIPT.mjs --check
```

The selection is stored in `.pbai4devs/project.json`. The second command checks whether the local agent files are up to date.

---

## Contributing and Branch Protection

1. [Create a fork on GitHub](https://docs.github.com/en/pull-requests/how-tos/work-with-forks/fork-a-repo) and clone it. Enable the local hook with `git config --local core.hooksPath .githooks`.
2. Add a numbered lab directory following the layout above.
3. Add the article to all three root catalogs.
4. Run the applicable checks and open a pull request from your fork into `master` for review.

Check the history from the clone root with `make valida-consistencia` or `python3 .githooks/commit-msg --check-history`. In PowerShell, use `py -3` in the second command.

For an error report or topic proposal, [open an issue](https://github.com/pathbit/pathbit-academy-ai/issues).

## 📄 License

Distributed under the MIT License. [Full license text](LICENSE)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
