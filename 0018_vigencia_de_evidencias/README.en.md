# pathbit-academy-ai

## 0018_vigencia_de_evidencias

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Year:** 2026\
**Article ID:** 0018\
**Author:** Eliel Sousa\
**Category:** Artificial Intelligence / Evidence validity in RAG

<a id="0018---evidence-validity-in-rag"></a>

---

### Summary

A refund policy allowed 14 days until June. In July, the period became 30 days. Retrieving both versions and asking the model to choose hands it a business rule that can be applied before context assembly.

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

<a id="required-software"></a>

Install [Python 3.10 or later](https://www.python.org/downloads/). The CLI uses the standard library and works offline. On Windows, use `py -3` instead of `python3`.

#### Quick start

Run from the lab directory.

```bash
python3 src/main.py --as-of 2026-06-30
python3 src/main.py --as-of 2026-07-01
python3 src/main.py --as-of 2025-12-31
```

June 30 returns `refund-v1`. July 1 returns `refund-v2`. A date before the revisions returns an empty `evidence` list.

#### How to verify the result

The test moves the earlier revision’s end to July 2. The selector must exit with code 2 and leave standard output empty. A service with hour-level precision should use timezone-aware instants and define how it obtains the reference date.

Run from the repository root.

```bash
python3 -m unittest discover -s tests -p test_evidence_delivery.py -k temporal
```

---

### What you will learn

1. Identify a relevant passage whose validity has expired and observe the lab decision.

---

### Generated artifacts

[`data/`](data/) · Use the checks above to interpret the results from this run.

---

### Optional notebook

The notebook calls the same CLI and checks each result. Install [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/installation.html) in a `.venv` and open the linked file.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyter lab notebooks/vigencia_de_evidencias.en.ipynb
```

In PowerShell, use `.venv/Scripts/python.exe`.

---

### Useful links

- [Full article](article/ARTICLE.en.md) · [Lab source](src/main.py) · [Optional notebook](notebooks/vigencia_de_evidencias.en.ipynb) · [LinkedIn article](article/ARTICLE_LINKEDIN.en.md) · [LinkedIn post](article/POST_LINKEDIN.en.md)
- [Repository](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
