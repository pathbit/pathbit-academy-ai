# pathbit-academy-ai

## 0021_decisoes_tipadas · Decision models for support routing

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Year** 2026 · **Article ID** 0021 · **Author** Eliel Sousa · **Category** Artificial Intelligence / Typed decisions

### Overview

Route six fictional support tickets with a local rule and try the same question with Laya, Jev, or Kev.

### Technologies and Models

Python and its standard library. Laya 0.5.6 for local inference, the TypeSafe API for Jev, and a local server for Kev.

### Article Structure

- `article/` · Article and social posts.
- `assets/` · Article figures.
- `data/` · Fictional tickets, expected routes, and routing criteria.
- `src/` · Ticket routing runner.

### How to Run

#### Prerequisites

Use [Python 3.10+](https://www.python.org/downloads/). The quick tests use the standard library. Run the commands from the repository root. On Windows, use `py -3` instead of `python3`.

#### Quick test

```bash
python3 0021_decisoes_tipadas/src/route_tickets.py --case negation
python3 0021_decisoes_tipadas/src/route_tickets.py --case mixed
```

The rule sends `negation` to `billing`. The expected queue is `technical`. The `mixed` case goes to `review`.

Laya downloads its multilingual checkpoint on the first run. Set `TYPESAFE_API_KEY` in the environment for Jev. For Kev, start the model card server on loopback port 8008. The Kev command uses an English sample. Start with fictional tickets.

Use [uv](https://docs.astral.sh/uv/getting-started/installation/) and Bash or Zsh to prepare the Laya environment.

```bash
uv venv --python "$(command -v python3)" .venv
uv pip install --python .venv/bin/python 'laya==0.5.6'
export LAYA_REVISION=ad9acb9735027bc4eabc1dfb2a15d58bfec0c772
.venv/bin/python 0021_decisoes_tipadas/src/route_tickets.py --backend laya --case negation --require-inference
python3 0021_decisoes_tipadas/src/route_tickets.py --backend jev --case negation --require-inference
python3 0021_decisoes_tipadas/src/route_tickets.py --backend kev --language en \
  --dataset 0021_decisoes_tipadas/data/tickets.en.json --case negation --require-inference
```

[Laya](https://github.com/NandhaKishorM/laya) · [Jev](https://docs.typesafe.ai/primitives/choice) · [Kev-0.8B](https://github.com/jaredpalmer/kev/blob/main/docs/model-cards/kev-0.8b.md)

### What You Will Learn

Define typed choices, compare a rule against a model, and distinguish the proposed queue from the route accepted by policy.

### Generated Output

Each run writes a JSON report with a decision per ticket. Redirect the output to a temporary directory to compare runs.

### Useful Links

- [Article in Brazilian Portuguese](article/ARTICLE.md)
- [LinkedIn article in Brazilian Portuguese](article/ARTICLE_LINKEDIN.md)
- [LinkedIn post in Brazilian Portuguese](article/POST_LINKEDIN.md)
- [pathbit-academy-ai](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
