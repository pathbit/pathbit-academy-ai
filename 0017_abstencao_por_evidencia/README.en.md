# pathbit-academy-ai

## 0017_abstencao_por_evidencia

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Year:** 2026\
**Article ID:** 0017\
**Author:** Eliel Sousa\
**Category:** Artificial Intelligence / RAG abstention when evidence is missing

<a id="0017---rag-abstention-when-evidence-is-missing"></a>

<a id="0017--rag-abstention-when-evidence-is-missing"></a>

---

### Summary

Decide whether the retrieved passages cover the required parts of a query. Compare coverage and false admissions across three thresholds using simulated cases.

---

### Technologies and Models Used

- `Python`, `JSON`, `JupyterLab`

---

### Article Structure

- [Full article](article/ARTICLE.en.md)
- [`src/`](src/) - Lab source code.
- [`data/`](data/) - Input data for the lab.
- [`notebooks/`](notebooks/) - Interactive notebook.

---

### How to Run

#### Prerequisites

Use [Python 3.10+][python] and its standard library to run the CLI.

#### Quick start

Run the commands from this lab's directory. On Windows, replace `python3` with `py -3`.

```bash
python3 src/main.py --min-score 0.6
python3 src/main.py --min-score 0.8
python3 src/main.py --min-score 0.95
```

In order, the rule admits 4, 3, and 0 of the 6 queries. Look for `outdated-policy` at 0.80 to see why a score threshold and topic coverage can still let an outdated source through.

---

### What you will learn

1. Interpret the diagnostic signals and distinguish when to answer or abstain.

---

### Generated artifacts

[`data/`](data/) · Use the checks above to interpret the results from this run.

---

### Required prerequisites

Use Python 3.13 or 3.14 for a new installation. The CLI also supports Python 3.10+. The lab uses the standard library and runs offline. [Download Python](https://www.python.org/downloads/).

---

### Optional notebook

Install JupyterLab in a virtual environment to open the notebook. The notebook runs the same code as the CLI. Installing JupyterLab requires connectivity. [Install JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/installation.html).

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyter lab notebooks/abstencao_por_evidencia.en.ipynb
```

On Windows, use `py -3` in the first command and `.venv/Scripts/python.exe` in the remaining commands.

---

### Useful links

- [Optional notebook](notebooks/abstencao_por_evidencia.en.ipynb)
- [Full article](article/ARTICLE.en.md)
- [LinkedIn article](article/ARTICLE_LINKEDIN.en.md)
- [LinkedIn post](article/POST_LINKEDIN.en.md)
- [Repository](https://github.com/pathbit/pathbit-academy-ai)

[python]: https://www.python.org/downloads/

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
