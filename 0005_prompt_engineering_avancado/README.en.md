# pathbit-academy-ai

## 0005_prompt_engineering_avancado

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Year:** 2026\
**Article ID:** 0005\
**Author:** Eliel Sousa\
**Category:** Artificial Intelligence / Prompt engineering with a comparative benchmark

<a id="0005---prompt-engineering-with-a-comparative-benchmark"></a>

<a id="0005--prompt-engineering-with-a-comparative-benchmark"></a>

---

### Summary

Compare four prompting strategies across the same cases and two models to measure the gain from instructions.

---

### Technologies and Models Used

- `Qwen/Qwen2.5-0.5B-Instruct`, `google/flan-t5-small`, `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, `transformers`, `Jupyter`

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

Install [Python 3.13 or 3.14](https://www.python.org/downloads/) and the packages in the lab’s `requirements.txt`. Choose a Python version with compatible wheels for your operating system and architecture.

The first run needs access to the public Qwen, FLAN and embedding weights on Hugging Face. Inference and scoring run locally, and the CLI writes CSV reports.

#### Quick start

Run this in the lab directory. The commands use a POSIX shell. On Windows, create the environment with `py -3 -m venv .venv` and use `.venv/Scripts/python.exe`.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python src/prompt_benchmark.py --limit 2
```

#### Check the result

For each model that ran, check for `base`, `estruturado`, `few_shot`, and `checklist` in the results CSV. The delta report compares each strategy with `base`. Model runs can produce different scores.

---

### What you will learn

1. Compare prompting strategies and models on the same dataset.
2. Distinguish a semantically acceptable answer from one that works in the intended workflow.
3. Read per-case scores and absolute and percentage changes against `base`.
4. Decide when clearer instructions may help and when the problem calls for retrieval or fine-tuning.

---

### Generated artifacts

- [`benchmark_case_breakdown.csv`](data/benchmark_case_breakdown.csv)
- [`benchmark_deltas.csv`](data/benchmark_deltas.csv)
- [`benchmark_relatorio.md`](data/benchmark_relatorio.md)
- [`benchmark_resultados.csv`](data/benchmark_resultados.csv)
- [`benchmark_resumo.csv`](data/benchmark_resumo.csv)

---

### Useful links

- [Article (PT-BR)](article/ARTICLE.md) · [Runnable notebook (Brazilian Portuguese)](notebooks/prompt_engineering_avancado.ipynb)
- [LinkedIn article (PT-BR)](article/ARTICLE_LINKEDIN.md) · [LinkedIn post (PT-BR)](article/POST_LINKEDIN.md)
- [Full article (PT-BR)](article/ARTICLE.md)
- [LinkedIn article (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [LinkedIn post (PT-BR)](article/POST_LINKEDIN.md)
- [Repository](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
