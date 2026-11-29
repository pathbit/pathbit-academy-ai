# pathbit-academy-ai

## 0002_embeddings_vetorizacao

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Year:** 2025\
**Article ID:** 0002\
**Author:** Eliel Sousa\
**Category:** Artificial Intelligence / Text embeddings, vector similarity and search

<a id="0002---text-embeddings-vector-similarity-and-search"></a>

<a id="0002--text-embeddings-vector-similarity-and-search"></a>

---

### Summary

Convert text to vectors, compare similarities, and see how representation affects semantic search.

---

### Technologies and Models Used

- `sentence-transformers`, `scikit-learn`, `Pandas`, `Matplotlib`, `Jupyter`

---

### Article Structure

- [Full article (PT-BR)](article/ARTICLE.md)
- [`src/`](src/) - Lab source code.
- [`notebooks/`](notebooks/) - Interactive notebook.

---

### How to Run

#### Prerequisites

<a id="required-software"></a>

Install [Python 3.13 or 3.14](https://www.python.org/downloads/) and the packages in the lab’s `requirements.txt`. Choose a Python version with compatible wheels for your operating system and architecture.

The first run needs access to the public weights on Hugging Face. The lab computes the embeddings on your machine.

#### Quick start

Run this in the lab directory. The commands use a POSIX shell. On Windows, create the environment with `py -3 -m venv .venv` and use `.venv/Scripts/python.exe`.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python src/main.py
```

---

### What you will learn

1. Interpret text distances and neighborhoods and recognize the limits of two-dimensional projections.

---

### Useful links

- [Article (PT-BR)](article/ARTICLE.md) · [Runnable notebook (Brazilian Portuguese)](notebooks/embeddings_vetorizacao.ipynb)
- [LinkedIn article (PT-BR)](article/ARTICLE_LINKEDIN.md) · [LinkedIn post (PT-BR)](article/POST_LINKEDIN.md)
- [Full article (PT-BR)](article/ARTICLE.md)
- [LinkedIn article (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [LinkedIn post (PT-BR)](article/POST_LINKEDIN.md)
- [Repository](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
