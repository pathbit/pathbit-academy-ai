# pathbit-academy-ai

## 0020_gate_de_respostas_rag

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Year:** 2026\
**Article ID:** 0020\
**Author:** Eliel Sousa\
**Category:** Artificial Intelligence / Release gates for RAG answers

<a id="0020---release-gates-for-rag-answers"></a>

---

### Summary

A candidate answers quickly and still cites an expired policy. Another answers a question whose source the team cannot read. A release check has to hold both cases and expose results that were never recorded.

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
python3 src/main.py
```

The failure cases below intentionally return exit code 1.

```bash
python3 src/main.py --candidate data/candidate-hold.json
```

The default candidate passes 3 of 3. The second returns `hold`. The report flags a stale revision, an incorrect decision with an out-of-scope source, and a missing result.

#### How to verify the result

Try a candidate that omits a case and another with a duplicate ID. The first holds the release for missing evidence. The second is rejected as invalid input. These results measure the decision and source contract.

Run from the repository root.

```bash
python3 -m unittest discover -s tests -p test_evidence_delivery.py -k release
```

---

### What you will learn

1. Interpret the release decision from per-case evidence and regression severity.

---

### Generated artifacts

[`data/`](data/) · Use the checks above to interpret the results from this run.

---

### Optional notebook

The notebook calls the same CLI and checks each result. Install [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/installation.html) in a `.venv` and open the linked file.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyter lab notebooks/gate_de_respostas_rag.en.ipynb
```

In PowerShell, use `.venv/Scripts/python.exe`.

---

### Useful links

- [Full article](article/ARTICLE.en.md) · [Lab source](src/main.py) · [Optional notebook](notebooks/gate_de_respostas_rag.en.ipynb) · [LinkedIn article](article/ARTICLE_LINKEDIN.en.md) · [LinkedIn post](article/POST_LINKEDIN.en.md)
- [Repository](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
