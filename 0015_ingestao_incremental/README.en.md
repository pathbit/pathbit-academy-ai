# pathbit-academy-ai

## 0015_ingestao_incremental

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Year:** 2026\
**Article ID:** 0015\
**Author:** Eliel Sousa\
**Category:** Artificial Intelligence / Incremental RAG ingestion

<a id="0015---incremental-rag-ingestion"></a>

<a id="0015--incremental-rag-ingestion"></a>

---

### Summary

Update a SQLite chunk index from complete snapshots. The first run loads the initial corpus. Subsequent runs show inserted, replaced, removed, and preserved documents.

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
python3 src/main.py --db index-demo.sqlite3
python3 src/main.py --db index-demo.sqlite3 --snapshot data/updated.json
python3 src/main.py --db index-demo.sqlite3 --snapshot data/updated.json
```

Start with a fresh `index-demo.sqlite3` file. The three runs write 4, 3, and 0 chunks respectively. Revision 2 ends with four active chunks. Use a different database filename to repeat the lab from revision 1.

---

### What you will learn

1. Verify that an update keeps intact entries and reflects source changes.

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
.venv/bin/python -m jupyter lab notebooks/ingestao_incremental.en.ipynb
```

On Windows, use `py -3` in the first command and `.venv/Scripts/python.exe` in the remaining commands.

---

### Useful links

- [Optional notebook](notebooks/ingestao_incremental.en.ipynb)
- [Full article](article/ARTICLE.en.md)
- [LinkedIn article](article/ARTICLE_LINKEDIN.en.md)
- [LinkedIn post](article/POST_LINKEDIN.en.md)
- [Repository](https://github.com/pathbit/pathbit-academy-ai)

[python]: https://www.python.org/downloads/

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
