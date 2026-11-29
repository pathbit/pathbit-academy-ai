# pathbit-academy-ai

## 0003_rag_vector_database

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Year:** 2025\
**Article ID:** 0003\
**Author:** Eliel Sousa\
**Category:** Artificial Intelligence / Retrieval-augmented generation with a vector database

<a id="0003---retrieval-augmented-generation-with-a-vector-database"></a>

<a id="0003--retrieval-augmented-generation-with-a-vector-database"></a>

---

### Summary

Index documents in Chroma, retrieve relevant passages, and use the context to generate an answer.

---

### Technologies and Models Used

- `Chroma`, `sentence-transformers`, `Ollama`, `Groq`, `Jupyter`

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

Chroma is installed as a Python dependency. The first run downloads public embeddings weights. For local answer generation, start [Ollama](../0008_llms_locais_ollama/README.en.md) with `qwen2.5:0.5b`. The cloud generation path uses your own [Groq API key](https://console.groq.com/keys).

#### Quick start

Run this in the lab directory. The commands use a POSIX shell. On Windows, create the environment with `py -3 -m venv .venv` and use `.venv/Scripts/python.exe`. To set the local provider in PowerShell, use `$env:LAB_PROVIDER = "ollama"` before starting Python.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
LAB_PROVIDER=ollama .venv/bin/python src/main.py
```

---

### What you will learn

1. Separate retrieval errors from generation errors and inspect the passages used to answer.

---

### Useful links

- [Article (PT-BR)](article/ARTICLE.md) · [Runnable notebook (Brazilian Portuguese)](notebooks/rag_vector_database.ipynb)
- [LinkedIn article (PT-BR)](article/ARTICLE_LINKEDIN.md) · [LinkedIn post (PT-BR)](article/POST_LINKEDIN.md)
- [Full article (PT-BR)](article/ARTICLE.md)
- [LinkedIn article (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [LinkedIn post (PT-BR)](article/POST_LINKEDIN.md)
- [Repository](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
