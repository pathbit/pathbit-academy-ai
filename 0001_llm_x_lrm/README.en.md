# pathbit-academy-ai

## 0001_llm_x_lrm

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Year:** 2025\
**Article ID:** 0001\
**Author:** Eliel Sousa\
**Category:** Artificial Intelligence / Language models and reasoning models in production

<a id="0001---language-models-and-reasoning-models-in-production"></a>

<a id="0001--language-models-and-reasoning-models-in-production"></a>

---

### Summary

Compare a direct model and a reasoning-tuned model on equivalent tasks, observing their answers and timing.

---

### Technologies and Models Used

- `Ollama`, `Groq`, `qwen2.5:0.5b`, `qwen2.5:1.5b`, `Jupyter`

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

For the local path, start [Ollama](../0008_llms_locais_ollama/README.en.md) and download `qwen2.5:0.5b` and `qwen2.5:1.5b`. For the cloud path, use your own [Groq API key](https://console.groq.com/keys) and check the [active models](https://console.groq.com/docs/models).

#### Quick start

Run this in the lab directory. The commands use a POSIX shell. On Windows, create the environment with `py -3 -m venv .venv` and use `.venv/Scripts/python.exe`. To set the local provider in PowerShell, use `$env:LAB_PROVIDER = "ollama"` before starting Python.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
LAB_PROVIDER=ollama .venv/bin/python src/main.py
```

---

### What you will learn

1. Relate the task to the model choice and interpret latency and output.

---

### Useful links

- [Article (PT-BR)](article/ARTICLE.md) · [Runnable notebook (Brazilian Portuguese)](notebooks/comparacao_llm_lrm.ipynb)
- [LinkedIn article (PT-BR)](article/ARTICLE_LINKEDIN.md) · [LinkedIn post (PT-BR)](article/POST_LINKEDIN.md)
- [Full article (PT-BR)](article/ARTICLE.md)
- [LinkedIn article (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [LinkedIn post (PT-BR)](article/POST_LINKEDIN.md)
- [Repository](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
