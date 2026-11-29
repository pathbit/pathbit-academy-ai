# pathbit-academy-ai

## 0012_busca_hibrida

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Year:** 2026\
**Article ID:** 0012\
**Author:** Eliel Sousa\
**Category:** Artificial Intelligence / Hybrid retrieval for RAG

<a id="0012---hybrid-retrieval-for-rag"></a>

<a id="0012--hybrid-retrieval-for-rag"></a>

---

### Summary

Compare lexical retrieval, cosine similarity, and Reciprocal Rank Fusion using labeled queries.

---

### Technologies and Models Used

- `Python`, `Reciprocal Rank Fusion`, `JSON`, `JupyterLab`

---

### Article Structure

- [Full article (PT-BR)](article/ARTICLE.md)
- [`src/`](src/) - Lab source code.
- [`data/`](data/) - Input data for the lab.
- [`notebooks/`](notebooks/) - Interactive notebook.

---

### How to Run

#### Prerequisites

Use [Python 3.10+][python] and its standard library to run the CLI.

#### Quick start

Run these commands from this lab's directory. On Windows, use `py -3` in place of `python3`.

```bash
python3 src/main.py --top 2
python3 src/main.py --top 3
```

At `--top 2`, fusion retrieves both relevant documents for `redefinir senha`. For `protocolo RE42`, fusion retrieves one and vector retrieval finds both. Use `--top 3` to inspect the cutoff effect.

#### Notebook

The notebook uses the same data and CLI. To open it with JupyterLab, create a virtual environment and use that environment's Python.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyter lab notebooks/busca_hibrida.en.ipynb
```

On Windows, use `.venv\Scripts\python.exe` in place of `.venv/bin/python`.

---

### What you will learn

1. Use the ranking cutoff to see when fusion helps and when an individual ranker retrieves more evidence.

---

### Generated artifacts

[`data/`](data/) · Use the checks above to interpret the results from this run.

---

### Required prerequisites

The CLI uses Python 3.10+ and its standard library. The lab runs offline without credentials or model downloads. [Download Python](https://www.python.org/downloads/).

---

### Useful links

- [Notebook (PT-BR)](notebooks/busca_hibrida.ipynb)
- [Full article (PT-BR)](article/ARTICLE.md)
- [LinkedIn article (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [LinkedIn post (PT-BR)](article/POST_LINKEDIN.md)
- [Full article (PT-BR)](article/ARTICLE.md)
- [LinkedIn article (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [LinkedIn post (PT-BR)](article/POST_LINKEDIN.md)
- [Notebook (PT-BR)](notebooks/busca_hibrida.ipynb)
- [Repository](https://github.com/pathbit/pathbit-academy-ai)

[python]: https://www.python.org/downloads/

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
