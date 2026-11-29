# pathbit-academy-ai

## 0019_recuperacao_por_escopo

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Year:** 2026\
**Article ID:** 0019\
**Author:** Eliel Sousa\
**Category:** Artificial Intelligence / Scope-aware evidence retrieval

<a id="0019---scope-aware-evidence-retrieval"></a>

---

### Summary

Two teams use the same catalog. The best-scoring match belongs to the wrong team. Once the generator has received that passage, hiding its title in the interface comes too late.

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
python3 src/main.py --principal north-support
python3 src/main.py --principal south-support
python3 src/main.py --principal north-guest
```

`north-support` receives `north-policy` and `north-guide` despite the excluded passages’ higher scores. `south-support` receives `south-policy`. `north-guest` receives `no_evidence`.

#### How to verify the result

Try `--top 1`. The best authorized passage must still appear. A filter applied after the cutoff could drop it. Check that the guest output also has an empty list.

Run from the repository root.

```bash
python3 -m unittest discover -s tests -p test_evidence_delivery.py -k scope
```

---

### What you will learn

1. Compare query results as the allowed context changes.

---

### Generated artifacts

[`data/`](data/) · Use the checks above to interpret the results from this run.

---

### Optional notebook

The notebook calls the same CLI and checks each result. Install [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/installation.html) in a `.venv` and open the linked file.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyter lab notebooks/recuperacao_por_escopo.en.ipynb
```

In PowerShell, use `.venv/Scripts/python.exe`.

---

### Useful links

- [Full article](article/ARTICLE.en.md) · [Lab source](src/main.py) · [Optional notebook](notebooks/recuperacao_por_escopo.en.ipynb) · [LinkedIn article](article/ARTICLE_LINKEDIN.en.md) · [LinkedIn post](article/POST_LINKEDIN.en.md)
- [Repository](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
