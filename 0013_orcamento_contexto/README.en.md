# pathbit-academy-ai

## 0013_orcamento_contexto

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Year:** 2026\
**Article ID:** 0013\
**Author:** Eliel Sousa\
**Category:** Artificial Intelligence / Context budgeting for RAG

<a id="0013---context-budgeting-for-rag"></a>

<a id="0013--context-budgeting-for-rag"></a>

---

### Summary

Select passages by relevance, cap each source, and check the size of the JSON that will be sent.

---

### Technologies and Models Used

- `Python`, `JSON`, `UTF-8`, `JupyterLab`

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
python3 src/main.py --bytes 245 --per-source 1
python3 src/main.py --bytes 120 --per-source 1
python3 src/main.py --bytes 245 --per-source 2
```

With 245 bytes and a quota of one per source, `context` takes 214 bytes and contains `refund-summary` and `refund-window`. With 120 bytes, only `refund-summary` fits. With 245 bytes and a quota of two, `refund-summary` and `refund-history` fit in 211 bytes. Check `skipped` to distinguish the source quota from the byte limit.

#### Notebook

The notebook uses the same data and CLI. To open it with JupyterLab, create a virtual environment and use that environment's Python.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyter lab notebooks/orcamento_contexto.en.ipynb
```

On Windows, use `.venv\Scripts\python.exe` in place of `.venv/bin/python`.

---

### What you will learn

1. Distinguish passages skipped by the per-source limit from those excluded by the byte limit.

---

### Generated artifacts

[`data/`](data/) · Use the checks above to interpret the results from this run.

---

### Required prerequisites

The CLI uses Python 3.10+ and its standard library. The lab runs offline without credentials or model downloads. [Download Python](https://www.python.org/downloads/).

---

### Useful links

- [Notebook (PT-BR)](notebooks/orcamento_contexto.ipynb)
- [Full article (PT-BR)](article/ARTICLE.md)
- [LinkedIn article (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [LinkedIn post (PT-BR)](article/POST_LINKEDIN.md)
- [Full article (PT-BR)](article/ARTICLE.md)
- [LinkedIn article (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [LinkedIn post (PT-BR)](article/POST_LINKEDIN.md)
- [Notebook (PT-BR)](notebooks/orcamento_contexto.ipynb)
- [Repository](https://github.com/pathbit/pathbit-academy-ai)

[python]: https://www.python.org/downloads/

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
