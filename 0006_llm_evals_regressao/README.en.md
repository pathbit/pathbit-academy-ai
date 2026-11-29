# pathbit-academy-ai

## 0006_llm_evals_regressao

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Year:** 2026\
**Article ID:** 0006\
**Author:** Eliel Sousa\
**Category:** Artificial Intelligence / LLM evaluations and regression gates

<a id="0006---llm-evaluations-and-regression-gates"></a>

<a id="0006--llm-evaluations-and-regression-gates"></a>

---

### Summary

Compare complete model-and-prompt candidates, inspect regressions on critical cases, and apply a release gate before deploying a change.

---

### Technologies and Models Used

- `Qwen/Qwen2.5-0.5B-Instruct`, `google/flan-t5-small`, `sentence-transformers`, `transformers`, `Jupyter`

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
python src/eval_runner.py --limit 3
```

Activate the environment in your shell. In PowerShell, use `.venv\Scripts\Activate.ps1` in place of `source .venv/bin/activate`.

The limit selects three cases for a smoke test. Use the full dataset to interpret the release gate. Keep `qwen_generico` in the selection because it is the baseline.

#### Other ways to run it

```bash
python src/eval_runner.py
python src/eval_runner.py --candidates 'qwen_generico,qwen_estruturado,flan_estruturado' --limit 3

python src/main.py
jupyter notebook notebooks/llm_evals_regressao.ipynb
```

---

### What you will learn

1. Distinguish aggregate improvement from a critical regression that blocks a release.

---

### Generated artifacts

Run in a working copy if you want to keep the versioned reference reports. The runner writes to `data/` beside the lab.

`geracoes_evals.csv`, `candidate_summary.csv`, `candidate_summary_by_category.csv`, `critical_cases.csv`, `regressoes_detectadas.csv`, `relatorio_evals.md`

Inspect individual answers and scores, ranking by candidate and category, critical cases, regressions, and the narrative report.

---

### Useful links

- [Full article (PT-BR)](article/ARTICLE.md) · [Source](src/eval_runner.py)
- [LinkedIn article (PT-BR)](article/ARTICLE_LINKEDIN.md) · [LinkedIn post (PT-BR)](article/POST_LINKEDIN.md)
- [Full article (PT-BR)](article/ARTICLE.md)
- [LinkedIn article (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [LinkedIn post (PT-BR)](article/POST_LINKEDIN.md)
- [Notebook (PT-BR)](notebooks/llm_evals_regressao.ipynb)
- [Repository](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
