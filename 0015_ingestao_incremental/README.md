# pathbit-academy-ai

## 0015_ingestao_incremental

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Ano:** 2026\
**ID do Artigo:** 0015\
**Autor:** Eliel Sousa\
**Categoria:** Inteligência Artificial / Ingestão incremental em RAG

<a id="0015---ingestão-incremental-em-rag"></a>

<a id="0015--ingestão-incremental-em-rag"></a>

---

### Resumo

Atualize um índice de trechos em SQLite a partir de snapshots completos. A primeira execução carrega a base inicial. As seguintes mostram documentos inseridos, substituídos, removidos e preservados.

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
python3 src/main.py --db index-demo.sqlite3
python3 src/main.py --db index-demo.sqlite3 --snapshot data/updated.json
python3 src/main.py --db index-demo.sqlite3 --snapshot data/updated.json
```

Use um arquivo `index-demo.sqlite3` novo ao iniciar. As três execuções escrevem 4, 3 e 0 trechos, respectivamente. O índice termina na revisão 2 com quatro trechos ativos. Para repetir desde a revisão 1, escolha outro nome para o banco.

#### Notebook opcional

Para abrir o notebook, instale o JupyterLab em um ambiente virtual. O notebook executa o mesmo código da CLI. A instalação do JupyterLab requer conexão. [Instalação do JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/installation.html).

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyter lab notebooks/ingestao_incremental.ipynb
```

No Windows, use `py -3` no primeiro comando e `.venv/Scripts/python.exe` nos demais.

---

### O que você vai aprender

1. Conferir se uma atualização mantém as entradas intactas e reflete apenas as mudanças de origem.

---

### Links úteis

- [Notebook opcional](notebooks/ingestao_incremental.ipynb)
- [Artigo completo](article/ARTICLE.md)
- [Artigo para LinkedIn](article/ARTICLE_LINKEDIN.md)
- [Post para LinkedIn](article/POST_LINKEDIN.md)
- [Repositório](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
