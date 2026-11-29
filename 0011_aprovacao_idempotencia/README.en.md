# pathbit-academy-ai

## 0011_aprovacao_idempotencia

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Year:** 2026\
**Article ID:** 0011\
**Author:** Eliel Sousa\
**Category:** Artificial Intelligence / Human approval and idempotency in agents

<a id="0011---human-approval-and-idempotency-in-agents"></a>

<a id="0011--human-approval-and-idempotency-in-agents"></a>

---

### Summary

Propose a support ticket, record a human decision, and safely retry execution against a local SQLite database.

---

### Technologies and Models Used

- `Python`, `SQLite`, `JupyterLab`

---

### Article Structure

- [Full article (PT-BR)](article/ARTICLE.md)
- [`src/`](src/) - Lab source code.
- [`notebooks/`](notebooks/) - Interactive notebook.

---

### How to Run

#### Prerequisites

<a id="required-software"></a>

Install [Python 3.10 or newer](https://www.python.org/downloads/). The terminal example uses the standard library SQLite module. A POSIX-compatible shell such as Bash or zsh provides `mktemp`.

#### Quick start

Run the commands from this lab directory.

```bash
database="$(mktemp -d)/agent.sqlite"
python3 src/main.py --base "$database" propor request-42 --titulo "Checkout unavailable" --prioridade alta
python3 src/main.py --base "$database" executar request-42
python3 src/main.py --base "$database" decidir request-42 aprovar --operador on-call
python3 src/main.py --base "$database" executar request-42
python3 src/main.py --base "$database" executar request-42
python3 src/main.py --base "$database" consultar request-42
```

The first execution should fail. After approval, the two attempts return the same `chamado` identifier. To inspect rejection, create a different proposal and use `decidir <request> rejeitar --operador on-call`. The CLI flags and output keys are in Portuguese.

#### Other ways to run it

To use the notebook, install the requirements in a virtual environment, then launch Jupyter.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter lab notebooks/aprovacao_idempotencia.ipynb
```

---

### What you will learn

1. Distinguish proposal, approval, and execution and verify that a retry returns the same ticket.

---

### Useful links

- [Full article (PT-BR)](article/ARTICLE.md) · [Source](src/main.py)
- [LinkedIn article (PT-BR)](article/ARTICLE_LINKEDIN.md) · [LinkedIn post (PT-BR)](article/POST_LINKEDIN.md)
- [Full article (PT-BR)](article/ARTICLE.md)
- [LinkedIn article (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [LinkedIn post (PT-BR)](article/POST_LINKEDIN.md)
- [Notebook (PT-BR)](notebooks/aprovacao_idempotencia.ipynb)
- [Repository](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
