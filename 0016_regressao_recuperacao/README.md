# pathbit-academy-ai

## 0016_regressao_recuperacao

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Ano:** 2026\
**ID do Artigo:** 0016\
**Autor:** Eliel Sousa\
**Categoria:** Inteligência Artificial / Regressões de recuperação em RAG

<a id="0016---regressões-de-recuperação-em-rag"></a>

<a id="0016--regressões-de-recuperação-em-rag"></a>

---

### Resumo

Compare dois rankings com o mesmo gabarito. Veja como Recall@k e MRR@k podem melhorar na média enquanto um grupo crítico perde resultados.

---

### Tecnologias e Modelos Utilizados

- `Python`, `JSON`, `JupyterLab`

---

### Estrutura do Artigo

- [Artigo completo](article/ARTICLE.md)
- [`src/`](src/) - Código do exercício.
- [`data/`](data/) - Dados usados no exercício.
- [`notebooks/`](notebooks/) - Notebook interativo.

---

### Como Executar

#### Pré-requisitos

<a id="pré-requisitos-obrigatórios"></a>

Use Python 3.13 ou 3.14 para uma instalação nova. A CLI também é compatível com Python 3.10+. O laboratório usa a biblioteca padrão e roda offline. [Baixar Python](https://www.python.org/downloads/).

#### Início rápido

Na pasta deste laboratório, execute os comandos. No Windows, use `py -3` no lugar de `python3`.

```bash
python3 src/main.py --k 2
python3 src/main.py --k 4
```

Com `k = 2`, as duas médias sobem de 0,50 para 0,75 e a decisão é `hold`. Em `k = 4`, o recall do grupo urgente volta a 1 no candidato, mas o primeiro acerto aparece só na terceira posição. Rode os comandos abaixo individualmente para ver o código de saída 1 para regressão e 2 para entrada inválida.

```bash
python3 src/main.py --k 2 --enforce
python3 src/main.py --k 0
```

Para consultar o código de saída logo após cada comando, use `echo $?` em Bash ou Zsh e `$LASTEXITCODE` no PowerShell.

#### Notebook opcional

Para abrir o notebook, instale o JupyterLab em um ambiente virtual. O notebook executa o mesmo código da CLI. A instalação do JupyterLab requer conexão. [Instalação do JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/installation.html).

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyter lab notebooks/regressao_recuperacao.ipynb
```

No Windows, use `py -3` no primeiro comando e `.venv/Scripts/python.exe` nos demais.

---

### O que você vai aprender

1. Entender por que a melhora do recall agregado pode coexistir com um caso crítico que bloqueia a entrega.

---

### Links úteis

- [Notebook opcional](notebooks/regressao_recuperacao.ipynb)
- [Artigo completo](article/ARTICLE.md)
- [Artigo para LinkedIn](article/ARTICLE_LINKEDIN.md)
- [Post para LinkedIn](article/POST_LINKEDIN.md)
- [Repositório](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
