# pathbit-academy-ai

## 0014_citacoes_verificaveis

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Year:** 2026\
**Article ID:** 0014\
**Author:** Eliel Sousa\
**Category:** Artificial Intelligence / Verifiable RAG citations

<a id="0014---verifiable-rag-citations"></a>

<a id="0014--verifiable-rag-citations"></a>

---

### Summary

Check source IDs and exact quotes against the supplied context and abstain when a citation fails.

---

### Technologies and Models Used

- `Python`, `JSON`, `JupyterLab`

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
python3 src/main.py --case valid
python3 src/main.py --case altered-quote
python3 src/main.py --case unknown-source
python3 src/main.py --case unsupported-claim
```

The four cases cover a verified citation, an altered quote, a missing source, and a claim without semantic support. The last passes the literal check. The article explains how the two checks differ.

#### Use the context from lab 0013

```bash
python3 ../0013_orcamento_contexto/src/main.py --bytes 245 --output context-report.json
python3 src/main.py --context-report context-report.json
python3 ../0013_orcamento_contexto/src/main.py --bytes 16 --output context-report.json
python3 src/main.py --context-report context-report.json
```

The first verification returns `citations_verified`. With the empty envelope, the second returns `abstained` with `unknown_source`. You can remove `context-report.json` after the exercise.

#### Notebook

The notebook uses the same data and CLI. To open it with JupyterLab, create a virtual environment and use that environment's Python.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyter lab notebooks/citacoes_verificaveis.en.ipynb
```

On Windows, use `.venv\Scripts\python.exe` in place of `.venv/bin/python`.

---

### What you will learn

1. Separate literal verification from semantic support and observe when the lab abstains.

---

### Generated artifacts

[`data/`](data/) · Use the checks above to interpret the results from this run.

---

### Required prerequisites

The CLI uses Python 3.10+ and its standard library. The lab runs offline without credentials or model downloads. [Download Python](https://www.python.org/downloads/).

---

### Useful links

- [Notebook (PT-BR)](notebooks/citacoes_verificaveis.ipynb)
- [Full article (PT-BR)](article/ARTICLE.md)
- [LinkedIn article (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [LinkedIn post (PT-BR)](article/POST_LINKEDIN.md)
- [Full article (PT-BR)](article/ARTICLE.md)
- [LinkedIn article (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [LinkedIn post (PT-BR)](article/POST_LINKEDIN.md)
- [Notebook (PT-BR)](notebooks/citacoes_verificaveis.ipynb)
- [Repository](https://github.com/pathbit/pathbit-academy-ai)

[python]: https://www.python.org/downloads/

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
