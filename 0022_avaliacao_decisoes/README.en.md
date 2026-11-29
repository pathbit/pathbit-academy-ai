# pathbit-academy-ai

## 0022_avaliacao_decisoes · Evaluating decision models

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Year** 2026 · **Article ID** 0022 · **Author** Eliel Sousa · **Category** Artificial Intelligence / Evaluation and operations

### Overview

Measure coverage, incorrect routes, critical errors, and decision stability.

### Technologies and Models

Python and its standard library. Synthetic reports provide a deterministic test, and the evaluator also reads model reports from module 0021.

### Article Structure

- `article/` · Article and social posts.
- `assets/` · Article figures.
- `data/` · Held-out cases and synthetic reports.
- `src/` · Routing evaluator.

### How to Run

#### Prerequisites

Use [Python 3.10+](https://www.python.org/downloads/). The quick tests use the standard library. Run the commands from the repository root. On Windows, use `py -3` instead of `python3`.

#### Quick test

```bash
python3 0022_avaliacao_decisoes/src/evaluate.py
python3 0022_avaliacao_decisoes/src/evaluate.py --threshold 0.85
```

In the synthetic example, 0.70 automates six cases and produces three errors. At 0.85, three cases are automatic and one error remains.

To assess a model, run the [0021 example](../0021_decisoes_tipadas/README.en.md) with `--dataset 0022_avaliacao_decisoes/data/holdout.json`. Save its output in a temporary directory and pass it to the evaluator with `--report PATH`.


The [Show-Me-The-Code section in Portuguese](article/ARTICLE.md#show-me-the-code) runs two live Laya evaluations in Portuguese and two Kev evaluations in English. Each pair reverses the choice order.

### What You Will Learn

Compare errors and coverage as you adjust the threshold, identify critical errors, and repeat the evaluation with the choices in reverse order.

### Generated Output

The evaluator writes a JSON summary. When you set error and coverage limits, its exit status signals whether automation should be held.

### Useful Links

- [Article in Brazilian Portuguese](article/ARTICLE.md)
- [LinkedIn article in Brazilian Portuguese](article/ARTICLE_LINKEDIN.md)
- [LinkedIn post in Brazilian Portuguese](article/POST_LINKEDIN.md)
- [pathbit-academy-ai](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
