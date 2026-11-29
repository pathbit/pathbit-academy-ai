# pathbit-academy-ai

## 0016_regressao_recuperacao

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Year:** 2026\
**Article ID:** 0016\
**Author:** Eliel Sousa\
**Category:** Artificial Intelligence / RAG retrieval regressions

<a id="0016---rag-retrieval-regressions"></a>

<a id="0016--rag-retrieval-regressions"></a>

---

### Summary

Compare two rankings against the same judgment set. See how overall Recall@k and MRR@k can improve while a critical query group loses results.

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
python3 src/main.py --k 2
python3 src/main.py --k 4
```

At `k = 2`, both overall metrics rise from 0.50 to 0.75 and the decision is `hold`. At `k = 4`, recall for the urgent group returns to 1 in the candidate, but the first hit ranks third. Run the following commands separately to see exit code 1 for a regression and code 2 for invalid input.

```bash
python3 src/main.py --k 2 --enforce
python3 src/main.py --k 0
```

To see the exit code immediately after each command, use `echo $?` in Bash or Zsh and `$LASTEXITCODE` in PowerShell.

---

### What you will learn

1. Understand why better aggregate recall can coexist with a critical case that blocks a release.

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
.venv/bin/python -m jupyter lab notebooks/regressao_recuperacao.en.ipynb
```

On Windows, use `py -3` in the first command and `.venv/Scripts/python.exe` in the remaining commands.

---

### Useful links

- [Optional notebook](notebooks/regressao_recuperacao.en.ipynb)
- [Full article](article/ARTICLE.en.md)
- [LinkedIn article](article/ARTICLE_LINKEDIN.en.md)
- [LinkedIn post](article/POST_LINKEDIN.en.md)
- [Repository](https://github.com/pathbit/pathbit-academy-ai)

[python]: https://www.python.org/downloads/

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
